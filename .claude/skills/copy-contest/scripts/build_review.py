#!/usr/bin/env python3
"""Build the blind, dark, side-by-side copy-contest review page (Dan's standard, 2026-12-03).

What it does:
- Loads contest.json (sections with optional `block`, `mode`, `locked_text`, `model_text`) and every
  writer's entry in entries/ (round 1) or entries-rN/ (later rounds).
- Shuffles Entry A / Entry B ONCE PER BLOCK, so one label is one writer through a whole block and Dan can
  pick a block at once. The shuffle is saved in blind-key-rN.json and REUSED on rebuilds (pass
  --reshuffle to draw again), so diff notes written against the labels stay correct.
- Locked sections (mode "locked") are not contested: shown collapsed, with the forced changes from the
  model highlighted when `model_text` is given. Sections where both entries are word for word the same are
  settled automatically ("auto_identical") and collapsed.
- Inline word-difference highlights, similarity badges, the count of differing words, and the coordinator's
  blind "What's Different" notes from diff-notes-rN.json ({section id: [notes]}).
- Writer `notes`, model names and per-writer totals never reach the HTML (checked before writing).

Usage:
  python3 build_review.py --dir Contest/copy-contest-<slug>-YYYYMMDD --round 1 [--reshuffle]
"""
import argparse
import difflib
import html
import json
import random
import re
from pathlib import Path

LABELS = ["Entry A", "Entry B", "Entry C", "Entry D"]
ALL_WRITER_NAMES = ["fable", "opus", "neon", "astra", "sonnet", "gemini", "claude", "codex", "carbon", "sol"]
TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "blind-review-dark.html"


def is_cue(line):
    s = line.strip()
    return s.startswith("[") and s.endswith("]")


def spoken_words(text):
    return [w for ln in (text or "").splitlines() if ln.strip() and not is_cue(ln) for w in ln.split()]


def tokens(text):
    out = []
    for ln in (text or "").splitlines():
        s = ln.strip()
        if not s:
            continue
        if is_cue(s):
            out.append(("cue", s))
        else:
            out.extend(("w", w) for w in s.split())
            out.append(("br", None))
    return out


def render(toks, marks):
    parts, para, inmark = [], [], False

    def flush():
        nonlocal para
        if para:
            parts.append("<p>" + "".join(para).strip() + "</p>")
        para = []

    for i, (k, v) in enumerate(toks):
        if k == "cue":
            flush()
            parts.append('<div class="cue">' + html.escape(v) + "</div>")
        elif k == "br":
            flush()
        else:
            nxt_m = (i + 1) in marks and i + 1 < len(toks) and toks[i + 1][0] == "w"
            w = html.escape(v)
            if i in marks:
                w = ('<mark class="diff-hl">' if not inmark else "") + w
                inmark = True
                if not nxt_m:
                    w += "</mark>"
                    inmark = False
            para.append(w + " ")
    flush()
    return "\n".join(parts)


def norm(w):
    return re.sub(r"[^\w$%']", "", w.lower())


def diff_marks(text_a, text_b):
    """Return (tokens_a, marks_a, tokens_b, marks_b, similarity 0-100, differing word count, exact)."""
    ta, tb = tokens(text_a), tokens(text_b)
    ia = [i for i, t in enumerate(ta) if t[0] == "w"]
    ib = [i for i, t in enumerate(tb) if t[0] == "w"]
    wa = [norm(ta[i][1]) for i in ia]
    wb = [norm(tb[i][1]) for i in ib]
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    ma, mb, ndiff = set(), set(), 0
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op != "equal":
            ma.update(ia[a1:a2])
            mb.update(ib[b1:b2])
            ndiff += max(a2 - a1, b2 - b1)
    exact = [ta[i][1] for i in ia] == [tb[i][1] for i in ib] and [t for t in ta if t[0] == "cue"] == [t for t in tb if t[0] == "cue"]
    sim = 100 if exact else min(99, round(sm.ratio() * 100))
    return ta, ma, tb, mb, sim, ndiff, exact


def entries_dir(root, rnd):
    d = root / ("entries" if rnd == 1 else f"entries-r{rnd}")
    return d if d.exists() else root / "entries"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", required=True)
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--reshuffle", action="store_true", help="Draw a new blind key even if one exists")
    ap.add_argument("--allow-partial", action="store_true", help="Build even if a listed writer has no entry yet")
    ap.add_argument("--seed", type=int, default=None)
    args = ap.parse_args()

    root = Path(args.dir).resolve()
    contest = json.loads((root / "contest.json").read_text(encoding="utf-8"))
    writers = contest.get("contestants") or ["fable", "neon"]
    edir = entries_dir(root, args.round)
    entries = {}
    for w in writers:
        p = edir / f"{w}.json"
        if p.exists():
            entries[w] = json.loads(p.read_text(encoding="utf-8"))
    missing = [w for w in writers if w not in entries]
    if missing and not args.allow_partial:
        raise SystemExit(f"Missing entries: {', '.join(missing)} (pass --allow-partial to build anyway)")
    if len(entries) < 2:
        raise SystemExit("Need at least 2 entries to build a blind review page.")

    key_path = root / f"blind-key-r{args.round}.json"
    old_key = json.loads(key_path.read_text()) if key_path.exists() and not args.reshuffle else None
    rng = random.Random(args.seed if args.seed is not None else random.SystemRandom().randint(1, 10**9))
    block_maps = (old_key or {}).get("blocks", {})
    key = {"title": contest["title"], "round": args.round, "blocks": block_maps, "sections": {}}

    notes_path = root / f"diff-notes-r{args.round}.json"
    diff_notes = json.loads(notes_path.read_text()) if notes_path.exists() else {}
    locked_winners = contest.get("locked_winners", {})

    sections = []
    for sec in contest["sections"]:
        sid = sec["id"]
        block = sec.get("block") or sec["title"]
        base = {"id": sid, "order": sec["order"], "title": sec["title"], "block": sec.get("block", ""),
                "outline": sec.get("outline", ""), "locked": False, "auto_identical": False}
        mode = sec.get("mode", "open")
        if mode == "locked" or sid in locked_winners:
            text = sec.get("locked_text") or locked_winners.get(sid, {}).get("spoken", "")
            item = dict(base, locked=True, locked_text=text, candidates=[])
            if sec.get("model_text"):
                tl, ml, _, _, _, _, _ = diff_marks(text, sec["model_text"])
                item["locked_html"] = render(tl, ml)
            sections.append(item)
            continue
        avail = [w for w in writers if w in entries and sid in entries[w].get("sections", {})]
        if block not in block_maps or set(block_maps[block].values()) != set(avail):
            order = avail[:]
            rng.shuffle(order)
            block_maps[block] = {LABELS[i]: w for i, w in enumerate(order)}
        mapping = block_maps[block]
        key["sections"][sid] = mapping
        texts = {lbl: str(entries[w]["sections"][sid].get("spoken", "")).strip() for lbl, w in mapping.items()}
        labels = sorted(texts)
        cands = []
        if len(labels) == 2:
            ta, ma, tb, mb, sim, ndiff, exact = diff_marks(texts[labels[0]], texts[labels[1]])
            per = {labels[0]: (ta, ma), labels[1]: (tb, mb)}
        else:  # 3+ writers: highlight each against the first
            sim, ndiff, exact, per = 0, 0, False, {}
            for lbl in labels:
                t, m, _, _, s, n, e = diff_marks(texts[lbl], texts[labels[0] if lbl != labels[0] else labels[1]])
                per[lbl] = (t, m)
                sim = max(sim, s)
        for lbl in labels:
            t, m = per[lbl]
            wc = len(spoken_words(texts[lbl]))
            cands.append({"label": lbl, "spoken": texts[lbl], "words": wc, "seconds": round(wc / 2.58),
                          "diff_html": render(t, m), "plain_html": render(t, set())})
        sections.append(dict(base, similarity=sim, differing_words=ndiff, is_exact=exact,
                             auto_identical=exact,
                             is_nearly_identical=(not exact) and (sim >= 85 or ndiff <= 8),
                             diff_notes=diff_notes.get(sid, []), candidates=cands))

    if old_key is None and diff_notes:
        print("WARNING: a new blind key was drawn, so diff-notes labels may now point at the wrong entry. Rewrite them.")
    key["blocks"] = block_maps
    key_path.write_text(json.dumps(key, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    data = {"title": contest["title"], "round": args.round, "intro_verbatim": "", "sections": sections}
    data_js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = TEMPLATE.read_text(encoding="utf-8")
    page = page.replace("__TITLE__", html.escape(contest["title"])).replace("__ROUND__", str(args.round))
    page = page.replace("__DATA__", data_js)
    low = page.lower()
    leaks = [n for n in ALL_WRITER_NAMES if re.search(r"\b" + n + r"\b", low)]
    if leaks:
        raise SystemExit(f"Blindness check failed: writer name(s) {leaks} appear in the page. Fix the text or diff notes.")
    if "—" in page or "–" in page:
        raise SystemExit("Dash check failed: an em or en dash appears in the page.")

    out_dir = root / f"review-r{args.round}"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(page, encoding="utf-8")

    print(f"Built {out_dir / 'index.html'} ({'reused' if old_key else 'new'} blind key)")
    for s in sections:
        if s["locked"]:
            tag = "LOCKED"
        elif s["auto_identical"]:
            tag = "IDENTICAL (auto-settled)"
        else:
            tag = f"{s['similarity']}% alike, {s['differing_words']} differing words" + (" NEAR-IDENTICAL" if s["is_nearly_identical"] else "")
            if not s["diff_notes"]:
                tag += "  [needs diff notes]"
        print(f"  {s['id']} {s['block'] or '-'}: {tag}")
    print(f"Serve: python3 .claude/skills/_shared/review_server.py <PORT> \"{out_dir}\"")


if __name__ == "__main__":
    main()
