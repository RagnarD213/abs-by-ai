"""Run: python3 -m unittest discover -s scripts/tests -p test_board_check.py"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


class BoardCheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='board-check-')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'scripts').mkdir()
        for name in ('board-check.sh', 'board-check.py'):
            shutil.copy2(ROOT / 'scripts' / name, self.root / 'scripts' / name)
        self.board = self.root / 'AI_COORDINATION.md'
        self.command = json.loads((ROOT / '.claude/settings.json').read_text())['hooks']['PostToolUse'][0]['hooks'][0]['command']

    def run_check(self, text):
        self.board.write_text(text)
        return subprocess.run([str(self.root / 'scripts/board-check.sh')], capture_output=True, text=True, cwd='/tmp')

    def hook(self, tool, path):
        payload = {'tool_name': tool, 'cwd': str(self.root), 'tool_input': {'file_path': str(path)}}
        if tool == 'Bash':
            payload['tool_input'] = {'command': 'echo example >> AI_COORDINATION.md'}
        return subprocess.run(self.command, shell=True, input=json.dumps(payload), capture_output=True, text=True,
                              env={**os.environ, 'CLAUDE_PROJECT_DIR': str(self.root)}, cwd='/tmp')

    def test_word_boundaries(self):
        entry = '**Task** 2026-09-15 ' + 'word ' * 78
        self.assertEqual(self.run_check(entry).returncode, 0)  # exactly 80
        self.assertIn('81 words', self.run_check(entry + 'extra').stderr)
        text = '# Header\n' + 'word ' * 1198
        self.assertEqual(self.run_check(text).returncode, 0)  # exactly 1,200
        self.assertIn('BOARD: 1201', self.run_check(text + 'extra').stderr)

    def test_release_entries(self):
        release = self.root / 'Docs/RELEASE_LEDGER.md'
        release.parent.mkdir()
        release.write_text('# Releases\n' + 'word ' * 1300 + '\n**Queued** 2026-12-11')
        self.assertEqual(self.hook('Edit', release).returncode, 0)
        release.write_text('**Undated release**')
        self.assertEqual(self.hook('Edit', release).returncode, 2)

    def test_entries_and_dates(self):
        text = '# Active\n**Missing** needs a date.\n\n- **Oversized** 2026-09-15 ' + 'word ' * 81
        result = self.run_check(text)
        self.assertEqual(result.returncode, 1)
        self.assertIn('[Missing]: no date', result.stderr)
        self.assertIn('[Oversized]', result.stderr)
        self.assertIn('entry limit 80', result.stderr)
        self.assertEqual(self.run_check('**Task** bad 2026-02-30; `handoff-2026-09-15.md`').returncode, 1)
        self.assertEqual(self.run_check('**Task** updated 09-15.\n\n# Next\n' + 'word ' * 90).returncode, 0)
        self.assertEqual(self.run_check('**Task** 2026-09-15\n  **Inline emphasis** is a continuation.').returncode, 0)

    def test_over_budget_edit_through_configured_hook(self):
        original = '# ACTIVE\n**A dated test entry** 2026-12-11'
        self.board.write_text(original)
        self.assertEqual(self.hook('Edit', self.board).returncode, 0)
        # Test edit of an isolated board copy; never overwrite another session's live board.
        self.board.write_text(original + '\n# Temporary budget test\n' + 'overflow ' * 1201)
        for tool in ('Edit', 'Write', 'MultiEdit'):
            result = self.hook(tool, self.board)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn('BOARD:', result.stderr)
            self.assertIn('limit 1,200', result.stderr)
        self.assertEqual(self.hook('Edit', self.root / 'other.md').returncode, 0)
        self.board.write_text(original)
        self.assertEqual(self.hook('Edit', 'AI_COORDINATION.md').returncode, 0)
        self.board.write_text('**Undated entry** needs a date')
        result = self.hook('Edit', self.board)
        self.assertEqual(result.returncode, 2)
        self.assertIn('[Undated entry]: no date', result.stderr)

    def event(self, before, tool, target, session='a', call='test', adapter=False):
        if adapter:
            folder = self.root / '.agents/hooks'
            folder.mkdir(parents=True, exist_ok=True)
            script = folder / 'safety_adapter.py'
            shutil.copy2(ROOT / '.agents/hooks/safety_adapter.py', script)
            payload = {'conversationId': session, 'cwd': str(self.root),
                       'toolCall': {'id': call, 'name': tool, 'args': {
                           'CommandLine' if tool == 'run_command' else 'Path': str(target)}}}
            cmd = ['python3', str(script), 'board_before' if before else 'board_check']
        else:
            payload = {'session_id': session, 'tool_use_id': call, 'tool_name': tool,
                       'cwd': str(self.root), 'tool_input': {
                           'command' if tool == 'Bash' else 'file_path': str(target)}}
            event = 'PreToolUse' if before else 'PostToolUse'
            rules = json.loads((ROOT / '.claude/settings.json').read_text())['hooks'][event]
            command = next(h['command'] for rule in rules for h in rule['hooks']
                           if 'board-check' in h['command'])
            cmd = ['sh', '-c', command]
        return subprocess.run(cmd, input=json.dumps(payload), capture_output=True, text=True,
                              env={**os.environ, 'CLAUDE_PROJECT_DIR': str(self.root)}, cwd='/tmp')

    def test_only_the_call_that_changes_content_fails(self):
        for tool in ('Edit', 'Write', 'MultiEdit', 'Bash', 'write_file', 'edit_file', 'run_command'):
            shell = tool in ('Bash', 'run_command')
            target = 'echo added >> AI_COORDINATION.md' if shell else self.board
            def run(before, session='a', call='test'):
                return self.event(before, tool, target, session, call, adapter='_' in tool)
            self.board.write_text('full ' * 1201)
            self.assertEqual(run(True).returncode, 0)
            self.board.touch()
            self.assertEqual(run(False).returncode, 0)
            self.assertEqual(run(True).returncode, 0)
            self.board.write_text('new ' * 1202)
            self.assertEqual(run(False, session='b').returncode, 0)
            self.assertEqual(run(False, call='other').returncode, 0)
            result = run(False)
            self.assertEqual(result.returncode, 2, (tool, result.stderr))
            self.assertIn('BOARD: 1202', result.stderr)
            self.assertEqual(run(False).returncode, 0)

    def test_independent_targets_and_concurrent_reads(self):
        release = self.root / 'Docs/RELEASE_LEDGER.md'
        release.parent.mkdir()
        self.board.write_text('over ' * 1201)
        release.write_text('**Undated**')
        for tool in ('Bash', 'run_command'):
            def run(before, command):
                return self.event(before, tool, command, adapter=tool == 'run_command')
            for command in ('cat AI_COORDINATION.md', 'echo hello', 'git diff -- AI_COORDINATION.md'):
                self.assertEqual(run(True, command).returncode, 0)
                self.board.write_text(self.board.read_text() + 'more ')
                self.assertEqual(run(False, command).returncode, 0)
            command = 'cat AI_COORDINATION.md >> Docs/RELEASE_LEDGER.md'
            self.assertEqual(run(True, command).returncode, 0)
            release.write_text(release.read_text() + ' updated')
            result = run(False, command)
            self.assertEqual(result.returncode, 2)
            self.assertIn('Undated', result.stderr)
            self.assertNotIn('BOARD:', result.stderr)

    def test_other_paths_do_not_trigger_checks(self):
        self.board.write_text('full ' * 1201)
        for tool in ('Edit', 'write_file'):
            path = self.root / 'archive/AI_COORDINATION.md'
            self.assertEqual(self.event(False, tool, path, adapter=tool == 'write_file').returncode, 0)


if __name__ == '__main__':
    unittest.main()
