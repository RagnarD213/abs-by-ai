#!/usr/bin/env python3
"""Initialize a four-AI blind section-by-section VSL copy contest workspace."""
import argparse
import datetime
import json
from pathlib import Path

CONTESTANTS = ["fable", "opus", "neon", "astra"]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", required=True, help="Contest folder, e.g. Contest/copy-contest-my-vsl-20261201")
    ap.add_argument("--title", required=True, help="Human-readable VSL title")
    ap.add_argument("--intro-file", required=True, help="Path to Dan's verbatim intro text file")
    ap.add_argument("--sections-file", required=True, help="Path to ordered sections JSON file")
    ap.add_argument("--research-path", default="", help="Optional path to shared research packet or brief")
    args = ap.parse_args()

    root = Path(args.dir).resolve()
    (root / "entries").mkdir(parents=True, exist_ok=True)
    (root / "packets").mkdir(parents=True, exist_ok=True)

    intro = Path(args.intro_file).read_text(encoding="utf-8").strip()
    sections = json.loads(Path(args.sections_file).read_text(encoding="utf-8"))
    if not isinstance(sections, list) or not sections:
        raise SystemExit("sections-file must be a non-empty JSON list of section objects.")

    seen = set()
    clean_sections = []
    for idx, sec in enumerate(sections, 1):
        sid = str(sec.get("id") or f"sec-{idx:02d}").strip()
        if sid in seen:
            raise SystemExit(f"Duplicate section id: {sid}")
        seen.add(sid)
        clean_sections.append({
            "id": sid,
            "order": idx,
            "title": str(sec["title"]).strip(),
            "outline": str(sec.get("outline", "")).strip(),
            "model_ref": str(sec.get("model_ref", "")).strip(),
        })

    contest = {
        "title": args.title.strip(),
        "created": datetime.date.today().isoformat(),
        "contestants": CONTESTANTS,
        "research_path": args.research_path,
        "intro_verbatim": intro,
        "sections": clean_sections,
        "locked_winners": {},
    }
    (root / "contest.json").write_text(json.dumps(contest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Entry template
    tpl = {
        "contestant": "<fable|opus|neon|astra>",
        "round": 1,
        "sections": {
            s["id"]: {
                "spoken": f"Write spoken copy for '{s['title']}' here. Keep [FILMING CUES] on their own lines. Zero em/en dashes.",
                "notes": [
                    "Put study links, verbatim quotes, label-dose checks, and open questions for Dan here (outside spoken copy)."
                ],
            }
            for s in clean_sections
        },
    }
    (root / "entries" / "_template.json").write_text(json.dumps(tpl, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Shared contestant brief
    sec_lines = []
    for s in clean_sections:
        sec_lines.append(f"### {s['order']}. {s['title']} (id: `{s['id']}`)")
        if s["model_ref"]:
            sec_lines.append(f"- **Pacing / model reference:** {s['model_ref']}")
        if s["outline"]:
            sec_lines.append(f"- **Dan's outline & instructions:**\n{s['outline']}")
        sec_lines.append("")

    brief = "\n".join([
        f"# {args.title} - Shared Copy Contest Brief (Round 1)",
        "",
        "## Rules for every contestant (Fable, Opus, Neon, Astra)",
        "- Work independently. Do NOT read any other contestant's file in `entries/`.",
        "- Do NOT rewrite Dan's verbatim intro below; start seamlessly right where his intro ends.",
        "- Follow `.claude/skills/dan-copywriting/SKILL.md` and `Docs/VSL_SCRIPT_CONTEST_RESULT_20261110.md`.",
        "- Zero em dashes or en dashes anywhere. Zero staccato fragment runs. Zero invented testimonials, sales history, or claims for ingredients not on the actual label.",
        "- Put every study link, quote, dose-vs-label note, and open question in each section's `notes` list, NEVER inside `spoken`.",
        "- Keep pacing tight: translate lab units into plain everyday percentages, use concrete visual details, keep the Product Reveal fast (save future pacing for the First CTA), and keep the Taste Objection short and punchy.",
        "- Write your output ONLY to `entries/<your-contestant-name>.json` matching `entries/_template.json`, then verify zero hard fails with `python3 scripts/voice/voice_check.py --hard`.",
        "",
        f"## Shared research folder / brief",
        args.research_path or "(Attach or link the shared research brief before distributing.)",
        "",
        "## Dan's Locked Verbatim Intro (Do Not Rewrite)",
        "",
        intro,
        "",
        "## Ordered Sections to Write",
        "",
        *sec_lines,
    ])
    (root / "packets" / "CONTESTANT-BRIEF.md").write_text(brief, encoding="utf-8")

    neon_prompt = "\n".join([
        f"# Neon Contestant Starter Prompt ({args.title})",
        "",
        "Paste this into a fresh Antigravity session running Gemini 4 Neon (High):",
        "",
        "```text",
        f"You are the Neon contestant in a blind VSL copy contest for {args.title}.",
        f"Read ONLY `{root / 'packets' / 'CONTESTANT-BRIEF.md'}`, `{root / 'contest.json'}`, and the shared research referenced inside.",
        "Do NOT open or read any other file in `entries/` (fable.json, opus.json, or astra.json).",
        f"Write your complete section-by-section entry to `{root / 'entries' / 'neon.json'}` matching `{root / 'entries' / '_template.json'}`.",
        "Keep study links, dose-vs-label flags, and open questions in each section's `notes` array outside `spoken`.",
        "Check your spoken copy with `python3 scripts/voice/voice_check.py --hard` before finishing.",
        "```",
    ])
    (root / "packets" / "NEON-START-HERE.md").write_text(neon_prompt + "\n", encoding="utf-8")

    print(f"Initialized copy contest in: {root}")
    print(f"  Sections: {len(clean_sections)}")
    print(f"  Brief:    {root / 'packets' / 'CONTESTANT-BRIEF.md'}")
    print(f"  Neon:     {root / 'packets' / 'NEON-START-HERE.md'}")


if __name__ == "__main__":
    main()
