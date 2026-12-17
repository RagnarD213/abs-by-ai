#!/usr/bin/env python3
"""End-to-end run of runner.py with a FAKE editor/reviewer program: no AI session, no allowance, no real job.
Proves the slot mechanics: one edit -> one independent review -> delivered or parked, claim released,
scoreboard row complete. Also the parked (BLOCKED.md) and the signed-out paths.

  python3 scripts/edit-queue/tests/test_runner_end_to_end.py
"""
import json, os, stat, subprocess, sys, tempfile, unittest

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAKE = r'''#!/usr/bin/env python3
import sys, os, re, json, time, datetime, hashlib
if sys.argv[1:3]==['login','status']:
    print('Not logged in' if os.environ.get('FAKE_MODE')=='reviewer_signed_out' else 'Logged in using ChatGPT');sys.exit(1 if os.environ.get('FAKE_MODE')=='reviewer_signed_out' else 0)
if sys.argv[1:3]==['auth','status']:
    print(json.dumps({'loggedIn':True}));sys.exit(0)
prompt = sys.stdin.read()
if prompt.startswith('{'):
    request=json.loads(prompt)
    expected = os.environ.get("FAKE_EXPECT_EDITOR","opus")
    assert request["editor"]==expected and request["videos"] and request["fable"] is False
    prompt="INDEPENDENT REVIEW review 1 work directory is `"+request["directory"]+"`"
mode = os.environ.get("FAKE_MODE", "ok")
wd = re.search(r"work directory is `([^`]+)`|`([^`]+)/DELIVERY.json`", prompt)
wd = wd.group(1) or wd.group(2)
if mode == "signedout":
    print("Not logged in · Please run /login"); sys.exit(1)
if mode == "usage":
    print("You've hit your monthly spend limit · your session limit resets 9pm"); sys.exit(1)
if mode == "sleep":
    time.sleep(2); sys.exit(0)
if "INDEPENDENT REVIEW" in prompt:
    if mode == "review_sleep":
        time.sleep(2); sys.exit(0)
    n = int(re.search(r"review (\d+)", prompt).group(1))
    verdict = "VERDICT: DOES NOT SHIP" if mode == "review_fail" else "VERDICT: SHIP"
    open(os.path.join(wd, f"QUEUE-REVIEW-{n}.md"), "w").write(verdict + "\nGood pace.\nCaption late at 0:12.\n")
elif mode == "blocked":
    open(os.path.join(wd, "BLOCKED.md"), "w").write("The approved vertical master is missing.\nNeed the file.\n")
elif mode.startswith("phase2") and "THIS LAUNCH IS STAGE ONE" in prompt:
    sys.path.insert(0, os.environ["EDIT_QUEUE_PKG"]); import asset_approval as asset
    def put(name, body):
        p=os.path.join(wd,name); open(p,"wb").write(body); return {"path":p,"sha256":asset.sha256(p)}
    draft,start,end=put("DRAFT-fixture.mp4",b"draft placeholder"),put("start.png",b"start"),put("end.png",b"end")
    item={"id":"AI-1","type":"ai_motion","in":1.0,"out":2.0,"duration":1.0,
          "spoken_beat":"fixture beat","intended_action":"fixture motion","affected_scenes":["scene-2"],
          "boundary_joins":["join-1"],"estimated_usd":0.05,
          "placeholder":{"label":"PLACEHOLDER — AI-1","sha256":"0"*64},"start_frame":start,"end_frame":end,
          "approval":{"status":"pending","selected_hashes":[],"words":None,"timestamp":None,"selection_fingerprint":None},"final_clip":None}
    packet={"schema_version":1,"video_id":"AV-01","revision":0,"status":"approval_required","draft":draft,
            "prior_paid_spend_usd":0,"items":[item]}
    pp=os.path.join(wd,"placeholders.json"); packet=asset.write_packet(pp,packet,wd)
    marker={"schema":1,"gate":"DRAFT","revision_count":0,"packet":pp,
            "packet_material_fingerprint":asset.packet_material_fingerprint(packet),"draft_sha256":draft["sha256"],
            "stage_one_ended":datetime.datetime.now().astimezone().isoformat(timespec="seconds"),"full_render_count":1,
            "generation_spend_usd":0.02,"paid_provider_costs":[{"provider":"fake-motion","purpose":"failed synthetic attempt","usd":0.02,"status":"failed"},{"provider":"none-stage-one","usd":0}]}
    if mode == "phase2_wait":
        until=time.time()+8
        while time.time()<until and not os.path.exists(os.path.join(wd,"release-stage-one")): time.sleep(.05)
    else:
        time.sleep(1.05)
    marker["stage_one_ended"]=datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    json.dump(marker,open(os.path.join(wd,"DRAFT-DELIVERY.json"),"w"))
elif mode.startswith("phase2") and "THIS LAUNCH IS FINISHING" in prompt:
    sys.path.insert(0, os.environ["EDIT_QUEUE_PKG"]); import asset_approval as asset
    pp=os.path.join(wd,"placeholders.json"); packet=asset.read_packet(pp,wd,require_approved=True)
    clip=os.path.join(wd,"AI-1-final.mp4"); open(clip,"wb").write(b"approved motion")
    final=os.path.join(wd,"FINAL-fixture.mp4"); open(final,"wb").write(b"final no placeholder")
    sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
    watch=os.path.join(wd,"watch.json")
    json.dump({"watch_version":"1.1.0","sha256":sha(final),"inspected":True,"reviewed":1,"boundaries":1,
               "sheets":["sheet.jpg"],"strips":[],"judged":[{"image":"sheet.jpg","verdict":"clean"}],
               "judged_by":"fake","checklist":["placeholder"]},open(watch,"w"))
    asset.mark_complete(pp,{"AI-1":clip},final,wd,watch_log=watch)
    json.dump({"gate_version":os.environ["EDIT_QUEUE_TEST_GATE_VERSION"],"format":"ad16x9","verdict":"PASS","sha256":sha(final),
               "rows":{"compliance:placeholder":{"ok":True}}},open(final+".deliver_gate.json","w"))
    json.dump({"status":"not_applicable","reason":"synthetic fixture"},open(os.path.join(wd,"PRE_RENDER_CHECK.json"),"w"))
    json.dump({"files":[final],"review_copy":final,"gate":"PASS","generation_spend_usd":0,
               "revision_count":0,"approved_elements":["stage-one draft"],"placeholders":pp,"watch_log":watch,
               "asset_rebuild":{"rebuilt_scenes":["scene-2"],"rebuilt_joins":["join-1"],"reused_scenes":["scene-1"],
                                  "reused_assets":[],"full_render_count":2},
               "reuse":{"scenes":{"status":"mixed","evidence":"scene-1 reused; scene-2 rebuilt"},
                        "audio":{"status":"reused","evidence":"same fixture hash"},
                        "transcript":{"status":"reused","evidence":"same fixture hash"},
                        "assets":{"status":"rebuilt","evidence":pp}},
               "paid_provider_costs":[{"provider":"none-finishing","usd":0}],"summary":"phase2"},
              open(os.path.join(wd,"DELIVERY.json"),"w"))
else:
    open(os.path.join(wd, "cut.mp4"), "w").write("x")
    json.dump({"status": "not_applicable", "reason": "fake test has no source selection"}, open(os.path.join(wd, "PRE_RENDER_CHECK.json"), "w"))
    json.dump({"files": [wd + "/cut.mp4"], "review_copy": wd + "/cut.mp4", "gate": "PASS", "generation_spend_usd": 0,
               "revision_count": 0, "approved_elements": ["fake audio"],
               "reuse": {k: {"status": "not_applicable", "reason": "fake test"} for k in ("scenes", "audio", "transcript", "assets")},
               "paid_provider_costs": [{"provider": "none", "usd": 0}], "summary": "s"}, open(os.path.join(wd, "DELIVERY.json"), "w"))
'''


class EndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="eq-e2e-")
        fake = os.path.join(self.tmp, "fake-exec"); open(fake, "w").write(FAKE); os.chmod(fake, os.stat(fake).st_mode | stat.S_IEXEC)
        import shutil
        self.pkg = os.path.join(self.tmp,"scripts","edit-queue")
        shutil.copytree(PKG, self.pkg, ignore=shutil.ignore_patterns("tests","__pycache__","runtime-bin"))
        review_dir = os.path.join(self.tmp,".claude","skills","_shared","xreview")
        os.makedirs(review_dir)
        for component in ("deliver", "editroute", "editcap", "renderq", "audio"):
            os.symlink(os.path.join(os.path.dirname(os.path.dirname(PKG)), ".claude/skills/_shared", component), os.path.join(os.path.dirname(review_dir), component))
        shutil.copy(fake, os.path.join(review_dir,"queue_review.py"))
        cfg = json.load(open(os.path.join(PKG, "config.json")))
        cfg["paused_groups"] = []  # This file uses fake ads to exercise the runner, not live production.
        cfg["work_root"] = os.path.join(self.tmp, "work"); os.makedirs(cfg["work_root"])
        for executor_name,ex in cfg["executors"].items():
            ex.pop("binary_glob", None); ex["binary"] = fake; ex["auth_check"] = ["login","status"] if executor_name=="codex" else ["auth","status"]
        json.dump(cfg, open(os.path.join(self.tmp, "config.json"), "w"))
        json.dump({"jobs": [{"id": "AV-01", "state": "ready", "size": "S", "order": 1, "title": "t", "file": "", "claude": "edit it", "codex": "edit it", "rev": 1}]},
                  open(os.path.join(self.tmp, "jobs.json"), "w"))
        router=os.path.join(self.tmp,'fixture-router.py')
        open(router,'w').write("import sys,json;print('m6' if 'whoami' in sys.argv else json.dumps({'host':'m6','why':['isolated fake owner']}))")
        self.env = dict(os.environ, EDIT_QUEUE_PROJECT_ROOT=os.path.dirname(os.path.dirname(PKG)), EDIT_QUEUE_DIR=self.tmp, EDIT_QUEUE_NO_DRIVE="1", EDIT_QUEUE_CONFIG=os.path.join(self.tmp, "config.json"),
                        EDIT_QUEUE_SCOREBOARD=os.path.join(self.tmp, "scoreboard.json"), EDIT_QUEUE_PKG=self.pkg,
                        EDIT_QUEUE_PAUSE_FILE=os.path.join(self.tmp, "PAUSE"),
                        EDIT_QUEUE_SNAPSHOT=os.path.join(self.tmp,"review-snapshot.html"),EDIT_QUEUE_ROUTER=router)
        gate_file = os.path.join(PKG, "..", "..", ".claude", "skills", "_shared", "deliver", "gate.py")
        gate_text = open(gate_file, encoding="utf-8").read()
        import re
        self.env["EDIT_QUEUE_TEST_GATE_VERSION"] = re.search(r'^GATE_VERSION\s*=\s*"([^"]+)"', gate_text, re.M).group(1)

    def go(self, mode, no_budget=False):
        env = dict(self.env, FAKE_MODE=mode)
        code = ("import sys,os; sys.path.insert(0, %r); import eq_common as eq; eq.unshadow(); d=eq.sibling('dispatcher'); q=eq.sibling('queue');"
                "cfg=eq.load_config(); print(d.launch('AV-01','claude',cfg,no_budget=%r)); "
                "import time\n"
                "for _ in range(200):\n"
                "    time.sleep(0.1)\n"
                "    if 'claim' not in q.find(q.load(),'AV-01'): break\n") % (self.pkg, no_budget)
        subprocess.run([sys.executable, "-c", code], env=env, check=True, capture_output=True, timeout=60)
        job = json.load(open(os.path.join(self.tmp, "jobs.json")))["jobs"][0]
        row = json.load(open(os.path.join(self.tmp, "scoreboard.json")))["runs"][-1]
        return job, row

    def test_unavailable_cross_reviewer_keeps_candidate_without_substituting_model(self):
        job,row=self.go('reviewer_signed_out')
        self.assertEqual(job['state'],'needs');self.assertEqual(row['outcome'],'auth_failed')
        self.assertEqual(row['reviewer_verdicts'],[])
        self.assertEqual(len(row['model_usage']),1)
        self.assertTrue(os.path.isfile(os.path.join(self.tmp,'work','AV-01','DELIVERY.json')))
        self.assertIn('no model substitution',job['note'])

    def test_one_review_then_ship(self):
        job, row = self.go("ok")
        self.assertEqual(job["state"], "delivered"); self.assertNotIn("claim", job); self.assertTrue(job["queue_owned"])
        self.assertEqual(row["reviewer_verdicts"], ["SHIP"]); self.assertEqual(row["revision_rounds"], 0)
        self.assertEqual(row["outcome"], "delivered"); self.assertEqual(row["first_pass_gate"], "PASS"); self.assertIsNotNone(row["ended"])
        self.assertFalse(row["budget"]["exceeded"])
        self.assertEqual(row["budget"]["hours_allowed"], 2.5)
        self.assertEqual(len(row["model_usage"]), 2)
        self.assertIsNone(row["model_usage"][0]["input_tokens"])
        log = open(os.path.join(self.tmp, "work", "AV-01", "queue-run.log")).read()
        for part in ("stage-one session", "review-1 session"):
            self.assertIn(part, log)
        self.assertNotIn("revision-1 session", log)
        self.assertNotIn("review-2 session", log)

    def test_rejected_review_parks_without_automatic_fix_loop(self):
        job, row = self.go("review_fail")
        self.assertEqual(job["state"], "needs")
        self.assertEqual(row["reviewer_verdicts"], ["DOES NOT SHIP"])
        self.assertEqual(row["outcome"], "parked")
        log = open(os.path.join(self.tmp, "work", "AV-01", "queue-run.log")).read()
        self.assertNotIn("revision-1 session", log)
        self.assertNotIn("review-2 session", log)

    def test_blocked_parks_as_needs(self):
        job, row = self.go("blocked")
        self.assertEqual(job["state"], "needs"); self.assertIn("approved vertical master is missing", job["note"])
        self.assertEqual(row["outcome"], "parked"); self.assertNotIn("claim", job)

    def test_signed_out_goes_back_in_line_and_backs_off(self):
        job, row = self.go("signedout")
        self.assertEqual(row["outcome"], "auth_failed"); self.assertEqual(job["state"], "ready"); self.assertNotIn("claim", job)
        self.assertIsNone(row["paid_provider_costs"][0]["usd"])
        self.assertIn("unavailable", row["paid_provider_costs"][0]["reason"])

    def test_usage_limit_still_returns_ready_for_two_hour_backoff(self):
        job, row = self.go("usage")
        self.assertEqual(row["outcome"], "usage_limited")
        self.assertEqual(job["state"], "ready")
        self.assertNotIn("claim", job)

    def test_tiny_budget_parks_as_needs_and_keeps_work(self):
        cfg_path = os.path.join(self.tmp, "config.json")
        cfg = json.load(open(cfg_path))
        cfg["budget"]["sizes"]["S"]["edit_hours"] = 0.00003
        json.dump(cfg, open(cfg_path, "w"))
        job, row = self.go("sleep")
        wd = os.path.join(self.tmp, "work", "AV-01")
        self.assertEqual(job["state"], "needs")
        self.assertNotIn("claim", job)
        self.assertTrue(os.path.isdir(wd))
        self.assertEqual(row["outcome"], "budget_exceeded")
        self.assertTrue(row["budget"]["exceeded"])
        self.assertEqual(row["budget"]["renders_used"], 0)
        self.assertIn("budget exceeded after", job["note"])
        self.assertTrue(json.load(open(os.path.join(wd, "BUDGET.json")))["exceeded"])

    def test_no_budget_lifts_tiny_cap_and_is_logged(self):
        cfg_path = os.path.join(self.tmp, "config.json")
        cfg = json.load(open(cfg_path))
        cfg["budget"]["sizes"]["S"]["edit_hours"] = 0.00003
        cfg["budget"]["sizes"]["S"]["full_renders"] = 1
        json.dump(cfg, open(cfg_path, "w"))
        job, row = self.go("ok", no_budget=True)
        self.assertEqual(job["state"], "delivered")
        self.assertFalse(row["budget"]["enabled"])
        self.assertEqual(row["budget"]["source"], "no-budget override")
        self.assertIn("launch-one --no-budget", open(os.path.join(self.tmp, "work", "AV-01", "queue-run.log")).read())

    def test_tiny_review_budget_parks_the_finished_candidate(self):
        cfg_path = os.path.join(self.tmp, "config.json")
        cfg = json.load(open(cfg_path))
        cfg["budget"]["sizes"]["S"]["review_hours"] = 0.00003
        json.dump(cfg, open(cfg_path, "w"))
        job, row = self.go("review_sleep")
        self.assertEqual(job["state"], "needs")
        self.assertEqual(row["outcome"], "budget_exceeded")
        self.assertTrue(row["budget"]["exceeded"])
        self.assertIn("review clock expired", job["note"])
        self.assertTrue(os.path.isfile(os.path.join(self.tmp, "work", "AV-01", "DELIVERY.json")))

    def test_phase2_approval_while_running_then_one_finishing_and_one_review(self):
        env = dict(self.env, FAKE_MODE="phase2_wait")
        launch = ("import sys;sys.path.insert(0,%r);import eq_common as eq;eq.unshadow();"
                  "d=eq.sibling('dispatcher');print(d.launch('AV-01','claude',eq.load_config()))") % self.pkg
        subprocess.run([sys.executable, "-c", launch], env=env, check=True, capture_output=True)
        wd = os.path.join(self.tmp, "work", "AV-01")
        for _ in range(100):
            if os.path.exists(os.path.join(wd, "placeholders.json")): break
            __import__("time").sleep(.05)
        decide = ("import sys;sys.path.insert(0,%r);import eq_common as eq;eq.unshadow();"
                  "r=eq.sibling('review_page');print(r.record_asset_decisions('AV-01',[{'id':'AI-1','status':'approved','words':'Use these exact frames.'}]))") % self.pkg
        subprocess.run([sys.executable, "-c", decide], env=env, check=True, capture_output=True)
        live = json.load(open(os.path.join(self.tmp, "jobs.json")))["jobs"][0]
        self.assertEqual(live["state"], "in_progress"); self.assertIn("claim", live)
        __import__("time").sleep(1.1)
        open(os.path.join(wd, "release-stage-one"), "w").close()
        for _ in range(200):
            __import__("time").sleep(.05)
            first = json.load(open(os.path.join(self.tmp, "jobs.json")))["jobs"][0]
            if "claim" not in first: break
        self.assertEqual(first["state"], "frames_approved")
        env["FAKE_MODE"] = "phase2"
        subprocess.run([sys.executable, "-c", launch], env=env, check=True, capture_output=True)
        for _ in range(200):
            __import__("time").sleep(.05)
            final_job = json.load(open(os.path.join(self.tmp, "jobs.json")))["jobs"][0]
            if "claim" not in final_job: break
        self.assertEqual(final_job["state"], "delivered")
        rows = json.load(open(os.path.join(self.tmp, "scoreboard.json")))["runs"]
        self.assertEqual(len(rows), 1, "stage one and finishing are one logical scoreboard row")
        self.assertEqual(rows[0]["reviewer_verdicts"], ["SHIP"])
        self.assertEqual([x["role"] for x in rows[0]["model_usage"]],
                         ["stage-one editor", "finishing editor", "independent reviewer"])
        self.assertEqual(rows[0]["asset_flow"]["approval_submissions"], 1)
        self.assertEqual(rows[0]["asset_flow"]["rebuilt_scenes"], ["scene-2"])
        self.assertEqual(rows[0]["paid_provider_costs"],
                         [{"provider":"fake-motion","purpose":"failed synthetic attempt","usd":0.02,"status":"failed"},
                          {"provider":"none-stage-one","usd":0},{"provider":"none-finishing","usd":0}])
        self.assertEqual(rows[0]["generation_spend_usd"],0.02)
        self.assertLess(rows[0]["asset_flow"]["packet_visible_at"], rows[0]["asset_flow"]["stage_one_ended"])

    def test_phase2_after_exit_approval_moves_state_and_rejection_parks_without_review(self):
        job, row = self.go("phase2")
        self.assertEqual(job["state"], "draft_review")
        self.assertEqual(row["reviewer_verdicts"], [])
        self.assertEqual([x["role"] for x in row["model_usage"]], ["stage-one editor"])
        decide = ("import sys;sys.path.insert(0,%r);import eq_common as eq;eq.unshadow();"
                  "r=eq.sibling('review_page');print(r.record_asset_decisions('AV-01',[{'id':'AI-1','status':'rejected','words':'The motion is too artificial.'}]))") % self.pkg
        subprocess.run([sys.executable, "-c", decide], env=dict(self.env, FAKE_MODE="phase2"), check=True, capture_output=True)
        parked = json.load(open(os.path.join(self.tmp, "jobs.json")))["jobs"][0]
        self.assertEqual(parked["state"], "draft_review")
        decide = decide.replace("'rejected','words':'The motion is too artificial.'", "'approved','words':'Use the exact frame pair.'")
        subprocess.run([sys.executable, "-c", decide], env=dict(self.env, FAKE_MODE="phase2"), check=True, capture_output=True)
        approved = json.load(open(os.path.join(self.tmp, "jobs.json")))["jobs"][0]
        self.assertEqual(approved["state"], "frames_approved")
        tick = ("import sys,datetime,time;sys.path.insert(0,%r);import eq_common as eq;eq.unshadow();"
                "d=eq.sibling('dispatcher');q=eq.sibling('queue');cfg=eq.load_config();"
                "facts={'now':datetime.datetime.now(),'pause_file':False,'free_gb':1000,'idle_seconds':99999,"
                "'foreign_builds':0,'auth':{x:(True,'') for x in cfg['executors']},'pid_alive':q.pid_alive,"
                "'master':'','board':'','work_dirs':{'AV-01':['isolated-existing-workdir']},'missing_sources':{'AV-01':[]}};"
                "d.gather=lambda _cfg,_data:facts;print(d.tick(False));"
                "\nfor _ in range(200):\n time.sleep(.05)\n"
                " if 'claim' not in q.find(q.load(),'AV-01'): break\n"
                "print(d.tick(True))") % self.pkg
        ran = subprocess.run([sys.executable, "-c", tick], env=dict(self.env, FAKE_MODE="phase2", FAKE_EXPECT_EDITOR="astra"),
                             check=True, capture_output=True, text=True, timeout=60)
        self.assertIn("LAUNCH: AV-01 ->", ran.stdout)
        self.assertIn("launching nothing", ran.stdout, "the next ordinary tick must not launch finishing twice")
        finished = json.load(open(os.path.join(self.tmp, "jobs.json")))["jobs"][0]
        rows = json.load(open(os.path.join(self.tmp, "scoreboard.json")))["runs"]
        self.assertEqual(finished["state"], "delivered")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["reviewer_verdicts"], ["SHIP"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
