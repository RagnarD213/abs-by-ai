#!/usr/bin/env python3
"""Require exact-file sync, blind audiovisual review and transcript-verified client rows."""
import argparse
import shutil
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

from delivery_sync import (
    SYNC_TOLERANCE, caption_alignment, caption_word_retry, check_source_ranges, joint_vigor_plan,
    probe, srt_cues, tokens, transcript_words,
)

VERSION = 3
TOOLS = Path(__file__).resolve().parent
SKILLS = TOOLS.parents[1]
CHECKS = ("revisions", "captions", "source_sync", "gemini", "blind_review", "xreview", "rows")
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


def ledger_fingerprint(path):
    # A fresh read of unchanged feedback must not itself force new media reviews.
    data = load_json(path)
    data.pop("sweeps", None)
    for source in data.get("sources", []):
        source.pop("rechecked", None)
    digest = hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return {"path": str(Path(path).resolve(strict=True)), "sha256": digest}


def input_digest(key, path):
    return ledger_fingerprint(path)["sha256"] if key == "ledger" else sha256(path)


def require_receipt(video, rows, job=None, captions=None):
    """Fail before a consumer publishes anything. Return the checked rows and hashes."""
    video, rows = Path(video), Path(rows)
    try:
        receipt = load_json(receipt_path(video))
        if (receipt["version"] != VERSION or receipt["result"] != "PASS"
                or any(receipt["checks"][key]["result"] != "PASS" for key in CHECKS)
                or not {"revision_plan", "revision_review", "rejections", "ledger", "manifest", "source_map", "captions", "rows", "blind_review", "transcript", "gemini", "xreview"}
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
            if key != "rows" and input_digest(key, Path(artifact["path"])) != artifact["sha256"]:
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
    if report.get("viewing") != "continuous-synchronized":
        raise ValueError("sampled frames and transcripts cannot clear continuous audiovisual review")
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


# This legacy advisory picture/transcript comparison is separate from blind xreview.
CODEX_APP = Path("/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex")
CODEX_MODEL = "gpt-6.3-astra"
PART_SECONDS = 60
SHEET_FRAMES = 12


def codex_command():
    """Return the Codex CLI and an environment that can only bill the ChatGPT subscription."""
    reviewer_cli = Path.home()/".absbyai-edit-runtime/tools/0.177.1/bin/codex"
    program = next((str(p) for p in (reviewer_cli, CODEX_APP) if p.is_file()), None) or shutil.which("codex")
    if not program:
        raise ValueError("Codex CLI is not installed on this Mac")
    env = {key: value for key, value in os.environ.items() if key not in ("OPENAI_API_KEY", "CODEX_API_KEY")}
    login = subprocess.run([program, "login", "status"], env=env, capture_output=True, text=True, timeout=60)
    if login.returncode or "ChatGPT" not in login.stdout + login.stderr:
        raise ValueError("Codex is not signed in with ChatGPT; refusing to risk paid API billing")
    return program, env


def codex_review_part(video, start, end, ffmpeg, words, folder):
    """Compare one stretch of the film, one still per second, with the words spoken over it."""
    if str(SKILLS / "_shared" / "xreview") not in sys.path:
        sys.path.insert(0, str(SKILLS / "_shared" / "xreview"))
    import astra_pause
    if astra_pause.paused():
        raise ValueError(astra_pause.MESSAGE)
    folder.mkdir()
    subprocess.run(
        [ffmpeg, "-nostdin", "-v", "error", "-ss", f"{start:.3f}", "-t", f"{end - start:.3f}", "-i", str(video),
         "-an", "-vf", "fps=1,scale=480:480:force_original_aspect_ratio=decrease,pad=480:ih,"
         f"tile=4x3:padding=6:color=red", "-fps_mode", "vfr", str(folder / "sheet%02d.jpg")],
        check=True, capture_output=True, text=True,
    )
    sheets = sorted(folder.glob("sheet*.jpg"))
    if not sheets:
        raise ValueError("no frames could be taken from this part")
    spoken = "\n".join(f"{onset - start:.1f} {word}" for word, onset, _ in words if start <= onset < end)
    prompt = (
        f"You are checking {end - start:.1f} seconds of a sales video. The {len(sheets)} attached sheets hold one "
        f"still per second, {SHEET_FRAMES} per sheet, read left to right then top to bottom: the first still of "
        f"sheet 1 is second 0, the first of sheet 2 is second {SHEET_FRAMES}, and so on. Black cells after the "
        "last frame are padding. Below is the narration with the second each word starts.\n"
        "Report every shot that contradicts the words. Normal narrated B-roll, labeled dramatizations and "
        "cutaways while a narrator continues are valid. Do not judge lip sync or audio: you only have stills. "
        "Use no tools or files. Return only JSON: "
        '{"verdict":"PASS|FAIL|UNAVAILABLE","frames_seen":0,"last_picture":"what the final still shows",'
        '"findings":[{"start_s":0,"end_s":0,"kind":"picture_speech","detail":"what happened"}]}\n\n'
        f"Narration:\n{spoken or '(no speech in this part)'}"
    )
    program, env = codex_command()
    output = folder / "reply.txt"
    command = [program, "exec", "--ignore-user-config", "--skip-git-repo-check", "--ephemeral", "-s", "read-only",
               "-C", str(folder), "-m", CODEX_MODEL, "-c", 'model_reasoning_effort="high"', "-c", 'service_tier="default"',
               "-o", str(output), *[f"--image={sheet}" for sheet in sheets], "-"]
    try:
        process = subprocess.run(command, input=prompt, env=env, capture_output=True, text=True, timeout=600)
    except subprocess.TimeoutExpired:
        raise ValueError("Codex review timed out") from None
    if process.returncode:
        raise ValueError(f"Codex exit {process.returncode}: {process.stderr.strip()[-500:]}")
    raw = re.sub(r"^\x60\x60\x60(?:json)?\s*|\s*\x60\x60\x60$", "", output.read_text().strip(), flags=re.I)
    report = strict_json(raw)
    if report["verdict"] not in ("PASS", "FAIL"):
        raise ValueError(f"Codex could not review this part ({report['verdict']!r})")
    if not report["last_picture"].strip() or not isinstance(report["findings"], list):
        raise ValueError("Codex did not return the ending picture and structured findings")
    findings = []
    for finding in report["findings"]:
        first = float(finding["start_s"])
        last = float(finding["end_s"])
        if not 0 <= first <= last <= end - start + 1 or not finding["detail"].strip():
            raise ValueError("Codex returned a finding without a usable timestamp or detail")
        findings.append({**finding, "start_s": round(start + first, 3), "end_s": round(start + last, 3)})
    if report["verdict"] == "FAIL" and not findings:
        raise ValueError("Codex returned FAIL without a timecoded picture finding")
    return {"result": "PASS" if report["verdict"] == "PASS" and not findings else "FAIL",
            "findings": findings, "sheets": len(sheets), "reply": output.read_text()}


def gemini_review(video, duration, fps, ffmpeg, words, artifacts):
    if not words:
        raise ValueError("no final-file transcript to compare the picture against")
    artifacts.mkdir(exist_ok=True)
    spans = [(float(start), min(float(start + PART_SECONDS), duration))
             for start in range(0, int(duration) + 1, PART_SECONDS) if start < duration - 1 / fps]

    def run(item):
        index, (start, end) = item
        result = checked_call(lambda: codex_review_part(video, start, end, ffmpeg, words,
                                                        artifacts / f"part{index:03d}"))
        reply = result.pop("reply", None)
        if reply:
            (artifacts / f"part{index:03d}.txt").write_text(reply)
        return {**result, "start_s": start, "end_s": end}

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as workers:
        parts = list(workers.map(run, enumerate(spans)))
    return {"result": "PASS" if parts and all(part["result"] == "PASS" for part in parts) else "FAIL",
            "parts": parts, "billing": "ChatGPT subscription (Codex)", "lip_sync_checked": False}


def resolve_gemini_flags(review, audit, digest):
    """Reconcile each advisory flag with documented evidence from the exact export."""
    if audit["sha256"] != digest or review["sha256"] != digest:
        raise ValueError("Gemini flag review is for different video bytes")
    report = audit["checks"]
    for supplement in review.get("supplements", []):
        if fingerprint(Path(supplement["path"])) != supplement:
            raise ValueError("Gemini segment retry has changed")
        retry = load_json(Path(supplement["path"]))
        if retry["sha256"] != digest:
            raise ValueError("Gemini segment retry is for different video bytes")
        part = retry["part"]
        identity = (part["start_s"], part["end_s"], part.get("attachment_sha256"))
        matches = [index for index, original in enumerate(report["parts"]) if original.get("error")
                   and identity == (original["start_s"], original["end_s"], original.get("attachment_sha256"))]
        if len(matches) != 1 or not retry["responses"] or part.get("error"):
            raise ValueError("Gemini retry must match one incomplete segment, with its original provider response")
        report["parts"][matches[0]] = part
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
            "original_result": report["result"], "billing": report.get("billing")}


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


def check_cross_family(evidence, config, digest, inputs):
    # Consume the review once. A gate recheck must never spend another reviewer session.
    sys.path.insert(0, str(SKILLS / "_shared" / "xreview"))
    from xreview import clearance
    merged = evidence / config["xreview"]
    files = clearance(merged, digest, config.get("editor_model", config["editor"]).lower(), critical=True)
    for i, path in enumerate(files):
        inputs["xreview" if not i else f"xreview_{i}"] = fingerprint(path)
    return {"result": "PASS", "reviewers": load_json(merged)["reviewers"]}


def run_checks(video, job, rows, digest, evidence, gemini_adjudication=None, caption_evidence=None):
    inputs = {"rows": fingerprint(rows)}
    checks = {check: {"result": "FAIL", "error": "required evidence unavailable"} for check in CHECKS}
    receipt = {"version": VERSION, "job": str(job), "sha256": digest, "result": "FAIL",
               "checks": checks, "inputs": inputs}
    # Invalidate any old PASS while a rerun is in progress.
    write_json(receipt_path(video), {**receipt, "time": datetime.datetime.now(datetime.timezone.utc).isoformat()})
    try:
        manifest_path = evidence / "inputs.json"
        import runpy
        runpy.run_path(str(SKILLS/'_shared/deliver/assetbridge.py'))['run']('delivery', job, digest, video)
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

        from revision_guard import review_check
        checks["revisions"] = review_check(job, evidence, digest, duration, fps, config["editor"], inputs)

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
        checks["xreview"] = checked_call(lambda: check_cross_family(evidence, config, digest, inputs))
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
            checks["gemini"] = checked_call(lambda: resolve_gemini_flags(adjudication, load_json(audit_path), digest))
            for index, decision in enumerate(checks["gemini"].get("reviewed_flags", [])):
                for source_index, source in enumerate(decision["evidence"]):
                    inputs[f"gemini_flag_{index}_{source_index}"] = source
            for index, supplement in enumerate(adjudication.get("supplements", [])):
                inputs[f"gemini_retry_{index}"] = supplement
        else:
            verify_captions_and_rows()
            with tempfile.TemporaryDirectory(prefix="gemini-evidence-", dir=run_artifacts) as temp:
                advisory = checked_call(
                    lambda: gemini_review(video, duration, fps, speech.FF, words, Path(temp)))
                # Preserve the model's replies even when no PASS can be issued.
                audit = run_artifacts / "gemini-av-review.json"
                audit_data = {"sha256": digest, "checks": advisory,
                              "responses": {file.name: file.read_text(errors="replace")
                                            for file in Path(temp).glob("*.txt")}}
                write_json(audit, audit_data)
                checks["gemini"] = resolve_gemini_flags({"sha256": digest, "decisions": []}, audit_data, digest)
                inputs["gemini"] = fingerprint(audit)
        for key, artifact in inputs.items():
            if input_digest(key, Path(artifact["path"])) != artifact["sha256"]:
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
                detail = f"{len(check['confirmed_flags'])} confirmed picture defect(s)"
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
