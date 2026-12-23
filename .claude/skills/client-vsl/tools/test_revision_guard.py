import copy
import datetime
import subprocess
import sys
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from client_ledger import source_changes
from delivery_gate import fingerprint, ledger_fingerprint, sha256, write_json
from micro_approval import build, snapshot
from revision_guard import plan_check, review_check


def fixture(job, digest):
    doc = job/"source.txt"
    doc.write_text("Show feet planting.\nStairs A and Card A approved.")
    ledger = {"client": "Test", "sources": [{"id": "S1", "kind": "message", "ref": "thread/1", "itemized": True,
                           "sha256": sha256(doc), "copy": doc.name}],
              "items": [{"id": "L1", "type": "rule", "source": "S1", "status": "open",
                         "quote": "Show feet planting.", "where": "Stairs"}]}
    plan = {"sources": {"S1": sha256(doc)}, "items": {"L1": {"scope": "check", "why": "feet",
            "targets": ["Stairs"]}}, "targets": {"Stairs": {"mode": "motion", "decision": "clear",
            "expect": "feet plant"}}, "uses": [], "no_inserts_reason": "Single recorded take"}
    evidence = job/"delivery"/digest
    evidence.mkdir(parents=True, exist_ok=True)
    write_json(job/"CLIENT-LEDGER.json", ledger)
    write_json(job/"revision-plan.json", plan)
    write_json(job/"rejected-sources.json", [])
    finding = {"observed": "Each foot touched the step", "result": "PASS", "evidence": fingerprint(doc)}
    review = {"sha256": digest, "plan_sha256": sha256(job/"revision-plan.json"),
              "register_sha256": sha256(job/"rejected-sources.json"), "reviewer": "Second",
              "verdict": "PASS", "unresolved": [], "source_coverage": finding, "full_timeline": finding,
              "retained_work": finding, "targets": {"Stairs": dict(finding, film=[1, 3], method="continuous",
               normal_speed=True, contact_checked=True)}, "false_matches": {}}
    write_json(evidence/"revision-review.json", review)
    return ledger, plan, review


class Guards(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.job = Path(tmp.name)
        self.digest = "a"*64
        self.evidence = self.job/"delivery"/self.digest
        self.ledger, self.plan, self.review = fixture(self.job, self.digest)
        self.clip = self.job/"private.mp4"
        self.clip.write_bytes(b"test input")
        self.packet = self.job/"micro-approvals.json"

    def run_review(self):
        write_json(self.job/"revision-plan.json", self.plan)
        self.review["plan_sha256"] = sha256(self.job/"revision-plan.json")
        write_json(self.evidence/"revision-review.json", self.review)
        return review_check(self.job, self.evidence, self.digest, 4, 30, "Editor", {})

    def decisions(self):
        self.ledger["items"].append({"id": "L2", "source": "S1", "type": "approval",
                                     "status": "open", "where": "Stairs Card",
                                     "quote": "Stairs A and Card A approved."})
        self.plan["items"]["L2"] = {"scope": "check", "why": "choices", "targets": ["Stairs", "Card"]}
        self.plan["targets"]["Stairs"]["decision"] = "client"
        self.plan["targets"]["Card"] = {"decision": "client", "mode": "picture", "expect": "photo"}
        write_json(self.job/"revision-plan.json", self.plan)
        write_json(self.job/"CLIENT-LEDGER.json", self.ledger)
        rows = {k: {"timestamp": "00:01", "version": "v1", "status": "approved",
                    "request": "Use <reference>", "question": "Which?",
                    "options": {"A": dict(fingerprint(self.clip), checked=True, label="View")},
                    "approved_sha256": sha256(self.clip), "selected": "A", "approved_version": "v1",
                    "approval_id": "L2", "unconditional": True,
                    "client_words": self.ledger["items"][1]["quote"]} for k in ("Stairs", "Card")}

        for k, row in rows.items():
            path, data = snapshot(self.job, k, row)
            path.parent.mkdir(parents=True)
            write_json(path, data)
        return rows

    def test_changed_choice_cannot_keep_old_version(self):
        rows = self.decisions()
        rows["Card"]["options"]["A"]["label"] = "Another treatment"
        write_json(self.packet, rows)
        with self.assertRaisesRegex(ValueError, "archived packet"):
            plan_check(self.job, self.plan, [], self.ledger)

    def test_packet_omits_approved_and_private_records(self):
        rows = self.decisions()
        rows["Card"]["status"] = "revise"
        write_json(self.packet, rows)
        out = self.job/"test"
        with patch("micro_approval.subprocess.check_output", return_value="audio\nvideo\n"):
            build(self.job, out)
        page = (out/"index.html").read_text()
        self.assertEqual(sorted(p.name for p in out.iterdir()), ["Card-A.mp4", "index.html"])
        self.assertIn("&lt;reference&gt;", page)
        for value in ("autoplay", "Stairs", str(self.job), "private.mp4", "approval_id"):
            self.assertNotIn(value, page)

    def test_missing_audio_prevents_packet(self):
        rows = self.decisions()
        rows["Card"]["status"] = "pending"
        write_json(self.packet, rows)
        with patch("micro_approval.subprocess.check_output", return_value="video\n"):
            with self.assertRaisesRegex(ValueError, "soundtrack"):
                build(self.job, self.job/"test")
        self.assertFalse((self.job/"test").exists())

    def test_every_choice_required_and_bound_to_file(self):
        rows = self.decisions()
        for invalid in ({"status": "pending"}, {"unconditional": False}, {"approved_version": "v0"},
                        {"client_words": "Sounds good"}, {"approved_sha256": "bad"}, {"approval_id": "L1"}):
            with self.subTest(invalid=invalid):
                write_json(self.packet, dict(rows, Card={**rows["Card"], **invalid}))
                with self.assertRaises(ValueError):
                    plan_check(self.job, self.plan, [], self.ledger)
        write_json(self.packet, rows)
        self.assertEqual(len(plan_check(self.job, self.plan, [], self.ledger)), 2)
        self.clip.write_bytes(b"other cut")
        with self.assertRaisesRegex(ValueError, "changed preview"):
            plan_check(self.job, self.plan, [], self.ledger)

    def test_build_waits_for_all_choices_but_planning_stays_open(self):
        rows = self.decisions()
        self.ledger["sweeps"] = [{"when": datetime.datetime.now(datetime.timezone.utc).isoformat()}]
        write_json(self.job/"CLIENT-LEDGER.json", self.ledger)
        brief = self.job/"brief.md"
        brief.write_text("L1 L2")
        cmd = [sys.executable, str(Path(__file__).with_name("client_ledger.py")), "gate",
               str(self.job), "--stage"]
        rows["Card"]["status"] = "pending"
        write_json(self.packet, rows)
        result = subprocess.run(cmd + ["plan"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        result = subprocess.run(cmd + ["build", "--brief", brief], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Card: awaiting explicit client approval", result.stdout + result.stderr)
        rows["Card"]["status"] = "approved"
        write_json(self.packet, rows)
        result = subprocess.run(cmd + ["build", "--brief", brief], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_reuse_scan_requires_resolution_for_every_hit(self):
        ref = dict(fingerprint(self.clip), id="old", start=2, end=6, reason="floating")
        self.plan["items"]["L1"]["rejects"] = ["old"]
        register = self.job/"rejected-sources.json"
        write_json(register, [ref])
        self.review["register_sha256"] = sha256(register)
        write_json(self.evidence/"reuse-scan.json", {"sha256": self.digest, "register": fingerprint(register),
                   "fps": 2, "threshold": .92, "samples": 8, "hits": {"old": [1.25, 1.75]}})
        with self.assertRaisesRegex(ValueError, "every suspected"):
            self.run_review()
        self.review["false_matches"]["old"] = {"times": [1.25], "result": "DIFFERENT SOURCE",
                                              "observed": "Other take", "evidence": fingerprint(self.clip)}
        with self.assertRaisesRegex(ValueError, "unresolved"):
            self.run_review()
        self.review["false_matches"]["old"]["times"].append(1.75)
        self.assertEqual(self.run_review()["result"], "PASS")

    def test_approval_needs_client_source_and_final_comparison(self):
        rows = self.decisions()
        write_json(self.packet, rows)
        self.ledger["sources"][0]["kind"] = "ours"
        with self.assertRaisesRegex(ValueError, "client decision"):
            plan_check(self.job, self.plan, [], self.ledger)
        self.review["targets"]["Card"] = copy.deepcopy(self.review["targets"]["Stairs"])
        with self.assertRaisesRegex(ValueError, "chosen clip"):
            self.run_review()
        for r in self.review["targets"].values():
            r["matched_sha256"] = sha256(self.clip)
        self.assertEqual(self.run_review()["result"], "PASS")

    def test_cumulative_history_and_changed_doc(self):
        self.ledger["items"].append({"id": "Earlier"})
        with self.assertRaisesRegex(ValueError, "Earlier"):
            plan_check(self.job, self.plan, [], self.ledger)
        self.ledger["items"].pop()
        self.ledger["sources"][0]["pending_changes"] = [{"new": "two cubes"}]
        with self.assertRaisesRegex(ValueError, "unresolved"):
            plan_check(self.job, self.plan, [], self.ledger)

    def test_inline_old_section_and_repeated_deletion(self):
        a, b = self.job/"old", self.job/"new"
        a.write_text("Old section\nCloser.\nLater\nSame\nSame")
        b.write_text("Old section\nCloser. Two cubes.\nLater\nSame")
        result = source_changes(a, b)
        self.assertEqual([r["new"] for r in result], ["Closer. Two cubes.", ""])
        self.assertEqual(result[1]["old"], "Same")

    def test_relocated_rejection_and_disjoint_trim(self):
        ref = dict(fingerprint(self.clip), id="old", start=2, end=6, reason="floating")
        self.plan["items"]["L1"]["rejects"] = ["old"]
        self.plan["uses"] = [{"origin": ref["sha256"], "path": str(self.clip),
                              "source": [3, 4], "film": [1, 2]}]
        with self.assertRaisesRegex(ValueError, "rejected footage"):
            plan_check(self.job, self.plan, [ref], self.ledger)
        self.plan["uses"][0]["source"] = [0, 2]
        plan_check(self.job, self.plan, [ref], self.ledger)

    def test_samples_and_incomplete_ending(self):
        r = self.review["targets"]["Stairs"]
        r["method"] = "sampled"
        with self.assertRaisesRegex(ValueError, "sampled"):
            self.run_review()
        self.plan["targets"]["Stairs"]["mode"] = "global"
        r.update(method="whole-film", film=[0, 3], occurrences=[[1, 2]])
        with self.assertRaisesRegex(ValueError, "whole-film"):
            self.run_review()
        r["film"] = [0, 4]
        self.assertEqual(self.run_review()["result"], "PASS")

    def test_refresh_preserves_receipt_until_feedback_changes(self):
        path = self.job/"CLIENT-LEDGER.json"
        a = ledger_fingerprint(path)
        self.ledger["sweeps"] = [{"when": "now"}]
        self.ledger["sources"][0]["rechecked"] = "now"
        write_json(path, self.ledger)
        self.assertEqual(a, ledger_fingerprint(path))
        self.ledger["items"][0]["quote"] = "changed"
        write_json(path, self.ledger)
        self.assertNotEqual(a, ledger_fingerprint(path))
