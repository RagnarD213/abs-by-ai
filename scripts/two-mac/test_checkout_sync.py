#!/usr/bin/env python3
"""Sandbox tests for checkout-sync.py and reconcile-checkout.py. Touches only a temp folder.

    python3 scripts/two-mac/test_checkout_sync.py
"""
import os, shutil, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SYNC = os.path.join(HERE, "checkout-sync.py")


def sh(cwd, *a, ok=True):
    r = subprocess.run(a, cwd=cwd, capture_output=True, text=True)
    if ok and r.returncode != 0:
        raise AssertionError("{} failed: {}{}".format(a, r.stdout, r.stderr))
    return r


class Sandbox(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="checkout-sync-test-")
        self.origin, self.live, self.other = (os.path.join(self.d, n) for n in ("origin.git", "live", "other"))
        sh(self.d, "git", "init", "-q", "--bare", "-b", "main", self.origin)
        sh(self.d, "git", "clone", "-q", self.origin, self.live)
        for repo in (self.live,):
            sh(repo, "git", "config", "user.email", "test@example.com"); sh(repo, "git", "config", "user.name", "Test")
        self.write(self.live, "a.txt", "one\ntwo\nthree\n"); self.write(self.live, "b.txt", "".join("line %d\n" % i for i in range(1, 21)))
        self.write(self.live, "old.txt", "to be deleted upstream\n"); self.write(self.live, "old-edited.txt", "to be deleted upstream\n")
        self.write(self.live, "staged-gone.txt", "a session stages its removal\n")
        sh(self.live, "git", "add", "."); sh(self.live, "git", "commit", "-q", "-m", "base"); sh(self.live, "git", "push", "-q", "origin", "main")
        sh(self.d, "git", "clone", "-q", self.origin, self.other)
        sh(self.other, "git", "config", "user.email", "o@example.com"); sh(self.other, "git", "config", "user.name", "Other")
        self.state = os.path.join(self.d, "state")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def write(self, repo, name, text):
        with open(os.path.join(repo, name), "w") as f:
            f.write(text)

    def read(self, repo, name):
        with open(os.path.join(repo, name)) as f:
            return f.read()

    def upstream(self, msg="upstream"):
        sh(self.other, "git", "add", "-A"); sh(self.other, "git", "commit", "-q", "-m", msg); sh(self.other, "git", "push", "-q", "origin", "main")

    def sync(self, *extra):
        env = dict(os.environ, CHECKOUT_SYNC_REPO=self.live, CHECKOUT_SYNC_STATE=self.state, CHECKOUT_SYNC_HOST="testmac")
        return subprocess.run([sys.executable, SYNC] + list(extra), capture_output=True, text=True, env=env)

    def vs_origin(self):
        return sh(self.live, "git", "rev-list", "--left-right", "--count", "HEAD...origin/main").stdout.split()

    def test_pushes_past_uncommitted_edits_then_levels(self):
        self.write(self.other, "b.txt", self.read(self.other, "b.txt").replace("line 2\n", "line 2 from GitHub\n")); self.upstream()
        self.write(self.live, "a.txt", "one\ntwo\nthree\nfour from this Mac\n"); sh(self.live, "git", "commit", "-q", "-am", "local commit")
        self.write(self.live, "b.txt", self.read(self.live, "b.txt").replace("line 19\n", "line 19 unsaved edit\n"))   # blocks a plain merge
        self.write(self.live, "notes-untracked.txt", "mine\n")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.vs_origin(), ["0", "0"])
        self.assertIn("four from this Mac", sh(self.other, "git", "fetch", "-q") and sh(self.other, "git", "show", "origin/main:a.txt").stdout)
        b = self.read(self.live, "b.txt")
        self.assertIn("line 2 from GitHub", b); self.assertIn("line 19 unsaved edit", b)
        self.assertEqual(sh(self.live, "git", "status", "--porcelain").stdout.split("\n")[:2], [" M b.txt", "?? notes-untracked.txt"])
        self.assertTrue(self.read(self.state, "status.txt").startswith("OK "))

    def test_committed_conflict_stops_and_changes_nothing(self):
        self.write(self.other, "a.txt", "ONE (GitHub)\ntwo\nthree\n"); self.upstream()
        self.write(self.live, "a.txt", "ONE (this Mac)\ntwo\nthree\n"); sh(self.live, "git", "commit", "-q", "-am", "local")
        head = sh(self.live, "git", "rev-parse", "HEAD").stdout
        before = sh(self.other, "git", "rev-parse", "HEAD").stdout
        r = self.sync()
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
        self.assertIn("a.txt", r.stdout)
        self.assertEqual(sh(self.live, "git", "rev-parse", "HEAD").stdout, head)
        self.assertEqual(sh(self.origin, "git", "rev-parse", "main").stdout, before)
        self.assertTrue(self.read(self.state, "status.txt").startswith("STOPPED "))

    def test_upstream_delete_and_staged_removal(self):
        sh(self.other, "git", "rm", "-q", "old.txt", "old-edited.txt"); self.upstream()
        self.write(self.live, "old-edited.txt", "to be deleted upstream\nbut a session here added this\n")
        sh(self.live, "git", "rm", "-q", "staged-gone.txt")                                   # another session's staged work
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.vs_origin(), ["0", "0"])
        self.assertFalse(os.path.exists(os.path.join(self.live, "old.txt")))
        self.assertIn("a session here added this", self.read(self.live, "old-edited.txt"))
        st = sh(self.live, "git", "status", "--porcelain").stdout
        self.assertIn("D  staged-gone.txt", st); self.assertIn("?? old-edited.txt", st)
        backups = [os.path.join(dp, f) for dp, _, fs in os.walk(os.path.join(self.live, "tmp")) for f in fs]
        self.assertTrue(any(p.endswith("/old.txt") for p in backups))

    def test_unsaved_edit_on_the_same_lines_stops_levelling_but_commits_still_reach_github(self):
        self.write(self.other, "a.txt", "one\nTWO (GitHub)\nthree\n"); self.upstream()
        self.write(self.live, "b.txt", self.read(self.live, "b.txt") + "local commit line\n"); sh(self.live, "git", "commit", "-q", "-am", "local")
        self.write(self.live, "a.txt", "one\nTWO (unsaved, this Mac)\nthree\n")
        r = self.sync()
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
        sh(self.other, "git", "fetch", "-q")
        self.assertIn("local commit line", sh(self.other, "git", "show", "origin/main:b.txt").stdout)   # pushed anyway
        self.assertEqual(self.read(self.live, "a.txt"), "one\nTWO (unsaved, this Mac)\nthree\n")         # untouched
        self.assertEqual(self.vs_origin()[0], "0")

    def test_union_files_keep_both_sides_entries(self):
        self.write(self.other, ".gitattributes", "board.md merge=union\n"); self.write(self.other, "board.md", "# ACTIVE\n\nold entry\n"); self.upstream("board")
        sh(self.live, "git", "pull", "-q", "--ff-only")
        self.write(self.other, "board.md", "# ACTIVE\n\nentry from the other Mac\n\nold entry\n"); self.upstream()
        self.write(self.live, "board.md", "# ACTIVE\n\ncommitted entry from this Mac\n\nold entry\n"); sh(self.live, "git", "commit", "-q", "-am", "local board entry")
        r = self.sync()                                                                      # committed on both sides: push path
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        board = self.read(self.live, "board.md")
        self.assertIn("entry from the other Mac", board); self.assertIn("committed entry from this Mac", board)
        sh(self.other, "git", "pull", "-q", "--ff-only")
        self.write(self.other, "board.md", self.read(self.other, "board.md").replace("# ACTIVE\n", "# ACTIVE\n\nsecond entry from the other Mac\n")); self.upstream()
        self.write(self.live, "board.md", board.replace("# ACTIVE\n", "# ACTIVE\n\nUNSAVED entry from this Mac\n"))
        r = self.sync()                                                                      # unsaved here, committed there: levelling path
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        board = self.read(self.live, "board.md")
        self.assertIn("second entry from the other Mac", board); self.assertIn("UNSAVED entry from this Mac", board)
        self.assertEqual(self.vs_origin(), ["0", "0"])
        self.assertIn(" M board.md", sh(self.live, "git", "status", "--porcelain").stdout)

    def jobs(self, **changes):
        import json
        base = {"schema": 1, "jobs": [{"id": "A-1", "state": "ready", "note": "", "rev": 1, "syncedRev": 1},
                                      {"id": "A-2", "state": "ready", "note": "", "rev": 1, "syncedRev": 1}]}
        for i, fields in changes.items():
            next(j for j in base["jobs"] if j["id"] == i.replace("_", "-")).update(fields)
        return json.dumps(base, indent=1, ensure_ascii=False) + "\n"

    def test_jobs_json_merges_job_by_job_and_newer_rev_wins(self):
        import json
        name = "Handoffs/video-editing/jobs.json"
        os.makedirs(os.path.join(self.other, "Handoffs/video-editing")); self.write(self.other, name, self.jobs()); self.upstream("jobs")
        sh(self.live, "git", "pull", "-q", "--ff-only")
        self.write(self.other, name, self.jobs(A_1={"state": "in_progress", "rev": 2}, A_2={"note": "from GitHub", "rev": 2})); self.upstream()
        self.write(self.live, name, self.jobs(A_1={"state": "finalized", "rev": 4, "syncedRev": 4})); sh(self.live, "git", "commit", "-q", "-am", "local job change")
        self.write(self.live, name, self.jobs(A_1={"state": "finalized", "rev": 5, "syncedRev": 4, "note": "unsaved note"}))
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.vs_origin(), ["0", "0"])
        sh(self.other, "git", "pull", "-q", "--ff-only")
        pushed = {j["id"]: j for j in json.loads(self.read(self.other, name))["jobs"]}
        self.assertEqual((pushed["A-1"]["state"], pushed["A-1"]["rev"], pushed["A-1"]["syncedRev"]), ("finalized", 4, 1))
        self.assertEqual(pushed["A-2"]["note"], "from GitHub")
        here = {j["id"]: j for j in json.loads(self.read(self.live, name))["jobs"]}
        self.assertEqual((here["A-1"]["note"], here["A-1"]["rev"], here["A-2"]["note"]), ("unsaved note", 5, "from GitHub"))

    def test_jobs_json_equal_rev_conflict_stops(self):
        name = "Handoffs/video-editing/jobs.json"
        os.makedirs(os.path.join(self.other, "Handoffs/video-editing")); self.write(self.other, name, self.jobs()); self.upstream("jobs")
        sh(self.live, "git", "pull", "-q", "--ff-only")
        self.write(self.other, name, self.jobs(A_1={"state": "in_progress", "rev": 2})); self.upstream()
        self.write(self.live, name, self.jobs(A_1={"state": "finalized", "rev": 2})); sh(self.live, "git", "commit", "-q", "-am", "local job change")
        r = self.sync()
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
        self.assertIn("jobs.json", r.stdout)

    def test_stale_hand_copy_takes_githubs_current_version(self):
        self.write(self.other, "tool.py", "v1\n"); self.upstream("v1")
        self.write(self.live, "tool.py", "v1\n")                                            # hand copy, untracked here
        self.write(self.other, "tool.py", "v1\nv2\n"); self.upstream("v2")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.read(self.live, "tool.py"), "v1\nv2\n")
        self.assertEqual(sh(self.live, "git", "status", "--porcelain", "tool.py").stdout, "")

    def test_record_file_collisions_are_settled_and_code_is_not(self):
        table = "| A | open |\n| B | open |\n| C | open |\n"
        self.write(self.other, "cal.md", "# Calendar\n\n" + table + "\nNotes\n"); self.write(self.other, "tool.py", "x = 1\n"); self.upstream("files")
        sh(self.live, "git", "pull", "-q", "--ff-only")
        self.write(self.other, "cal.md", "# Calendar\n\n" + table.replace("| A | open |", "| A | GitHub took A |") + "\nNotes\nGitHub note\n"); self.upstream()
        self.write(self.live, "cal.md", "# Calendar\n\n" + table.replace("| B | open |", "| B | this Mac took B |") + "\nNotes\nThis Mac note\n")
        sh(self.live, "git", "commit", "-q", "-am", "local calendar")
        r = self.sync()                                                                      # neighbouring rows + two additions at one spot
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        cal = self.read(self.live, "cal.md")
        for s in ("| A | GitHub took A |", "| B | this Mac took B |", "GitHub note", "This Mac note"): self.assertIn(s, cal)
        self.assertEqual(self.vs_origin(), ["0", "0"])
        sh(self.other, "git", "pull", "-q", "--ff-only")
        self.write(self.other, "cal.md", cal.replace("| C | open |", "| C | GitHub took C |")); self.write(self.other, "tool.py", "x = 2\n"); self.upstream()
        self.write(self.live, "cal.md", cal.replace("| C | open |", "| C | this Mac took C |"))            # the same row two ways: a person decides
        r = self.sync()
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr); self.assertIn("cal.md", r.stdout)
        self.assertIn("this Mac took C", self.read(self.live, "cal.md"))
        sh(self.live, "git", "checkout", "-q", "--", "cal.md")
        self.write(self.live, "tool.py", "x = 3\n"); sh(self.live, "git", "commit", "-q", "-am", "local code")
        r = self.sync()                                                                      # code is never settled by rule
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr); self.assertIn("tool.py", r.stdout)

    def test_json_registry_both_macs_append_an_entry(self):
        import json
        dump = lambda entries: json.dumps(entries, indent=1, ensure_ascii=False) + "\n"
        a = {"config": "a.json", "label": "A — first", "planned": "2027-01-04 09:00"}
        self.write(self.other, "waitlist.json", dump([a])); self.upstream("registry")
        sh(self.live, "git", "pull", "-q", "--ff-only")
        self.write(self.other, "waitlist.json", dump([a, {"config": "github.json", "label": "from GitHub"}])); self.upstream()
        mine = [a, {"config": "committed.json", "label": "committed here"}]
        self.write(self.live, "waitlist.json", dump(mine)); sh(self.live, "git", "commit", "-q", "-am", "local entry")
        self.write(self.live, "waitlist.json", json.dumps(mine + [{"config": "unsaved.json", "label": "unsaved here"}], indent=1) + "\n")   # other escaping
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        got = [e["config"] for e in json.loads(self.read(self.live, "waitlist.json"))]
        self.assertEqual(sorted(got), ["a.json", "committed.json", "github.json", "unsaved.json"])
        self.assertEqual(self.vs_origin(), ["0", "0"])
        sh(self.other, "git", "pull", "-q", "--ff-only")
        self.assertEqual(sorted(e["config"] for e in json.loads(self.read(self.other, "waitlist.json"))), ["a.json", "committed.json", "github.json"])
        self.assertEqual(json.loads(self.read(self.live, "waitlist.json"))[0]["label"], "A — first")

    def test_textmerge_rules(self):
        sys.path.insert(0, HERE)
        import textmerge
        m = lambda b, o, t, name="cal.md": textmerge.merge(name, b.encode(), o.encode(), t.encode())[0]
        head, a, b_, c = "# T\n", "| A | open |\n", "| B | open |\n", "| C | open |\n"
        base = head + a + b_ + c
        # a row added right above a row the other side changed
        got = m(base, head + a + "| B | mine |\n" + c, head + a + "| A2 | theirs |\n" + b_ + c)
        self.assertEqual(got.decode(), head + a + "| A2 | theirs |\n| B | mine |\n" + c)
        # the same row changed two ways is refused
        self.assertIsNone(m(base, head + a + "| B | mine |\n" + c, head + a + "| B | theirs |\n" + c))
        # one side's additions contain the other's
        self.assertEqual(m(head, head + "x\ny\n", head + "x\n").decode(), head + "x\ny\n")
        # two different additions at one spot: kept in .md, refused in code
        self.assertEqual(m(head, head + "mine\n", head + "theirs\n").decode(), head + "mine\ntheirs\n")
        self.assertIsNone(m(head, head + "mine\n", head + "theirs\n", "tool.py"))
        # a run of rows: both sides set some rows alike, one side also changed the rows between them (2026-12-03, the
        # master edit list after a hand merge): every row is settled on its own; a row set two ways is still refused
        rows = lambda *v: head + "".join("| {} | {} |\n".format(k, x) for k, x in zip("ABCDE", v))
        got = m(rows(*["open"] * 5), rows("new", "mine", "new", "new", "mine"), rows("new", "open", "new", "new", "open"))
        self.assertEqual(got.decode(), rows("new", "mine", "new", "new", "mine"))
        self.assertIsNone(m(rows(*["open"] * 5), rows("new", "mine", "new", "new", "mine"), rows("new", "theirs", "new", "new", "open")))

    def test_union_merge_does_not_double_an_entry_both_sides_hold(self):
        same = "**Shared entry both Macs hold, long enough to count as an entry line.**\n"
        self.write(self.other, ".gitattributes", "board.md merge=union\n"); self.write(self.other, "board.md", "# ACTIVE\n\nold entry\n"); self.upstream("board")
        sh(self.live, "git", "pull", "-q", "--ff-only")
        self.write(self.other, "board.md", "# ACTIVE\n\n" + same + "**Entry only GitHub has, also long enough to count.**\n\nold entry\n"); self.upstream()
        self.write(self.live, "board.md", "# ACTIVE\n\n**Entry only this Mac has, also long enough to count.**\n" + same + "\nold entry\n")
        sh(self.live, "git", "commit", "-q", "-am", "local board")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        board = self.read(self.live, "board.md")
        self.assertEqual(board.count(same), 1, board)
        self.assertIn("only GitHub has", board); self.assertIn("only this Mac has", board)

    def test_dry_run_changes_nothing(self):
        self.write(self.other, "a.txt", "one\ntwo\nthree\nupstream\n"); self.upstream()
        self.write(self.live, "b.txt", self.read(self.live, "b.txt") + "x\n"); sh(self.live, "git", "commit", "-q", "-am", "local")
        head = sh(self.live, "git", "rev-parse", "HEAD").stdout
        r = self.sync("--dry")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(sh(self.live, "git", "rev-parse", "HEAD").stdout, head)
        self.assertNotEqual(sh(self.origin, "git", "rev-parse", "main").stdout, head)
        self.assertFalse(os.path.exists(os.path.join(self.state, "status.txt")))


if __name__ == "__main__":
    unittest.main(verbosity=1)
