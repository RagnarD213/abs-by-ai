#!/usr/bin/env python3
"""Require exact-file sync, blind audiovisual review and transcript-verified client rows."""
import argparse
import concurrent.futures
import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import tempfile

from delivery_gemini import budget as gemini_budget, cost as gemini_cost, native_review
from delivery_sync import (
    SYNC_TOLERANCE, caption_alignment, caption_word_retry, check_source_ranges, joint_vigor_plan,
    probe, srt_cues, tokens, transcript_words,
)

VERSION = 1
TOOLS = Path(__file__).resolve().parent
SKILLS = TOOLS.parents[1]
CHECKS = ("captions", "source_sync", "gemini", "blind_review", "rows")
CANT_DO = "Can't do"
INPUT_ERRORS = (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError, ZeroDivisionError,
                subprocess.SubprocessError, SystemExit)


def sha256(path):
    with path.open("rb") as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def strict_json(data):
    def invalid_constant(constant):
        raise ValueError(f"invalid JSON constant {constant}")

    return json.loads(data, parse_constant=invalid_constant)


def load_json(path):
    return strict_json(path.read_text(encoding="utf-8"))


def write_json(path, value):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, encoding="utf-8", delete=False) as temp:
        staged = Path(temp.name)
        try:
            json.dump(value, temp, indent=2, ensure_ascii=False, allow_nan=False)
            temp.write("\n")
            temp.close()
            staged.replace(path)
        finally:
            staged.unlink(missing_ok=True)


def receipt_path(video):
    return video.with_name(video.name + ".delivery-gate.json")


def evidence_dir(job, digest):
    return job / "delivery" / digest


def fingerprint(path):
    path = Path(path).resolve(strict=True)
    return {"path": str(path), "sha256": sha256(path)}


def require_receipt(video, rows, job=None, captions=None):
    """Fail before a consumer publishes anything. Return the checked rows and hashes."""
    video, rows = Path(video), Path(rows)
    try:
        receipt = load_json(receipt_path(video))
        if (receipt["version"] != VERSION or receipt["result"] != "PASS"
                or any(receipt["checks"][key]["result"] != "PASS" for key in CHECKS)
                or not {"manifest", "source_map", "captions", "rows", "blind_review", "transcript", "gemini"}
                <= receipt["inputs"].keys()):
            raise ValueError("receipt does not pass every required check")
        if not isinstance(receipt["checks"]["rows"]["verified"], dict):
            raise ValueError("receipt has invalid verified rows")
        if not isinstance(receipt["checks"]["rows"].get("exceptions", {}), dict):
            raise ValueError("receipt has invalid source exceptions")
        if not isinstance(receipt["checks"]["rows"].get("correspondence", {}), dict):
            raise ValueError("receipt has invalid correspondence records")
        if receipt["sha256"] != sha256(video):
            raise ValueError("video bytes differ from the passing receipt")
        if job is not None and Path(job).resolve() != Path(receipt["job"]):
            raise ValueError("receipt came from a different client job")
        rows_bytes = rows.read_bytes()
        if receipt["inputs"]["rows"]["sha256"] != hashlib.sha256(rows_bytes).hexdigest():
            raise ValueError("review page rows changed after the gate")
        for key, artifact in receipt["inputs"].items():
            if key != "rows" and sha256(Path(artifact["path"])) != artifact["sha256"]:
                raise ValueError(f"gate input {key} changed after the check")
        if captions is not None and sha256(Path(captions)) != receipt["inputs"]["captions"]["sha256"]:
            raise ValueError("captions being published differ from the checked SRT")
        return receipt, strict_json(rows_bytes)
    except INPUT_ERRORS as error:
        raise ValueError(f"Delivery blocked for {video.name}: {error}. Run delivery_gate.py on this video and rows.") from None


def checked_call(action):
    try:
        return action()
    except INPUT_ERRORS as error:
        details = getattr(error, "stderr", "") or str(error)
        return {"result": "FAIL", "error": str(details).strip()[-1800:]}


def matching_quote(words, quote):
    phrase = tokens(quote)
    if len(phrase) < 2:
        return []
    spoken = [word[0] for word in words]
    return [words[index][1] for index in range(len(spoken) - len(phrase) + 1)
            if spoken[index:index + len(phrase)] == phrase]


def blind_review(path, media_sha, editor, duration):
    report = load_json(path)
    if report["sha256"] != media_sha:
        raise ValueError("blind review is for a different video")
    if not all(isinstance(report.get(key), str) and report[key].strip()
               for key in ("reviewer", "reviewer_session", "reviewed_at", "method")):
        raise ValueError("blind review lacks reviewer identity, session, time or method")
    when = datetime.datetime.fromisoformat(report["reviewed_at"].replace("Z", "+00:00"))
    if when.tzinfo is None:
        raise ValueError("blind review needs a timezone in reviewed_at")
    if report["reviewer"].strip().casefold() == editor.strip().casefold():
        raise ValueError("editor cannot sign the blind review")
    if any(report.get(key) is not True for key in ("blind", "moving_video", "audio", "whole_film")):
        raise ValueError("independent reviewer must attest to reviewing the whole moving film with sound, blind")
    if not abs(duration - float(report["reviewed_duration_s"])) <= SYNC_TOLERANCE:
        raise ValueError("blind review did not cover the full file duration")
    if report["verdict"] != "PASS" or report["findings"] != []:
        raise ValueError("blind review must PASS with zero unresolved findings")
    verifications = report["row_verifications"]
    if not isinstance(verifications, dict) or any(
        entry["result"] not in ("PASS", "NOT YET", "CAN'T DO") for entry in verifications.values()
    ):
        raise ValueError("blind report contains a failed, unsure or invalid row verdict")
    return {"result": "PASS", "reviewer": report["reviewer"], "reviewer_session": report["reviewer_session"],
            "method": report["method"], "findings": [], "verifications": verifications}


def row_status(row):
    value = str(row.get("verdict", row.get("status", ""))).strip().casefold()
    if value in ("pass", "done"):
        return "done"
    if value == CANT_DO.casefold():
        return CANT_DO
    if value in ("not yet", "open", "kept", "n/a", "fail", "later"):
        return "not yet"
    raise ValueError(f"{row.get('id', '?')}: unknown row status {value!r}")


def verify_rows(data, review, words, duration):
    rows = data["asked"]
    if not isinstance(rows, list):
        raise ValueError("rows JSON needs an asked list")
    seen = set()
    problems = []
    verified = {}
    exceptions = {}
    correspondence = {}
    for row in rows:
        identifier = row["id"]
        if not isinstance(identifier, str) or not identifier.strip() or identifier in seen:
            raise ValueError(f"missing or repeated row id: {identifier!r}")
        seen.add(identifier)
        status = row_status(row)
        record = data.get("correspondence", {}).get(identifier)
        if record is not None:
            try:
                if status != "not yet" or row.get("t") is not None:
                    raise ValueError("correspondence must have no film verification or timestamp")
                if record["status"] not in ("Logged", "Pending") or not record["detail"].strip():
                    raise ValueError("correspondence needs a status and explanation")
                if fingerprint(record["evidence"]["path"]) != record["evidence"]:
                    raise ValueError("correspondence source differs from the recorded evidence")
                correspondence[identifier] = {**record, "client_words": row["words"]}
            except INPUT_ERRORS as error:
                problems.append({"id": identifier, "error": str(error)})
            continue
        if status == "not yet":
            continue
        transcript_quotes = {}
        try:
            client_words = row["words"]
            literal_quotes = re.findall(r'"([^"]+)"|“([^”]+)”', client_words)
            transcript_quotes = {
                first or second: matching_quote(words, first or second) for first, second in literal_quotes
            }
            transcript_quotes = {quote: hits for quote, hits in transcript_quotes.items() if hits}
            verification = review.get("verifications", {}).get(identifier, {})
            expected = "CAN'T DO" if status == CANT_DO else "PASS"
            if verification.get("result") != expected:
                raise ValueError("no independent verification for this exact file")
            fix = row["fix"]
            if (verification["client_words"] != client_words or verification["fix"] != fix
                    or not all(isinstance(value, str) and value.strip()
                               for value in (client_words, fix, verification["observed"]))):
                raise ValueError("reviewer did not verify the exact note and fix shown on the page")
            quote = row.get("spoken_quote") or verification["spoken_quote"]
            if tokens(verification["spoken_quote"]) != tokens(quote):
                raise ValueError("reviewer verified a different spoken quote")
            if transcript_quotes and all(tokens(candidate) != tokens(quote) for candidate in transcript_quotes):
                raise ValueError("reviewer did not use the client's quoted dialogue found in the final transcript")
            published_time, reviewed_time = float(row["t"]), float(verification["t"])
            if not all(0 <= value < duration for value in (published_time, reviewed_time)):
                raise ValueError("missing or invalid exact-file timestamp")
            hits = [hit for hit in matching_quote(words, quote)
                    if max(abs(hit - published_time), abs(hit - reviewed_time),
                           abs(published_time - reviewed_time)) <= SYNC_TOLERANCE + 1e-9]
            if len(hits) != 1:
                raise ValueError("quoted line did not uniquely match the final transcript at this timestamp")
            record = {"t": hits[0], "client_words": client_words, "spoken_quote": quote}
            if status == CANT_DO:
                evidence = row["evidence"]
                if evidence != verification["evidence"] or not evidence or any(
                    fingerprint(Path(item["path"])) != item for item in evidence
                ):
                    raise ValueError("Can't do needs independent confirmation and unchanged source evidence")
                exceptions[identifier] = {**record, "evidence": evidence}
            else:
                verified[identifier] = record
        except INPUT_ERRORS as error:
            problems.append({"id": identifier, "error": str(error), "claimed_time": row.get("t"),
                             "client_quote_matches_in_final_transcript": transcript_quotes})
    for identifier in set(data.get("correspondence", {})) - seen:
        problems.append({"id": identifier, "error": "correspondence has no page row"})
    return {"result": "FAIL" if problems else "PASS", "rows": len(rows),
            "verified": verified, "exceptions": exceptions, "correspondence": correspondence, "problems": problems}


def review_part(file, start, end, fps, artifacts):
    part_duration = end - start
    output = artifacts / f"{file.stem}.txt"
    prompt = (
        "Review the attached MP4 directly as moving video with its audio. Review from the opening to the last "
        "frame. Report EVERY visible-speaking moment where lips do not match speech, and every shot that "
        "contradicts the words. Normal narrated B-roll, labeled dramatizations, silent expressions, and "
        "cutaways while a narrator continues are valid. Only judge a person's lips when that person visibly "
        "appears to be the audible speaker. For each issue include short spoken words and concrete visible "
        "evidence, rather than a general impression or a visual style. Use seconds relative to the attachment. "
        "If you cannot hear the actual audio or inspect the moving picture, or only sampled stills are available, "
        "mark UNAVAILABLE. No tools, external files, or inference from on-screen captions. "
        f"The expected span is approximately {part_duration:.2f} seconds; report the actual inspected span. "
        'Return only JSON with these keys: {"verdict":"PASS|FAIL|UNAVAILABLE","moving_video":true,'
        '"audio":true,"inspected_seconds":0,"last_picture":"specific visual near the end",'
        '"spoken_samples":[{"t":0,"quote":"exact consecutive words heard"}],'
        '"findings":[{"start_s":0,"end_s":0,"kind":"lip_sync|picture_speech","detail":"what happened"}]}. '
        "Include speech examples around the first and last thirds if speech is present and an empty findings "
        "list if no issue. State uncertainty as an issue. Do not infer what is beyond your input."
    )
    # API key only: never Dan's consumer Google subscription (AGENTS.md, 2026-11-29).
    raw = native_review(file, prompt, output, part_duration)
    raw = raw.strip()
    raw = re.sub(r"^\x60\x60\x60(?:json)?\s*|\s*\x60\x60\x60$", "", raw, flags=re.I)
    report = strict_json(raw)
    if isinstance(report, list) and len(report) == 1:
        report = report[0]
    if report["moving_video"] is not True or report["audio"] is not True or report["verdict"] == "UNAVAILABLE":
        raise ValueError("Gemini could not inspect moving picture with native audio")
    if not abs(float(report["inspected_seconds"]) - part_duration) <= max(1.0, 2 / fps):
        raise ValueError("Gemini did not inspect this complete part")
    if not report["last_picture"].strip():
        raise ValueError("Gemini did not report the ending picture")
    if not isinstance(report["findings"], list) or not isinstance(report["spoken_samples"], list):
        raise ValueError("Gemini did not return structured findings and speech samples")
    findings = []
    for finding in report["findings"]:
        first = float(finding["start_s"])
        last = float(finding["end_s"])
        if not 0 <= first <= last <= part_duration + 1 or not finding["detail"].strip():
            raise ValueError("Gemini returned a finding without a usable timestamp or detail")
        findings.append({**finding, "start_s": round(start + first, 3), "end_s": round(start + last, 3)})
    if report["verdict"] not in ("PASS", "FAIL"):
        raise ValueError(f"unrecognized Gemini verdict {report['verdict']!r}")
    return {"result": "PASS" if report["verdict"] == "PASS" and not findings else "FAIL",
            "findings": findings, "start_s": start, "end_s": end,
            "spoken_samples": report["spoken_samples"]}


def gemini_split_times(video, ffprobe, max_seconds=45, max_video_bytes=92_000_000):
    """Choose existing keyframes while leaving space for audio and MP4 overhead."""
    scan = subprocess.run(
        [str(ffprobe), "-v", "error", "-select_streams", "v:0", "-show_packets",
         "-show_entries", "packet=pts_time,size,flags", "-of", "json", str(video)],
        check=True, capture_output=True, text=True,
    )
    groups = []
    for packet in strict_json(scan.stdout)["packets"]:
        if "K" in packet["flags"]:
            groups.append([float(packet["pts_time"]), 0])
        if not groups:
            raise ValueError("Gemini attachment input does not start with a video keyframe")
        groups[-1][1] += int(packet["size"])
    if not groups:
        raise ValueError("Gemini attachment input has no video packets")
    cuts = []
    first = groups[0][0]
    size = 0
    for timestamp, group_size in groups:
        if group_size > max_video_bytes:
            raise ValueError("One video keyframe group exceeds the maximum Gemini attachment size")
        if size and (size + group_size > max_video_bytes or timestamp - first >= max_seconds):
            cuts.append(timestamp)
            first, size = timestamp, 0
        size += group_size
    return cuts


def gemini_review(video, duration, fps, ffmpeg, artifacts):
    artifacts.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="client-av-") as scratch:
        scratch = Path(scratch)
        # Stream copy keeps moving frames and audio from the exact checked movie.
        # Allow for variable video bitrate when choosing the attachment boundaries.
        cuts = gemini_split_times(video, Path(ffmpeg).with_name("ffprobe"))
        timing = ["-segment_times", ",".join(f"{cut:.6f}" for cut in cuts),
                  "-segment_time_delta", f"{0.5 / fps:.9f}"] if cuts else [
                      "-segment_time", str(duration + 1)
                  ]
        subprocess.run(
            [ffmpeg, "-nostdin", "-v", "error", "-i", str(video), "-map", "0:v:0", "-map", "0:a:0",
             "-c", "copy", "-f", "segment", *timing, "-reset_timestamps", "1",
             "-segment_list", str(scratch / "parts.csv"), str(scratch / "part%03d.mp4")],
            check=True, capture_output=True, text=True,
        )
        parts = [(scratch / name, float(start), float(end))
                 for name, start, end in (line.split(",") for line in (scratch / "parts.csv").read_text().splitlines())]
        if not parts or abs(parts[-1][2] - duration) > 2 / fps:
            raise ValueError("Gemini attachment split does not cover the end of the file")
        previous_end = 0
        for file, start, end in parts:
            if abs(start - previous_end) > 2 / fps or start >= end:
                raise ValueError(f"gap or invalid interval in Gemini attachments near {start:.2f}s")
            if file.stat().st_size >= 95_000_000:
                raise ValueError("Gemini attachment exceeds the safe limit; use a smaller keyframe interval")
            previous_end = end
        reserved = gemini_budget(parts)
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as workers:
            results = list(workers.map(
                lambda part: checked_call(lambda: review_part(*part, fps, artifacts)), parts,
            ))
        for result, (file, start, end) in zip(results, parts):
            result.update(start_s=start, end_s=end, attachment_sha256=sha256(file))
    costs = [gemini_cost(load_json(file)["usageMetadata"]) for file in artifacts.glob("*.api.json")]
    return {"result": "PASS" if all(part["result"] == "PASS" for part in results) else "FAIL",
            "parts": results, "estimated_usd": round(sum(c[0] for c in costs), 6),
            "usage_upper_usd": round(sum(c[1] for c in costs), 6),
            "reserved_max_usd": round(reserved, 6),
            "billing": "Gemini API"}


def check_gemini_speech(report, words):
    for part in report.get("parts", []):
        if "spoken_samples" not in part:
            continue
        start, end = part["start_s"], part["end_s"]
        if any(start + 2 < onset < end - 2 for _, onset, _ in words) and not any(
            any(abs(hit - (start + float(sample["t"]))) <= 5
                for hit in matching_quote(words, sample["quote"]))
            for sample in part["spoken_samples"]
        ):
            part.update(result="FAIL", error="Gemini's speech sample did not match the final-file transcription")
            report["result"] = "FAIL"
    return report


def resolve_gemini_flags(review, audit, digest, words):
    """Reconcile each advisory flag with documented evidence from the exact export."""
    if audit["sha256"] != digest or review["sha256"] != digest:
        raise ValueError("Gemini flag review is for different video bytes")
    report = audit["checks"]
    supplemental_cost = 0
    supplemental_upper = 0
    for supplement in review.get("supplements", []):
        if fingerprint(Path(supplement["path"])) != supplement:
            raise ValueError("Gemini segment retry has changed")
        retry = load_json(Path(supplement["path"]))
        if retry["sha256"] != digest:
            raise ValueError("Gemini segment retry is for different video bytes")
        part = retry["part"]
        identity = (part["start_s"], part["end_s"], part["attachment_sha256"])
        matches = [index for index, original in enumerate(report["parts"]) if original.get("error")
                   and identity == (original["start_s"], original["end_s"], original["attachment_sha256"])]
        if len(matches) != 1 or not retry["responses"] or "spoken_samples" not in part:
            raise ValueError("Gemini retry must match one incomplete segment, with its original provider response")
        report["parts"][matches[0]] = part
        supplemental_cost += retry["estimated_usd"]
        supplemental_upper += retry["usage_upper_usd"]
    report = check_gemini_speech(report, words)
    parts = report.get("parts", [])
    pending = [flag for part in parts for flag in part.get("findings", [])]
    decisions = review["decisions"]
    for decision in decisions:
        flag = decision["flag"]
        if (flag not in pending or decision["verdict"] not in ("CONFIRMED", "NOT CONFIRMED", "CLEARED")
                or not decision["observed"].strip()):
            raise ValueError("Gemini flag has missing, repeated or inconclusive evidence")
        evidence = decision["evidence"]
        if not evidence or any(fingerprint(Path(item["path"])) != item for item in evidence):
            raise ValueError("Gemini flag evidence is missing or changed")
        pending.remove(flag)
    confirmed = [decision["flag"] for decision in decisions if decision["verdict"] == "CONFIRMED"]
    incomplete = [part for part in parts if part.get("error") or
                  (part["result"] != "PASS" and not part.get("findings"))]
    return {"result": "FAIL" if confirmed else "PASS", "parts": parts, "reviewed_flags": decisions,
            "confirmed_flags": confirmed, "unconfirmed_flags": pending,
            "incomplete_parts": incomplete, "advisory_error": report.get("error"),
            "original_result": report["result"], "billing": report.get("billing"),
            "estimated_usd": round(report.get("estimated_usd", 0) + supplemental_cost, 6),
            "usage_upper_usd": round(report.get("usage_upper_usd", 0) + supplemental_upper, 6)}


def checked_caption_evidence(video, srt, proof_path, digest, duration, fps, ffmpeg):
    """Check an independently remeasured word transcript against this exact final soundtrack."""
    proof = load_json(proof_path)
    if proof["video_sha256"] != digest or proof["captions_sha256"] != sha256(srt):
        raise ValueError("caption evidence names different final video or SRT bytes")
    method = proof["method"]
    sources = proof["evidence"]
    if not isinstance(method, str) or not method.strip() or not isinstance(sources, list) or not sources:
        raise ValueError("caption evidence needs a specific method and independently checked source records")
    if any(fingerprint(Path(item["path"])) != item for item in sources):
        raise ValueError("caption evidence source changed")
    pcm = hashlib.sha256()
    command = [ffmpeg, "-nostdin", "-v", "error", "-xerror", "-i", str(video), "-map", "0:a:0", "-vn",
               "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", "-f", "s16le", "-"]
    with subprocess.Popen(command, stdout=subprocess.PIPE) as decoded:
        for data in iter(lambda: decoded.stdout.read(1024 * 1024), b""):
            pcm.update(data)
    if decoded.returncode or pcm.hexdigest() != proof["pcm16k_sha256"]:
        raise ValueError("caption evidence differs from the actual decoded soundtrack")
    words = proof["words"]
    if not isinstance(words, list) or not words or any(
        not isinstance(word, str) or tokens(word) != [word] or not 0 <= start <= stop <= duration + SYNC_TOLERANCE
        for word, start, stop in words
    ) or any(a[1] > b[1] for a, b in zip(words, words[1:])):
        raise ValueError("caption evidence has invalid or unordered timed words")
    return caption_alignment(srt, words, duration, fps), {
        "origin": method, "words": words, "decoded_pcm16k_sha256": pcm.hexdigest(), "evidence": sources}


def check_captions(video, srt, duration, fps, speech):
    """Return caption results and an exact-soundtrack transcript with retry evidence."""
    raw_words, origin = speech.transcribe(str(video), model="small.en", keep_spoken_units=True)
    words = transcript_words(raw_words)
    initial = caption_alignment(srt, words, duration, fps)
    result = initial
    retries = []
    # Re-decode isolated audio to resolve language-model and chunk-seam errors.
    # The retry is unprompted and held to the same caption timing bounds.
    if initial["result"] == "FAIL":
        cues = srt_cues(srt, duration, fps)
        windows = set()
        for issue in initial["word_mismatches"]:
            if "caption_at" in issue:
                start = issue["caption_at"]
                stop = next((end for a, end, _ in cues if abs(a - start) < 1e-6), start + 2)
            else:
                start, stop = issue["spoken_at"], issue["spoken_at"] + 0.45
            windows.add((start, stop))
        for issue in initial["timing_violations"]:
            start = min(issue["caption_at"], issue["spoken_at"])
            stop = max(issue["caption_at"], issue["spoken_until"])
            windows.add((start, stop))
        for start, stop in sorted(windows) if len(windows) <= 12 else ():
            first, last = max(0, start - 3.5), min(duration, stop + 4)
            with speech._queue_slot("Client caption audio recheck"):
                raw = speech.retranscribe_span(str(video), first, last, keep_spoken_units=True)
            if not raw:
                continue
            isolated = transcript_words(raw)
            alternative = caption_word_retry(words, isolated, start, stop)
            if alternative is None:
                retries.append({"start": first, "stop": last, "audio_words": isolated, "used": False})
                continue
            observed = caption_alignment(srt, alternative, duration, fps)
            issues = lambda report: {
                json.dumps(issue, sort_keys=True)
                for key in ("word_mismatches", "timing_violations") for issue in report[key]
            }
            used = issues(observed) < issues(result)
            if used:
                words[:] = alternative
                result = observed
            retries.append({"start": first, "stop": last, "audio_words": isolated, "used": used})
            if result["result"] == "PASS":
                break
    return result, {"origin": origin, "words": words, "initial_caption_check": initial,
                    "isolated_medium_en_retries": retries}


def run_gate(video, job, rows, gemini_adjudication=None, caption_evidence=None):
    digest = sha256(video)
    evidence = evidence_dir(job, digest)
    evidence.mkdir(parents=True, exist_ok=True)
    with (evidence / "gate.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError("a delivery gate is already checking these exact video bytes") from None
        return run_checks(video, job, rows, digest, evidence, gemini_adjudication, caption_evidence)


def run_checks(video, job, rows, digest, evidence, gemini_adjudication=None, caption_evidence=None):
    inputs = {"rows": fingerprint(rows)}
    checks = {check: {"result": "FAIL", "error": "required evidence unavailable"} for check in CHECKS}
    receipt = {"version": VERSION, "job": str(job), "sha256": digest, "result": "FAIL",
               "checks": checks, "inputs": inputs}
    # Invalidate any old PASS while a rerun is in progress.
    write_json(receipt_path(video), {**receipt, "time": datetime.datetime.now(datetime.timezone.utc).isoformat()})
    try:
        manifest_path = evidence / "inputs.json"
        inputs["manifest"] = fingerprint(manifest_path)
        config = load_json(manifest_path)
        if config["sha256"] != digest:
            raise ValueError("render inputs are for different video bytes")
        if not isinstance(config["editor"], str) or not config["editor"].strip():
            raise ValueError("render inputs do not identify the editor")
        for key in ("captions", "source_map"):
            inputs[key] = fingerprint(evidence / config[key])
            if inputs[key]["sha256"] != config[key + "_sha256"]:
                raise ValueError(f"{key} differs from the render inputs manifest")

        sys.path.insert(0, str(SKILLS))
        from _shared.cut import speech
        duration, fps = probe(video, speech.FP)
        receipt["duration_s"] = duration

        def source_sync():
            data = load_json(Path(inputs["source_map"]["path"]))
            if data["kind"] == "source_ranges":
                return check_source_ranges(data, duration, fps)
            if data["kind"] == "joint_vigor":
                for kind in ("plan", "edl"):
                    inputs[kind] = fingerprint(Path(data[kind]))
                    if inputs[kind]["sha256"] != data[kind + "_sha256"]:
                        raise ValueError(f"archived {kind} differs from the render source map")
                return joint_vigor_plan(data, duration, fps)
            raise ValueError(f"unknown source map kind {data['kind']!r}")

        review_path = evidence / "blind-review.json"

        def get_review():
            inputs["blind_review"] = fingerprint(review_path)
            return blind_review(review_path, digest, config["editor"], duration)

        checks["source_sync"] = checked_call(source_sync)
        checks["blind_review"] = checked_call(get_review)
        print(f"{video.name}: source sync {checks['source_sync']['result']}, "
              f"blind review {checks['blind_review']['result']}. Checking the final audio and video.", flush=True)
        words = []
        run_artifacts = Path(tempfile.mkdtemp(prefix="run-", dir=evidence))

        def captions():
            srt = Path(inputs["captions"]["path"])
            if caption_evidence:
                inputs["caption_evidence"] = fingerprint(caption_evidence)
                result, data = checked_caption_evidence(video, srt, caption_evidence, digest, duration, fps, speech.FF)
                for index, source in enumerate(data["evidence"]):
                    inputs[f"caption_source_{index}"] = source
            else:
                result, data = check_captions(video, srt, duration, fps, speech)
            words.extend(data["words"])
            transcript_path = run_artifacts / "final-transcript.json"
            write_json(transcript_path, {"sha256": digest, **data})
            inputs["transcript"] = fingerprint(transcript_path)
            return result

        def verify_captions_and_rows():
            checks["captions"] = checked_call(captions)
            checks["rows"] = checked_call(
                lambda: verify_rows(load_json(rows), checks["blind_review"], words, duration)
            )
            for identifier, exception in checks["rows"].get("exceptions", {}).items():
                for index, source in enumerate(exception["evidence"]):
                    inputs[f"row_exception_{identifier}_{index}"] = source
            for identifier, record in checks["rows"].get("correspondence", {}).items():
                inputs[f"row_correspondence_{identifier}"] = record["evidence"]

        if gemini_adjudication:
            inputs["gemini_adjudication"] = fingerprint(gemini_adjudication)
            adjudication = load_json(gemini_adjudication)
            audit_path = Path(adjudication["audit"]["path"]).resolve(strict=True)
            inputs["gemini"] = fingerprint(audit_path)
            if (audit_path.name != "gemini-av-review.json" or evidence.resolve() not in audit_path.parents
                    or inputs["gemini"] != adjudication["audit"]):
                raise ValueError("Gemini adjudication needs the original, unchanged exact-file audit")
            verify_captions_and_rows()
            checks["gemini"] = checked_call(lambda: resolve_gemini_flags(adjudication, load_json(audit_path), digest, words))
            for index, decision in enumerate(checks["gemini"].get("reviewed_flags", [])):
                for source_index, source in enumerate(decision["evidence"]):
                    inputs[f"gemini_flag_{index}_{source_index}"] = source
            for index, supplement in enumerate(adjudication.get("supplements", [])):
                inputs[f"gemini_retry_{index}"] = supplement
        else:
            with tempfile.TemporaryDirectory(prefix="gemini-evidence-", dir=run_artifacts) as temp:
                with concurrent.futures.ThreadPoolExecutor(max_workers=1) as workers:
                    gemini = workers.submit(
                        checked_call, lambda: gemini_review(video, duration, fps, speech.FF, Path(temp))
                    )
                    verify_captions_and_rows()
                    advisory = checked_call(lambda: check_gemini_speech(gemini.result(), words))
                # Preserve the model's replies even when no PASS can be issued.
                audit = run_artifacts / "gemini-av-review.json"
                audit_data = {"sha256": digest, "checks": advisory,
                              "responses": {file.name: file.read_text(errors="replace") for file in Path(temp).iterdir()}}
                write_json(audit, audit_data)
                checks["gemini"] = resolve_gemini_flags({"sha256": digest, "decisions": []}, audit_data, digest, words)
                inputs["gemini"] = fingerprint(audit)
        for key, artifact in inputs.items():
            if sha256(Path(artifact["path"])) != artifact["sha256"]:
                raise ValueError(f"{key} changed while running the gate")
        if sha256(video) != digest:
            raise ValueError("video changed while running the gate")
        receipt["result"] = "PASS" if all(check["result"] == "PASS" for check in checks.values()) else "FAIL"
    except (ImportError, *INPUT_ERRORS) as error:
        receipt["error"] = str(error)
    receipt["time"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    write_json(receipt_path(video), receipt)
    print(f"CLIENT DELIVERY GATE {receipt['result']} | {video.name} | sha256 {digest}")
    for name, check in checks.items():
        detail = check.get("error")
        if not detail and check["result"] == "FAIL":
            counts = ("timing_violations", "word_mismatches", "mismatches", "problems")
            detail = ", ".join(f"{len(check[key])} {key.replace('_', ' ')}" for key in counts if check.get(key))
            if name == "gemini":
                detail = f"{len(check['confirmed_flags'])} confirmed audiovisual defect(s)"
        print(f"  {name}: {check['result']}" + (f" ({detail})" if detail else ""))
    if receipt.get("error"):
        print(f"  {receipt['error']}")
    print(f"  Receipt: {receipt_path(video)}")
    return int(receipt["result"] != "PASS")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--job", required=True, type=Path)
    parser.add_argument("--rows", required=True, type=Path)
    parser.add_argument("--gemini-adjudication", type=Path,
                        help="Reuse an exact-file advisory audit with documented review of each flag")
    parser.add_argument("--caption-evidence", type=Path,
                        help="Verify a remeasured caption transcript against the exact decoded soundtrack")
    args = parser.parse_args()
    try:
        return run_gate(args.file.resolve(strict=True), args.job.resolve(strict=True), args.rows.resolve(),
                        args.gemini_adjudication, args.caption_evidence)
    except INPUT_ERRORS as error:
        parser.exit(1, f"CLIENT DELIVERY GATE FAILED: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
