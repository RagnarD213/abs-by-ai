#!/usr/bin/env python3
"""Set up a blind copy contest folder (process of 2026-12-03: two writers, two styles, locked text, blocks).

  python3 .claude/skills/copy-contest/scripts/init_contest.py \
    --dir Contest/copy-contest-<slug>-YYYYMMDD --title "<Product> VSL" \
    --kind new|port --sections-file path/sections.json \
    [--intro-file dan-intro.txt] [--writers fable,neon] [--styles fable=vshred,neon=testogreens] \
    [--word-range 1850,2150] [--banned-file banned.json] [--reading path ...]

sections.json: an ordered list. Each section:
  {"id": "sec-01", "title": "...", "block": "Story and problem",
   "mode": "open" | "slots" | "locked",
   "job": "what the viewer must feel or believe by the end",          (open / slots)
   "facts": ["allowed fact or study", ...],
   "opening": "Dan's exact first spoken lines",                     (optional for a full ad or authored opening)
   "quoted": ["Dan's exact line, kept word for word", ...],
   "promises": ["the exact deliverable Dan wants promised", ...],
   "handoff_in": "line or idea it picks up from", "handoff_out": "what it sets up",
   "length": [min, max],  "model_ref": "TestoGreens Upsell 2, 3:10 to 4:05",
   "locked_text": "...",   (locked: the final text; slots: fixed text with [[OPEN: slot-id | job]] markers)
   "model_text": "...",    (optional, locked: the model passage, so the page highlights the forced changes)
   "notes": "anything else for the writers"}
Legacy sections with only "outline" still work (treated as open).

Styles: unless --styles is given, the pairing is the opposite of the last contest in
references/style-rotation.json (or random the first time), so every writer alternates styles.
"""
import argparse
import datetime
import json
import random
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
ROTATION = SKILL / "references" / "style-rotation.json"
STYLE_DIR = SKILL / "references" / "styles"
DEFAULT_BANNED = [r"—", r"–"]
WRITER_APP = {"neon": "Antigravity (Gemini 4 Neon, High)", "astra": "Codex (newest Astra, High)",
              "fable": "a Claude Fable 5.2 subagent (High)", "opus": "a Claude Opus 5.5 subagent (High)"}


def pick_styles(writers, given, pool):
    if given:
        out = dict(kv.split("=", 1) for kv in given.split(","))
        missing = [w for w in writers if w not in out]
        if missing:
            raise SystemExit(f"--styles is missing a style for: {missing}")
        return out
    hist = json.loads(ROTATION.read_text())["history"] if ROTATION.exists() else []
    for h in reversed(hist):
        a = h.get("assignments", {})
        if set(writers) <= set(a) and all(a[w] in pool for w in writers):
            prev = [a[w] for w in writers]
            return dict(zip(writers, prev[1:] + prev[:1]))  # rotate by one: two writers swap
    styles = pool[:]
    random.SystemRandom().shuffle(styles)
    return {w: styles[i % len(styles)] for i, w in enumerate(writers)}


def section_md(s):
    mode = s.get("mode", "open")
    out = [f"### {s['order']}. {s['title']} (`{s['id']}`){' : ' + s['block'] if s.get('block') else ''}"]
    if s.get("promises"):
        out.append("- **Dan's required promises in the spoken offer**")
        out.extend(f"  - {promise}" for promise in s["promises"])
    if mode == "locked":
        out += ["**LOCKED. Do not write this section.** It is shown so your neighbouring sections join it cleanly:", "",
                "> " + s.get("locked_text", "").replace("\n", "\n> "), ""]
        return "\n".join(out)
    if mode == "slots":
        out += ["**Fixed text with open slots.** Return the WHOLE section: every fixed line word for word, with each",
                "`[[OPEN: ... ]]` marker replaced by your own copy for that job.", "",
                "> " + s.get("locked_text", "").replace("\n", "\n> "), ""]
    if s.get("job"):
        out.append(f"- **Job:** {s['job']}")
    if s.get("facts"):
        out.append("- **Facts you may use:** " + "; ".join(s["facts"]))
    if s.get("opening"):
        out += ["- **Dan's opening. These must be the first spoken lines, verbatim.**", "",
                "> " + s["opening"].replace("\n", "\n> "), ""]
    if s.get("quoted"):
        out.append("- **Dan's lines, word for word (checked by machine):**")
        out += [f"  - \"{q}\"" for q in s["quoted"]]
    if s.get("handoff_in"):
        out.append(f"- **Picks up from:** {s['handoff_in']}")
    if s.get("handoff_out"):
        out.append(f"- **Hands off to:** {s['handoff_out']}")
    if s.get("length"):
        out.append(f"- **Length:** {s['length'][0]} to {s['length'][1]} spoken words")
    if s.get("model_ref"):
        out.append(f"- **Model passage for pacing:** {s['model_ref']}")
    if s.get("outline"):
        out.append(f"- **Outline notes:**\n{s['outline']}")
    if s.get("notes"):
        out.append(f"- **Notes:** {s['notes']}")
    out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--sections-file", required=True)
    ap.add_argument("--kind", choices=["new", "port"], default="new",
                    help="port = an existing winning script moved to a new product (most text locked)")
    ap.add_argument("--intro-file", default="", help="Dan's verbatim opening, if he wrote one")
    ap.add_argument("--writers", default="fable,neon")
    ap.add_argument("--styles", default="", help="e.g. fable=vshred,neon=testogreens (default: swap from last contest)")
    ap.add_argument("--style-pool", default="testogreens,vshred")
    ap.add_argument("--word-range", default="", help="min,max spoken words for the whole contested entry")
    ap.add_argument("--banned-file", default="", help="JSON list of extra case-insensitive regexes")
    ap.add_argument("--reading", action="append", default=[], help="Required reading path (repeatable)")
    ap.add_argument("--no-record", action="store_true", help="Do not add this contest to style-rotation.json")
    args = ap.parse_args()

    root = Path(args.dir).resolve()
    (root / "entries").mkdir(parents=True, exist_ok=True)
    (root / "packets").mkdir(parents=True, exist_ok=True)
    writers = [w.strip() for w in args.writers.split(",") if w.strip()]
    pool = [p.strip() for p in args.style_pool.split(",") if p.strip()]
    for p in pool:
        if not (STYLE_DIR / f"{p}.md").exists():
            raise SystemExit(f"No style guide at {STYLE_DIR / (p + '.md')}")
    styles = pick_styles(writers, args.styles, pool)

    raw = json.loads(Path(args.sections_file).read_text(encoding="utf-8"))
    sections, seen = [], set()
    for i, s in enumerate(raw, 1):
        sid = str(s.get("id") or f"sec-{i:02d}")
        if sid in seen:
            raise SystemExit(f"Duplicate section id {sid}")
        seen.add(sid)
        s = dict(s, id=sid, order=i, mode=s.get("mode", "open"))
        if s["mode"] in ("locked", "slots") and not s.get("locked_text"):
            raise SystemExit(f"{sid}: mode {s['mode']} needs locked_text")
        sections.append(s)
    contested = [s for s in sections if s["mode"] != "locked"]

    banned = DEFAULT_BANNED + (json.loads(Path(args.banned_file).read_text()) if args.banned_file else [])
    intro = Path(args.intro_file).read_text(encoding="utf-8").strip() if args.intro_file else ""
    contest = {
        "title": args.title.strip(), "created": datetime.date.today().isoformat(), "kind": args.kind,
        "contestants": writers, "styles": styles, "reading": args.reading,
        "word_range": [int(x) for x in args.word_range.split(",")] if args.word_range else None,
        "banned_patterns": banned, "intro_verbatim": intro, "sections": sections, "locked_winners": {},
    }
    (root / "contest.json").write_text(json.dumps(contest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    tpl = {"contestant": "<your writer name>", "round": 1, "sections": {
        s["id"]: {"spoken": "Spoken copy. [CUES IN CAPS] on their own lines. No em or en dashes.",
                  "notes": ["Study links, fact flags and questions for Dan go here, never in spoken."]}
        for s in contested}}
    (root / "entries" / "_template.json").write_text(json.dumps(tpl, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    rel = lambda p: str(Path(p))  # noqa: E731
    d = rel(Path(args.dir))
    reading = ["`.claude/skills/dan-copywriting/SKILL.md` (Dan's voice rules)",
               "`.claude/skills/copy-contest/references/contestant-learning.md` (what won and lost before)",
               "Your style guide, named in your own STYLE file in `packets/`"] + [f"`{r}`" for r in args.reading]
    brief = [
        f"# {args.title}: shared copy contest brief (round 1)", "",
        "Every writer gets this same brief plus one STYLE file of their own. Nothing else differs.", "",
        "## Rules (non-negotiable)",
        "- Work alone. Never open another writer's file in `entries/`. The only file there you may open is `_template.json`.",
        "- Write your style's selling moves (your STYLE file) in Dan's voice. The style changes HOW you sell; Dan's voice rules still apply.",
        "- Keep Dan's exact opening in its original place and preserve all his quoted lines and fixed text word for word. Write only the open beats.",
        "- Carry every promise in Dan's prompt or outline into the spoken offer, including the exact wording where he gave it. His direction controls the offer.",
        "- If the destination lacks a promised deliverable, keep it in the script and flag the missing work separately as a Build task in `notes`.",
        "- Use the Job, Facts and hand-offs to write the open sentences in your own words.",
        "- Do not write LOCKED sections. Make your neighbouring sections join them cleanly.",
        "- No em or en dashes, no staccato fragment runs, no hedging, no invented testimonials, sales numbers or offer terms.",
        "- Study links, fact flags and questions go in `notes`, never in `spoken`.",
        f"- Write only `entries/<your writer name>.json`, shaped like `entries/_template.json`, with `round: 1`.", "",
        "## Required reading", *[f"{i}. {r}" for i, r in enumerate(reading, 1)], "",
    ]
    if intro:
        brief += ["## Dan's opening (locked, do not rewrite; start right where it ends)", "", intro, ""]
    if contest["word_range"]:
        brief += [f"## Length\nTotal contested spoken words: {contest['word_range'][0]} to {contest['word_range'][1]}.", ""]
    brief += ["## Before you finish", "Run, from the project root, and fix every failure:", "```bash",
              f"python3 .claude/skills/copy-contest/scripts/contest_check.py entry --dir \"{d}\" --file \"{d}/entries/<your writer name>.json\"",
              "```", "", "## Sections, in order", ""]
    brief += [section_md(s) for s in sections]
    (root / "packets" / "CONTESTANT-BRIEF.md").write_text("\n".join(brief), encoding="utf-8")

    slug_title = args.title.upper()
    for w in writers:
        st = styles[w]
        (root / "packets" / f"STYLE-{w}.md").write_text(
            f"# Your assigned style: {st}\n\nRead `.claude/skills/copy-contest/references/styles/{st}.md` and the transcripts it "
            f"lists before writing. Use this style's selling moves in every contested section. Do not tell anyone your style.\n",
            encoding="utf-8")
        (root / "packets" / f"START-{w}.md").write_text("\n".join([
            f"# Starter prompt: {w} ({WRITER_APP.get(w, w)})", "",
            "Coordinator: assemble and check the actual outbound packet before dispatch. Use the skill's writer handoff check.",
            "", "```text",
            f"Name this chat \"<SHORT CONTEST NAME> - {w.upper()}\".",
            f"This is a copy contest. You are the {w} writer in a blind contest for {args.title}.",
            f"Read {d}/packets/CONTESTANT-BRIEF.md, your style file {d}/packets/STYLE-{w}.md, and everything they list.",
            "Keep Dan's exact opening and promised offer. Flag anything the destination still needs as a Build task in your notes.",
            f"Never open any file in {d}/entries/ except _template.json. Never open another writer's STYLE file.",
            f"Write your complete entry to {d}/entries/{w}.json with \"contestant\": \"{w}\" and \"round\": 1.",
            "Run the contest_check.py command in the brief and fix every failure. Then report only: done, total spoken words, check result.",
            "Do not build a review page, do not stitch.", "```", ""]), encoding="utf-8")

    if not args.no_record:
        hist = json.loads(ROTATION.read_text()) if ROTATION.exists() else {"history": []}
        hist["history"].append({"contest": root.name, "date": contest["created"], "assignments": styles})
        ROTATION.write_text(json.dumps(hist, indent=2) + "\n", encoding="utf-8")

    print(f"Contest files prepared: {root}")
    print(f"  kind: {args.kind}; {len(contested)} contested, {len(sections) - len(contested)} locked sections")
    print("  styles (keep private until the reveal): " + ", ".join(f"{w}={s}" for w, s in styles.items()))
    print(f"  starter prompts: {root / 'packets'}/START-<writer>.md")
    print("  Before dispatch: check the exact outbound writer packets against Dan's approved source.")


if __name__ == "__main__":
    main()
