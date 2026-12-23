"""The edit cap holds even when an editor renders first (2026-12-23: 3 edits on a 2-slot Mac)."""
import json, os, unittest
from unittest.mock import patch
from test_sharing import Fixture as Base, ec, sh, rq, A, B, C


class Bypass(unittest.TestCase):
    setUp = Base.setUp
    rows = Base.rows

    def ask(self, job, pool='heavy'):
        """One look at the line by a new production step. True = it started."""
        t = rq.Ticket(pool, 'render', job, False, drives=[])
        try:
            fd, slot = rq._admit(t, pool, job)
            if fd is None:
                return False
            self.addCleanup(lambda: None)
            os.close(fd)
            rq._write(slot['path'], {})
            return True
        finally:
            t.close()

    def state(self, job, **kw):
        with ec._locked():
            reg = ec._load()
            reg['edits'][job].update(kw)
            ec._save(reg)

    def test_unregistered_joins_line(self):
        self.assertEqual(ec.acquire(A)[0], 0)
        self.assertFalse(self.ask(B))
        self.assertEqual(self.rows()[B]['state'], 'waiting')
        ec.release(A)
        self.assertTrue(self.ask(B))
        self.assertEqual(self.rows()[B]['state'], 'active')
        self.assertEqual(ec.acquire(C)[0], 3)

    def test_stalled_cannot_render(self):
        self.assertEqual(ec.acquire(B)[0], 0)
        self.state(B, state='stalled')
        self.assertEqual(ec.acquire(A)[0], 0)
        self.assertFalse(self.ask(B))
        self.assertFalse(self.ask(B, 'light'))
        self.assertEqual(self.rows()[B]['state'], 'waiting')

    def test_waiting_without_identity(self):
        with patch.dict(os.environ, dict(EDIT_OWNER='')), patch.object(ec, '_who', lambda: ('', '')):
            self.assertEqual(ec.acquire(A)[0], 0)
            self.assertEqual(ec.acquire(B)[0], 3)
            self.assertFalse(self.ask(B))
            self.assertTrue(self.ask(A))

    def test_running_step_is_not_a_pass(self):
        self.assertEqual(ec.acquire(A)[0], 0)
        with patch.object(ec, 'renderq_activity', lambda now=None: {B: dict(live=1, running=1, production=1, last=0)}):
            self.assertEqual(ec.acquire(B)[0], 3)
            self.assertEqual(ec.acquire(B)[0], 3)

    def test_with_dan_keeps_review(self):
        self.assertEqual(ec.acquire(B)[0], 0)
        ec.release(B, review=True, question='q', link='l')
        self.assertEqual(ec.acquire(A)[0], 0)
        self.assertFalse(self.ask(B))
        self.assertEqual((self.rows()[B]['state'], self.rows()[B]['link']), ('with-dan', 'l'))
        self.assertTrue(self.ask(B, 'quick'))

    def test_setup_is_exempt(self):
        ec.JOBS_FILE.write_text(json.dumps(dict(jobs=[dict(id=B, state='finalized')])))
        self.assertEqual(ec.acquire(A)[0], 0)
        self.assertTrue(self.ask(B))

    def test_started_edit_keeps_its_slot_between_steps(self):
        self.assertEqual(ec.acquire(A)[0], 0)
        self.state(A, claim_by=9e9)
        self.assertTrue(self.ask(A))
        self.assertNotIn('claim_by', self.rows()[A])


    def test_extra_slot_is_taken_back(self):
        os.environ['EDITCAP_MAX'] = '2'
        for j in (A, B):
            self.assertEqual(ec.acquire(j)[0], 0)
        self.assertEqual(ec.acquire(C)[0], 3)
        self.state(C, state='active', active_since=9e9)            # what an old process did at 12:16:56
        self.assertFalse(self.ask(C))
        self.assertEqual([self.rows()[j]['state'] for j in (A, B, C)], ['active', 'active', 'paused'])
        self.assertTrue(self.ask(A))
        ec.release(A)
        self.assertEqual(self.rows()[C]['state'], 'active')
        self.assertTrue(self.ask(C))

    def test_extra_running_step_finishes_first(self):
        self.assertEqual(ec.acquire(A)[0], 0)
        self.assertEqual(ec.acquire(B)[0], 3)
        self.state(B, state='active', active_since=9e9)
        reg, now = ec._load(), 9e9
        run = {B: dict(live=1, running=1, production=1, last=0), A: dict(live=1, running=1, production=1, last=0)}
        sh.trim(ec, reg, now, run)
        self.assertEqual(reg['edits'][B]['state'], 'active')
        sh.trim(ec, reg, now, {A: run[A]})
        self.assertEqual(reg['edits'][B]['state'], 'paused')

    def test_busy_lock_is_queued_and_times_out(self):
        import fcntl, subprocess, sys, time
        path = str(ec.DIR/'registry.lock')
        hold = "import fcntl,os,sys,time;f=open(sys.argv[1],'a');fcntl.flock(f,2);print(1,flush=True);time.sleep(float(sys.argv[2]))"
        for secs, limit, ok in ((.4, 5, True), (3, .3, False)):
            p = subprocess.Popen([sys.executable, '-c', hold, path, str(secs)], stdout=subprocess.PIPE)
            p.stdout.readline()
            t = time.time()
            with patch.object(ec, 'LOCK_TIMEOUT_S', limit):
                if ok:
                    with ec._locked():
                        pass
                else:
                    with self.assertRaises(ec.LockTimeout):
                        with ec._locked():
                            pass
            self.assertLess(time.time()-t, 2)
            p.kill(); p.wait(); p.stdout.close()


if __name__ == '__main__':
    unittest.main()
