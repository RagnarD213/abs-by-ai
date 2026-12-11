#!/usr/bin/env python3
"""Antigravity hook adapter for Abs By AI's shared safety checks.

Translates Antigravity's PreToolUse / PostToolUse JSON payload into the format
expected by the existing scripts in `scripts/` (used by Claude Code) so both
Claude and Antigravity enforce the exact same safety rules from one source of
truth without modifying Claude's scripts.

Usage (from `.agents/hooks.json`):
  python3 ./hooks/safety_adapter.py no_http_server
  python3 ./hooks/safety_adapter.py voice_hard_rules
  python3 ./hooks/safety_adapter.py blotato_ad_guard
  python3 ./hooks/safety_adapter.py board_check
  python3 ./hooks/safety_adapter.py git_drift_check
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def run_claude_hook(script_rel: str, claude_payload: dict, timeout: int = 10) -> tuple[int, str, str]:
    script = ROOT / script_rel
    if not script.is_file():
        return 0, "", ""
    env = os.environ.copy()
    env["CLAUDE_PROJECT_DIR"] = str(ROOT)
    proc = subprocess.run(
        [sys.executable, str(script)],
        input=json.dumps(claude_payload),
        text=True,
        capture_output=True,
        cwd=str(ROOT),
        env=env,
        timeout=timeout,
    )
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def pre_allow() -> int:
    sys.stdout.write(json.dumps({"decision": "allow"}))
    return 0


def pre_deny(reason: str) -> int:
    sys.stdout.write(json.dumps({"decision": "deny", "reason": reason or "Blocked by safety hook."}))
    return 0


def handle_no_http_server(tc: dict) -> int:
    cmd = (tc.get("args") or {}).get("CommandLine", "")
    if not cmd:
        return pre_allow()
    rc, _, err = run_claude_hook(
        "scripts/review/hook_no_plain_http_server.py",
        {"tool_name": "Bash", "tool_input": {"command": cmd}},
    )
    return pre_deny(err) if rc == 2 else pre_allow()


def handle_voice_hard_rules(tc: dict) -> int:
    name = tc.get("name", "")
    args = tc.get("args") or {}

    if name == "write_file":
        payload = {
            "tool_name": "Write",
            "tool_input": {
                "file_path": args.get("Path", ""),
                "content": args.get("Content", ""),
            },
        }
    elif name == "edit_file":
        payload = {
            "tool_name": "Edit",
            "tool_input": {
                "file_path": args.get("Path", ""),
                "old_string": args.get("Target", ""),
                "new_string": args.get("Replacement", ""),
            },
        }
    elif name == "run_command":
        cmd = args.get("CommandLine", "")
        if not re.search(r"\b(gdocs|gmail)\b.*\b(draft|send|reply|insert|append|update|replace|write|create)\b", cmd, re.I):
            return pre_allow()
        payload = {"tool_name": "gdocs_or_gmail_cli", "tool_input": {"command": cmd}}
    else:
        return pre_allow()

    rc, _, err = run_claude_hook("scripts/voice/hook_hard_rules.py", payload)
    return pre_deny(err) if rc == 2 else pre_allow()


def handle_blotato_ad_guard(tc: dict) -> int:
    cmd = (tc.get("args") or {}).get("CommandLine", "")
    if not cmd or "blotato" not in cmd.lower():
        return pre_allow()
    if not re.search(r"\b(post|create|schedule|publish|queue|mirror|upload)\b|-X\s*POST", cmd, re.I):
        return pre_allow()
    rc, _, err = run_claude_hook(
        "scripts/blotato/hook_ad_guard.py",
        {"tool_name": "Bash", "tool_input": {"command": cmd}},
    )
    return pre_deny(err) if rc == 2 else pre_allow()


def handle_board_check(event: dict, before: bool) -> int:
    tc = event.get("toolCall") or {}
    args = tc.get("args") or {}
    tool = {"edit_file": "Edit", "write_file": "Write", "run_command": "Bash"}.get(tc.get("name"))
    payload = {
        "tool_name": tool, "tool_use_id": tc.get("id"),
        "session_id": event.get("conversationId"), "cwd": event.get("cwd") or str(ROOT),
        "tool_input": {"file_path": args.get("Path"), "command": args.get("CommandLine", "")},
    }
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts/board-check.py"), "--before" if before else "--hook"],
        input=json.dumps(payload), text=True, capture_output=True, cwd=str(ROOT), timeout=8,
    )
    if before:
        return pre_allow()
    sys.stdout.write("{}")
    if proc.returncode == 2:
        sys.stderr.write(proc.stderr)
        return 2
    return 0


def handle_git_drift_check(tc: dict) -> int:
    cmd = (tc.get("args") or {}).get("CommandLine", "")
    if re.search(r"\bgit\b|safe-push\.sh", cmd):
        script = ROOT / "scripts/git/drift-check.sh"
        if script.is_file():
            proc = subprocess.run(
                [str(script), "--hook"],
                text=True,
                capture_output=True,
                cwd=str(ROOT),
                timeout=5,
            )
            msg = (proc.stdout or proc.stderr).strip()
            if msg:
                sys.stderr.write(msg + "\n")
    sys.stdout.write("{}")
    return 0


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        raw = sys.stdin.read().strip()
        event = json.loads(raw) if raw else {}
    except Exception:
        event = {}

    tc = event.get("toolCall") or {}
    try:
        if mode == "no_http_server":
            return handle_no_http_server(tc)
        if mode == "voice_hard_rules":
            return handle_voice_hard_rules(tc)
        if mode == "blotato_ad_guard":
            return handle_blotato_ad_guard(tc)
        if mode in ("board_before", "board_check"):
            return handle_board_check(event, mode == "board_before")
        if mode == "git_drift_check":
            return handle_git_drift_check(tc)
    except Exception:
        pass

    if mode in ("board_before", "no_http_server", "voice_hard_rules", "blotato_ad_guard"):
        return pre_allow()
    sys.stdout.write("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
