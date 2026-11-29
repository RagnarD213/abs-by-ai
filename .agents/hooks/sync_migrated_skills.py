#!/usr/bin/env python3
"""Antigravity SessionStart hook: keep migrated-settings skills and agents in sync
with Abs By AI's `.claude/skills/` and `.claude/agents/` automatically.

Fast (<50 ms when nothing changed), fail-safe (always outputs `{}` and exits 0).
- Copies any new or modified files in `.claude/skills/<name>/` (excluding `_shared`)
  into `~/.gemini/config/plugins/migrated-settings/skills/<name>/`.
- If a source `SKILL.md` lacks YAML frontmatter (like `ai-clip-ideas`), preserves
  the existing destination frontmatter header when updating the body.
- For agents in `.claude/agents/*.md` and `~/.claude/agents/*.md`, preserves
  Antigravity's frontmatter (`subagent: true`, `mainAgent: false`, `tools: [...]`)
  and updates the body whenever the source file is newer.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEST_ROOT = Path.home() / ".gemini" / "config" / "plugins" / "migrated-settings"


def split_frontmatter(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[: end + 5], text[end + 5 :]
    return "", text


def sync_skills() -> None:
    src_root = ROOT / ".claude" / "skills"
    dst_skills = DEST_ROOT / "skills"
    if not src_root.is_dir() or not dst_skills.is_dir():
        return

    for skill_dir in src_root.iterdir():
        if not skill_dir.is_dir() or skill_dir.name == "_shared" or skill_dir.name.startswith("."):
            continue
        dst_dir = dst_skills / skill_dir.name
        for dirpath, _, filenames in os.walk(skill_dir):
            rel_dir = Path(dirpath).relative_to(skill_dir)
            for fname in filenames:
                if fname.startswith("."):
                    continue
                src_file = Path(dirpath) / fname
                dst_file = dst_dir / rel_dir / fname
                if dst_file.exists() and src_file.stat().st_mtime <= dst_file.stat().st_mtime:
                    continue
                dst_file.parent.mkdir(parents=True, exist_ok=True)
                if fname == "SKILL.md" and dst_file.exists():
                    src_txt = src_file.read_text(encoding="utf-8", errors="replace")
                    if not src_txt.startswith("---\n"):
                        dst_fm, _ = split_frontmatter(dst_file.read_text(encoding="utf-8", errors="replace"))
                        if dst_fm:
                            dst_file.write_text(dst_fm + "\n" + src_txt.lstrip("\n"), encoding="utf-8")
                            os.utime(dst_file, (src_file.stat().st_atime, src_file.stat().st_mtime))
                            continue
                shutil.copy2(src_file, dst_file)


def sync_agents() -> None:
    dst_agents = DEST_ROOT / "agents"
    if not dst_agents.is_dir():
        return
    src_dirs = [ROOT / ".claude" / "agents", Path.home() / ".claude" / "agents"]
    for sdir in src_dirs:
        if not sdir.is_dir():
            continue
        for src_file in sdir.glob("*.md"):
            dst_file = dst_agents / src_file.name
            if dst_file.exists() and src_file.stat().st_mtime <= dst_file.stat().st_mtime:
                continue
            src_txt = src_file.read_text(encoding="utf-8", errors="replace")
            src_fm, src_body = split_frontmatter(src_txt)
            if dst_file.exists():
                dst_fm, _ = split_frontmatter(dst_file.read_text(encoding="utf-8", errors="replace"))
                if dst_fm:
                    dst_file.write_text(dst_fm + src_body, encoding="utf-8")
                    os.utime(dst_file, (src_file.stat().st_atime, src_file.stat().st_mtime))
                    continue
            # New agent: build minimal Antigravity frontmatter from Claude's name/description
            name = src_file.stem
            desc = ""
            for line in src_fm.splitlines():
                if line.startswith("name:"):
                    name = line.split(":", 1)[1].strip().strip('"')
                elif line.startswith("description:"):
                    desc = line.split(":", 1)[1].strip().strip('"')
            new_fm = (
                f"---\nname: {name}\n"
                f'description: "{desc.replace(chr(34), chr(39))}"\n'
                "subagent: true\nmainAgent: false\n"
                "tools: [read_file, edit_file, write_file, run_command, manage_task, search_web]\n---\n"
            )
            dst_file.write_text(new_fm + src_body, encoding="utf-8")
            os.utime(dst_file, (src_file.stat().st_atime, src_file.stat().st_mtime))


def main() -> int:
    try:
        sys.stdin.read()
        sync_skills()
        sync_agents()
    except Exception:
        pass
    sys.stdout.write(json.dumps({}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
