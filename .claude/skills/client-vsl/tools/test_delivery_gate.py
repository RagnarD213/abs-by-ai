"""Regressions for the client delivery gate. Uses no real client files or paid calls."""
from pathlib import Path
import subprocess
import sys
import tempfile
import types
import unittest
from unittest.mock import Mock, patch

import delivery_gate

from delivery_gate import CHECKS, VERSION, blind_review, fingerprint, receipt_path, require_receipt, verify_rows, write_json
from delivery_sync import caption_alignment, caption_word_retry, check_source_ranges, transcript_words
from review_publish import checked_review, stage_media


class DeliveryGateTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.job = Path(scratch.name)
        self.video = self.job / "review.mp4"
        self.video.write_bytes(b"checked media")
        self.rows = self.job / "rows.json"
        self.captions = self.job / "review.srt"
        self.captions.write_text("1\n00:00:01,000 --> 00:00:02,000\nHere is the line.\n")
        self.words = [("here", 1.05, 1.22), ("is", 1.23, 1.34),
                      ("the", 1.35, 1.49), ("line", 1.50, 1.88)]
        self.row = {"id": "L1", "words": 'On "here is the line", show the label.',
                    "spoken_quote": "here is the line", "fix": "Added the label.", "verdict": "Done", "t": 1.01}
        self.verification = {"result": "PASS", "client_words": self.row["words"], "fix": self.row["fix"],
                             "observed": "Label is readable throughout the line.",
                             "spoken_quote": "Here is the line.", "t": 1.08}
        self.review = {"verifications": {"L1": self.verification}}

    def test_only_confirmed_advisory_flags_block(self):
        flag = {"start_s": 1.0, "end_s": 1.5, "kind": "lip_sync", "detail": "A predicted mismatch."}
        base = {"result": "FAIL", "findings": [flag], "start_s": 0, "end_s": 4,
                "spoken_samples": [{"t": 1, "quote": "Here is the line."}]}
        incomplete = {"result": "FAIL", "error": "truncated", "start_s": 4, "end_s": 8,
                      "attachment_sha256": "segment-two"}
        audit = {"sha256": "exact-video", "checks": {"result": "FAIL", "parts": [base, incomplete]}}
        proof = {"flag": flag, "verdict": "NOT CONFIRMED", "observed": "Source frames match the recorded speech.",
                 "evidence": [fingerprint(self.video)]}
        review = {"sha256": "exact-video", "decisions": [proof]}
        result = delivery_gate.resolve_gemini_flags(review, audit, "exact-video")
        self.assertEqual(result["result"], "PASS")
        self.assertEqual(result["incomplete_parts"], [incomplete])
        retry = self.job / "retry.json"
        complete = {key: value for key, value in incomplete.items() if key != "error"}
        complete.update(result="PASS", findings=[], spoken_samples=[])
        write_json(retry, {"sha256": "exact-video", "part": complete, "responses": {"provider": "raw"},
                           "estimated_usd": 0.01, "usage_upper_usd": 0.02})
        review["supplements"] = [fingerprint(retry)]
        audit_path = self.job / "audit.json"
        write_json(audit_path, audit)
        def resolve(decisions):
            data = delivery_gate.load_json(audit_path)
            return delivery_gate.resolve_gemini_flags({**review, "decisions": decisions}, data,
                                                     "exact-video")
        self.assertEqual(resolve([])["unconfirmed_flags"], [flag])
        self.assertEqual(resolve([])["result"], "PASS")
        self.assertEqual(resolve([proof])["result"], "PASS")
        self.assertEqual(resolve([{**proof, "verdict": "CONFIRMED"}])["result"], "FAIL")
        with self.assertRaisesRegex(ValueError, "repeated"):
            resolve([proof, proof])
        self.video.write_bytes(b"changed proof")
        with self.assertRaisesRegex(ValueError, "evidence is missing or changed"):
            resolve([proof])

    def test_caption_timing_and_missing_words(self):
        self.assertEqual(caption_alignment(self.captions, self.words, 4, 30)["result"], "PASS")
        for change in ([], [(word, t + 0.3, end + 0.3) for word, t, end in self.words],
                       [(word, t + 2, end + 2) for word, t, end in self.words]):
            with self.subTest(words=change):
                self.assertEqual(caption_alignment(self.captions, change, 4, 30)["result"], "FAIL")

    def test_transcript_preserves_percent_timed_separately_by_whisper(self):
        words = transcript_words([
            {"w": " 98", "t": 1.0, "e": 1.4},
            {"w": "%", "t": 1.4, "e": 1.8},
            {"w": " of", "t": 1.8, "e": 2.0},
            {"w": " them", "t": 2.0, "e": 2.2},
        ])
        self.assertEqual(words[1], ("percent", 1.4, 1.8))
        self.captions.write_text("1\n00:00:01,000 --> 00:00:02,300\n98% of them\n")
        self.assertEqual(caption_alignment(self.captions, words, 4, 30)["result"], "PASS")

    def test_caption_audio_retry_replaces_only_an_anchored_passage(self):
        original = [(word, float(i), i + 0.1)
                    for i, word in enumerate("before this nail right here".split())]
        isolated = [*original[:2], ("kneel", 2.07, 2.2), *original[3:]]
        self.assertEqual(caption_word_retry(original, isolated, 1.8, 2.5), isolated)
        off_time = [(word, first + 0.7, last + 0.7) for word, first, last in isolated]
        self.assertIsNone(caption_word_retry(original, off_time, 1.8, 2.5))

    def test_source_map_checks_sources_and_one_frame_drift(self):
        picture = {"source": "camera A", "in_s": 2, "out_s": 5}
        audio = picture.copy()
        segment = {"kind": "speaker", "start_s": 0, "end_s": 3, "source_fps": 30,
                   "picture": picture, "audio": audio}
        data = {"duration_s": 3, "segments": [segment]}
        for result, changes in (("PASS", {"out_s": 5 + 1 / 30}), ("FAIL", {"out_s": 5.04}),
                                ("FAIL", {"out_s": 5, "source": "other VO"})):
            with self.subTest(changes=changes):
                audio.update(changes)
                self.assertEqual(check_source_ranges(data, 3, 30)["result"], result)
        segment["start_s"] = 1
        with self.assertRaisesRegex(ValueError, "gap"):
            check_source_ranges(data, 3, 30)

    def test_rows_require_same_quote_fix_and_exact_transcript_time(self):
        result = verify_rows({"asked": [self.row]}, self.review, self.words, 4)
        self.assertEqual(result["verified"]["L1"]["t"], 1.05)
        for change in ({"t": 2.0}, {"fix": "Said it was finished."}, {"spoken_quote": "another line"}):
            with self.subTest(change=change):
                result = verify_rows({"asked": [{**self.row, **change}]}, self.review, self.words, 4)
                self.assertEqual(result["result"], "FAIL")
        self.assertEqual(verify_rows({"asked": [self.row]}, {}, self.words, 4)["result"], "FAIL")

    def test_cant_do_requires_source_evidence_and_renders_as_an_exception(self):
        proof = self.job / "source-diagnosis.md"
        proof.write_text("The line was recorded only as voiceover.")
        row = {**self.row, "verdict": "Can't do", "fix": "Voiceover only.", "evidence": [fingerprint(proof)]}
        review = {"verifications": {"L1": {**self.verification, "result": "CAN'T DO",
                                          "fix": row["fix"], "evidence": row["evidence"]}}}
        rows = {"asked": [row]}
        result = verify_rows(rows, review, self.words, 4)
        self.assertEqual(result["result"], "PASS")
        self.assertEqual(result["verified"], {})
        receipt = self.passing_receipt_fixture()
        write_json(self.rows, rows)
        receipt["inputs"].update(rows=fingerprint(self.rows), row_exception_L1_0=fingerprint(proof))
        receipt["checks"]["rows"] = result
        write_json(receipt_path(self.video), receipt)
        displayed = checked_review(self.video, self.captions, self.rows, self.job)[1]["asked"][0]
        self.assertEqual((displayed["verdict"], displayed["t"], displayed["fix"]), ("Can't do", 1.05, "Voiceover only."))
        proof.write_text("Changed diagnosis.")
        self.assertEqual(verify_rows(rows, review, self.words, 4)["result"], "FAIL")
        with self.assertRaisesRegex(SystemExit, "changed"):
            checked_review(self.video, self.captions, self.rows, self.job)

    def test_blind_review_rejects_silent_partial_or_editor_attestations(self):
        path = self.job / "blind-review.json"
        report = {"sha256": "a" * 64, "reviewer": "Other Reviewer", "reviewer_session": "A1",
                  "reviewed_at": "2026-11-20T16:00:00Z", "method": "Played full export with sound.",
                  "viewing": "continuous-synchronized", "blind": True, "audio": True, "moving_video": True, "whole_film": True,
                  "reviewed_duration_s": 4, "verdict": "PASS", "findings": [],
                  "row_verifications": {"L1": self.verification}}
        for change in ({}, {"viewing": "sampled"}, {"audio": False}, {"reviewer": "Editor"}, {"reviewed_duration_s": 2},
                       {"findings": [{"t": 1.1, "result": "FAIL"}]}, {"sha256": "b" * 64}):
            with self.subTest(change=change):
                write_json(path, {**report, **change})
                if change:
                    with self.assertRaises(ValueError):
                        blind_review(path, report["sha256"], "Editor", 4)
                else:
                    self.assertEqual(blind_review(path, report["sha256"], "Editor", 4)["result"], "PASS")

    def passing_receipt_fixture(self):
        data = {"asked": [self.row, {**self.row, "id": "L2", "verdict": "OPEN"}]}
        write_json(self.rows, data)
        evidence = self.job / "sample.json"
        write_json(evidence, {})
        inputs = {name: fingerprint(evidence) for name in ("revision_plan", "revision_review", "rejections", "manifest", "source_map", "blind_review", "transcript", "gemini", "xreview")}
        inputs["ledger"] = delivery_gate.ledger_fingerprint(evidence)
        inputs.update(rows=fingerprint(self.rows), captions=fingerprint(self.captions))
        checks = {check: {"result": "PASS"} for check in CHECKS}
        checks["rows"] = verify_rows(data, self.review, self.words, 4)
        receipt = {"version": VERSION, "result": "PASS", "sha256": fingerprint(self.video)["sha256"],
                   "job": str(self.job.resolve()), "inputs": inputs, "checks": checks}
        write_json(receipt_path(self.video), receipt)
        return receipt

    def test_consumers_render_verified_rows_and_replace_same_size_wrong_media(self):
        self.passing_receipt_fixture()
        receipt, render_rows = checked_review(self.video, self.captions, self.rows, self.job)
        first, second = render_rows["asked"]
        self.assertEqual((first["verdict"], first["t"]), ("Done", 1.05))
        self.assertEqual((second["verdict"], second["t"], second["fix"]), ("not yet", None, ""))
        out = self.job / "review"
        video_name, _ = stage_media(self.video, self.captions, out, receipt)
        published = out / "media" / video_name
        published.write_bytes(b"X" * self.video.stat().st_size)
        stage_media(self.video, self.captions, out, receipt)
        self.assertEqual(published.read_bytes(), self.video.read_bytes())
        self.video.write_bytes(b"X" * self.video.stat().st_size)
        with self.assertRaisesRegex(ValueError, "video bytes differ"):
            require_receipt(self.video, self.rows, self.job)

    def test_receipt_rejects_changed_rows_and_any_failed_check(self):
        receipt = self.passing_receipt_fixture()
        self.rows.write_text('{"asked":[]}')
        with self.assertRaisesRegex(ValueError, "rows changed"):
            require_receipt(self.video, self.rows)
        receipt["checks"]["gemini"]["result"] = "FAIL"
        write_json(receipt_path(self.video), receipt)
        with self.assertRaisesRegex(ValueError, "required check"):
            require_receipt(self.video, self.rows)

    def test_run_gate_issues_receipt_that_both_consumers_can_reopen(self):
        digest = fingerprint(self.video)["sha256"]
        evidence = delivery_gate.evidence_dir(self.job, digest)
        evidence.mkdir(parents=True)
        from test_revision_guard import fixture
        fixture(self.job, digest)
        source = evidence / "source.json"
        write_json(source, {"kind": "source_ranges", "duration_s": 4,
                            "segments": [{"kind": "cover", "start_s": 0, "end_s": 4, "reason": "Narrated image."}]})
        write_json(evidence / "inputs.json",
                   {"sha256": digest, "editor": "Editor", "captions": str(self.captions),
                    "captions_sha256": fingerprint(self.captions)["sha256"], "source_map": source.name,
                    "source_map_sha256": fingerprint(source)["sha256"]})
        write_json(evidence / "blind-review.json",
                   {"sha256": digest, "reviewer": "Reviewer", "reviewer_session": "A1",
                    "reviewed_at": "2026-11-20T16:00:00Z", "method": "Played the export with sound.",
                    "viewing": "continuous-synchronized", "blind": True, "audio": True, "moving_video": True, "whole_film": True,
                    "reviewed_duration_s": 4, "verdict": "PASS", "findings": [],
                    "row_verifications": {"L1": self.verification}})
        write_json(self.rows, {"asked": [self.row]})
        words = [{"w": word, "t": start, "e": end} for word, start, end in self.words]
        speech = Mock(FP="ffprobe", FF="ffmpeg", transcribe=Mock(return_value=(words, "test transcript")))
        shared = types.ModuleType("_shared")
        cut = types.ModuleType("_shared.cut")
        cut.speech = speech
        with patch.dict(sys.modules, {"_shared": shared, "_shared.cut": cut}), \
                patch.object(delivery_gate, "check_cross_family", side_effect=lambda e,c,d,i: (
                    i.update(xreview=fingerprint(source)) or {"result":"PASS"})), \
                patch.object(delivery_gate, "probe", return_value=(4, 30)), \
                patch.object(delivery_gate, "gemini_review", return_value={"result": "PASS", "parts": []}):
            self.assertEqual(delivery_gate.run_gate(self.video, self.job.resolve(), self.rows), 0)
        self.assertEqual(require_receipt(self.video, self.rows, self.job)[0]["result"], "PASS")
        self.assertEqual(checked_review(self.video, self.captions, self.rows, self.job)[1]["asked"][0]["t"], 1.05)

    def test_ledger_rejects_missing_file_and_failed_receipt(self):
        ledger = Path(__file__).with_name("client_ledger.py")
        write_json(self.job / "CLIENT-LEDGER.json", {"sources": [], "items": [], "sweeps": []})
        command = [sys.executable, str(ledger), "gate", str(self.job), "--stage", "deliver"]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("delivery needs --file", result.stdout)
        self.passing_receipt_fixture()
        receipt_path(self.video).unlink()
        result = subprocess.run(command + ["--file", str(self.video), "--rows", str(self.rows)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Delivery blocked", result.stdout)


if __name__ == "__main__":
    unittest.main()
