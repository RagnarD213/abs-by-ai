#!/usr/bin/env python3
"""Stitch Dan's winning copy-contest sections into one unified VSL, or emit a Round N+1 revision brief."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

EXPECTED_CONTESTANTS = ["fable", "opus", "neon", "astra"]


def load_entries(root, round_num, writers=None):
    entries_dir = root / ("entries" if round_num == 1 else f"entries-r{round_num}")
    if not entries_dir.exists() and round_num > 1:
        entries_dir = root / "entries"
    loaded = {}
    for name in (writers or EXPECTED_CONTESTANTS):
        p = entries_dir / f"{name}.json"
        if p.exists():
            loaded[name] = json.loads(p.read_text(encoding="utf-8"))
    return loaded


def strip_cues(text):
    out = []
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith("[") and s.endswith("]"):
            continue
        out.append(ln)
    return "\n".join(out).strip()


def build_gdocs_batch(title, intro, stitched_sections, appendix_notes):
    """Build clean styled Google Docs batch JSON (no inherited bullets, clickable URLs)."""
    url_re = re.compile(r'(https?://[^\s\)]+)')

    def runs_for(text, size=11, color="#1A1A1A", italic=False):
        runs = []
        pos = 0
        for m in url_re.finditer(text):
            if m.start() > pos:
                runs.append({
                    "text": text[pos:m.start()],
                    "bold": False,
                    "italic": italic,
                    "font_family": "Arial",
                    "font_size": size,
                    "text_color": color,
                })
            runs.append({
                "text": m.group(1),
                "bold": False,
                "italic": False,
                "underline": True,
                "font_family": "Arial",
                "font_size": size,
                "text_color": "#1155CC",
                "url": m.group(1),
            })
            pos = m.end()
        if pos < len(text):
            runs.append({
                "text": text[pos:],
                "bold": False,
                "italic": italic,
                "font_family": "Arial",
                "font_size": size,
                "text_color": color,
            })
        return runs or [{"text": text, "bold": False, "italic": italic, "font_family": "Arial", "font_size": size, "text_color": color}]

    ops = [
        {
            "op": "set-default-style",
            "font_family": "Arial",
            "font_size": 11,
            "text_color": "#1A1A1A",
            "line_spacing": 115,
            "space_below": 6,
        },
        {
            "op": "heading",
            "level": "TITLE",
            "text": f"{title} - Unified Stitched Draft",
            "bold": True,
            "font_family": "Arial",
            "font_size": 20,
            "text_color": "#1B452F",
            "space_above": 0,
            "space_below": 10,
        },
    ]

    def add_spoken_block(text):
        for para in re.split(r'\n\s*\n', text.strip()):
            p = para.strip()
            if not p:
                continue
            if p.startswith("[") and p.endswith("]"):
                is_dan = any(k in p.upper() for k in ("DAN", "CONFIRM", "PENDING", "TESTIMONIAL"))
                ops.append({
                    "op": "append",
                    "text": p,
                    "bold": True,
                    "italic": False,
                    "font_family": "Arial",
                    "font_size": 10,
                    "text_color": "#7C2D12" if is_dan else "#4B5563",
                    "paragraph_bg_color": "#FEF3C7" if is_dan else "#F3F4F6",
                    "indent_start": 12,
                    "space_above": 4,
                    "space_below": 6,
                })
            else:
                ops.append({
                    "op": "rich-text",
                    "runs": runs_for(p, size=11, color="#1A1A1A"),
                    "space_above": 2,
                    "space_below": 6,
                })

    add_spoken_block(intro)
    for sec in stitched_sections:
        add_spoken_block(sec["spoken"])
        if sec.get("dan_note"):
            ops.append({
                "op": "append",
                "text": f"[DAN EDIT NOTE ({sec['title']}): {sec['dan_note']}]",
                "bold": True,
                "font_family": "Arial",
                "font_size": 10,
                "text_color": "#7C2D12",
                "paragraph_bg_color": "#FEF3C7",
                "indent_start": 12,
                "space_above": 4,
                "space_below": 6,
            })

    if appendix_notes:
        ops.append({
            "op": "heading",
            "level": "2",
            "text": "Notes, Study Links & Confirmations (Outside Spoken Copy)",
            "bold": True,
            "font_family": "Arial",
            "font_size": 14,
            "text_color": "#1B452F",
            "space_above": 16,
            "space_below": 6,
        })
        for sec_title, notes in appendix_notes:
            ops.append({
                "op": "heading",
                "level": "3",
                "text": sec_title,
                "bold": True,
                "font_family": "Arial",
                "font_size": 11,
                "text_color": "#2C5E44",
                "space_above": 8,
                "space_below": 4,
            })
            for n in notes:
                ops.append({
                    "op": "rich-text",
                    "runs": runs_for("• " + n, size=10, color="#374151"),
                    "paragraph_bg_color": "#F3F6F4",
                    "indent_start": 14,
                    "space_above": 2,
                    "space_below": 4,
                })
    return ops


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", required=True, help="Contest directory")
    ap.add_argument("--round", type=int, default=1, help="Round number")
    ap.add_argument("--decisions", required=True, help="Path to decisions-rN.json")
    ap.add_argument("--partial", action="store_true", help="Allow stitching even if some sections are open/revise_all")
    args = ap.parse_args()

    root = Path(args.dir).resolve()
    contest_path = root / "contest.json"
    contest = json.loads(contest_path.read_text(encoding="utf-8"))
    key = json.loads((root / f"blind-key-r{args.round}.json").read_text(encoding="utf-8"))
    decisions = json.loads(Path(args.decisions).read_text(encoding="utf-8"))
    writers = contest.get("contestants") or EXPECTED_CONTESTANTS
    styles = contest.get("styles", {})
    entries = load_entries(root, args.round, writers)
    edits = {}
    for e in decisions.get("coordinator_edits", []):
        edits.setdefault(e["section"], []).append(e)
    tie_turn = [0]

    locked = contest.setdefault("locked_winners", {})
    revisions_needed = []
    open_sections = []
    stitched_sections = []
    appendix_notes = []
    score_rows = []
    win_counts = {c: 0 for c in list(writers) + ["locked", "identical", "tie"]}
    word_counts = {c: 0 for c in list(writers) + ["locked", "identical", "tie"]}
    sources = []  # (section id, source writer or "locked") for the join report

    for sec in contest["sections"]:
        sid = sec["id"]
        d = decisions.get("sections", {}).get(sid, {"status": "open"})

        if sec.get("mode") == "locked":
            spoken = sec["locked_text"]
            stitched_sections.append({"id": sid, "title": sec["title"], "spoken": spoken, "dan_note": ""})
            wc = len(strip_cues(spoken).split())
            win_counts["locked"] += 1
            word_counts["locked"] += wc
            score_rows.append((sec["order"], sec["title"], "Locked text", "locked", wc))
            sources.append((sid, "locked"))
            continue

        st0 = d.get("status", "open")
        if st0 in ("auto_identical", "no_preference") and sid not in locked:
            mapping = key["sections"][sid]
            labels = sorted(mapping)
            if st0 == "no_preference":
                label = labels[tie_turn[0] % len(labels)]
                tie_turn[0] += 1
            else:
                label = labels[0]
            d = {"status": "picked", "picked_label": label, "notes": d.get("notes", ""), "_tie": st0}

        if sid in locked:
            lw = locked[sid]
            winner = lw["contestant"]
            spoken = lw["spoken"]
            notes = lw.get("notes", [])
            stitched_sections.append({"id": sid, "title": sec["title"], "spoken": spoken, "dan_note": lw.get("dan_note", "")})
            if notes:
                appendix_notes.append((f"{sec['order']}. {sec['title']}", notes))
            wc = len(strip_cues(spoken).split())
            win_counts[winner] = win_counts.get(winner, 0) + 1
            word_counts[winner] = word_counts.get(winner, 0) + wc
            score_rows.append((sec["order"], sec["title"], f"Locked (R{lw.get('round', 1)})", winner, wc))
            sources.append((sid, winner))
            continue

        st = d.get("status", "open")
        if st == "picked":
            label = d.get("picked_label")
            winner = key["sections"][sid].get(label)
            if not winner or winner not in entries:
                raise SystemExit(f"Invalid picked label '{label}' for section '{sid}'.")
            sec_obj = entries[winner]["sections"][sid]
            spoken = str(sec_obj.get("spoken", "")).strip()
            for e in edits.get(sid, []):
                # {"after": anchor, "insert": text} adds a line; {"replace": old, "with": new} swaps exact text.
                anchor = e["replace"] if "replace" in e else e["after"]
                if spoken.count(anchor) != 1:
                    raise SystemExit(f"{sid}: coordinator edit anchor not found exactly once: {anchor[:60]}")
                if "replace" in e:
                    spoken = spoken.replace(anchor, e["with"])
                else:
                    spoken = spoken.replace(anchor, anchor + "\n\n" + e["insert"])
            notes = sec_obj.get("notes", [])
            if isinstance(notes, str):
                notes = [notes] if notes.strip() else []
            dan_note = str(d.get("notes", "")).strip()
            locked[sid] = {
                "contestant": winner,
                "round": args.round,
                "picked_label": label,
                "spoken": spoken,
                "notes": notes,
                "dan_note": dan_note,
            }
            stitched_sections.append({"id": sid, "title": sec["title"], "spoken": spoken, "dan_note": dan_note})
            if notes:
                appendix_notes.append((f"{sec['order']}. {sec['title']}", notes))
            wc = len(strip_cues(spoken).split())
            same_text = len({str(entries[w]["sections"].get(sid, {}).get("spoken", "")).strip() for w in entries}) == 1
            credit = "identical" if same_text else {"auto_identical": "identical", "no_preference": "tie"}.get(d.get("_tie"), winner)
            win_counts[credit] = win_counts.get(credit, 0) + 1
            word_counts[credit] = word_counts.get(credit, 0) + wc
            score_rows.append((sec["order"], sec["title"], label + (f" ({credit})" if credit != winner else ""), winner, wc))
            sources.append((sid, "identical" if credit == "identical" else winner))
        elif st == "revise_all":
            revisions_needed.append((sec, str(d.get("notes", "")).strip()))
            stitched_sections.append({
                "id": sid,
                "title": sec["title"],
                "spoken": f"[PENDING ROUND {args.round + 1} REVISION ({sec['title']}): {d.get('notes', '')}]",
                "dan_note": "",
            })
            score_rows.append((sec["order"], sec["title"], "Revise all", "none", 0))
        else:
            open_sections.append(sec)
            stitched_sections.append({
                "id": sid,
                "title": sec["title"],
                "spoken": f"[UNPICKED SECTION: {sec['title']}]",
                "dan_note": "",
            })
            score_rows.append((sec["order"], sec["title"], "Open", "none", 0))

    # Persist newly locked winners so Round N+1 preserves them automatically
    contest_path.write_text(json.dumps(contest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Emit Round N+1 revision brief if any sections were rejected
    if revisions_needed:
        nxt = args.round + 1
        (root / f"entries-r{nxt}").mkdir(exist_ok=True)
        rev_lines = [
            f"# {contest['title']} - Round {nxt} Revision Brief (Unpicked Sections Only)",
            "",
            "Winning sections from prior rounds are LOCKED. Revise ONLY the sections below following Dan's exact instructions.",
            f"Write your revised JSON to `entries-r{nxt}/<contestant>.json` (same schema, containing only these section IDs).",
            "",
        ]
        all_secs = contest["sections"]
        id_to_idx = {s["id"]: i for i, s in enumerate(all_secs)}
        for sec, mod in revisions_needed:
            idx = id_to_idx[sec["id"]]
            prev_line = ""
            if idx == 0:
                prev_line = contest["intro_verbatim"].strip().splitlines()[-1]
            elif all_secs[idx - 1]["id"] in locked:
                prev_line = locked[all_secs[idx - 1]["id"]]["spoken"].strip().splitlines()[-1]
            next_line = ""
            if idx + 1 < len(all_secs) and all_secs[idx + 1]["id"] in locked:
                next_line = locked[all_secs[idx + 1]["id"]]["spoken"].strip().splitlines()[0]

            rev_lines.append(f"## {sec['order']}. {sec['title']} (id: `{sec['id']}`)")
            rev_lines.append(f"- **Dan's required changes:** {mod or '(None written - ask Dan)'}")
            if prev_line:
                rev_lines.append(f"- **Locked line immediately BEFORE this section:** {prev_line}")
            if next_line:
                rev_lines.append(f"- **Locked line immediately AFTER this section:** {next_line}")
            rev_lines.append("")
        rev_path = root / f"round-{nxt}-revision-brief.md"
        rev_path.write_text("\n".join(rev_lines), encoding="utf-8")
        print(f"Wrote Round {nxt} revision brief ({len(revisions_needed)} section(s)): {rev_path}")

    if (revisions_needed or open_sections) and not args.partial:
        print(f"Locked {len(locked)} / {len(contest['sections'])} sections. Run Round {args.round + 1} for remaining sections or pass --partial to export partial draft.")
        return

    stitched_dir = root / "stitched"
    stitched_dir.mkdir(exist_ok=True)

    # 1. Unified markdown draft
    md_parts = [f"# {contest['title']} - Unified Stitched Draft", "", contest["intro_verbatim"].strip(), ""]
    for sec in stitched_sections:
        md_parts.append(sec["spoken"].strip())
        if sec.get("dan_note"):
            md_parts.append(f"\n[DAN EDIT NOTE ({sec['title']}): {sec['dan_note']}]")
        md_parts.append("")
    if appendix_notes:
        md_parts.append("---\n\n## Notes, Study Links & Confirmations (Outside Spoken Copy)\n")
        for sec_title, notes in appendix_notes:
            md_parts.append(f"### {sec_title}")
            for n in notes:
                md_parts.append(f"- {n}")
            md_parts.append("")

    md_path = stitched_dir / "vsl-unified-draft.md"
    md_path.write_text("\n".join(md_parts).strip() + "\n", encoding="utf-8")

    # 2. Spoken-only text + voice_check
    spoken_all = "\n\n".join(
        [strip_cues(contest["intro_verbatim"])] + [strip_cues(s["spoken"]) for s in stitched_sections]
    ).strip()
    spoken_path = stitched_dir / "vsl-spoken-only.txt"
    spoken_path.write_text(spoken_all + "\n", encoding="utf-8")

    # 3. Google Docs batch JSON
    batch_ops = build_gdocs_batch(contest["title"], contest["intro_verbatim"], stitched_sections, appendix_notes)
    batch_path = stitched_dir / "batch.json"
    batch_path.write_text(json.dumps(batch_ops, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # 4. Hidden scorecard (reveal only when Dan asks)
    sc_lines = [
        f"# Hidden Blind Scorecard - {contest['title']} (Through Round {args.round})",
        "",
        "Do NOT share this scorecard with Dan unless he asks to reveal which contestant won.",
        "",
        "| # | Section | Picked Label | Contestant | Spoken Words |",
        "|---|---|---|---|---:|",
    ]
    for order, title, lbl, winner, wc in score_rows:
        sc_lines.append(f"| {order} | {title} | {lbl} | {winner} | {wc} |")
    sc_lines += ["", "## Totals", ""]
    total_words = sum(word_counts.values()) or 1
    for c in win_counts:
        if not win_counts[c]:
            continue
        style = f" (style: {styles[c]})" if c in styles else ""
        sc_lines.append(f"- **{c}**{style}: {win_counts[c]} section(s), {word_counts[c]} spoken words, "
                        f"{round(100 * word_counts[c] / total_words)}% of the final script")
    sc_lines += ["", "Ties and identical sections are not wins. Win share = wins / (sections Dan actually decided)."]
    # 5. Join report: every place the source writer changes (read these joins; propose fixes to Dan, never silently)
    by_id = {s["id"]: s for s in stitched_sections}
    jl = [f"# Joins to read - {contest['title']}", "",
          "Each join below sits between text from different sources. Read it aloud. If it needs a word changed,",
          "show Dan the change as a suggestion; never change it silently.", ""]
    for (a, wa), (b, wb) in zip(sources, sources[1:]):
        if wa == wb or "identical" in (wa, wb):  # identical text belongs to every writer: no real seam
            continue
        end = [l for l in by_id[a]["spoken"].splitlines() if l.strip()][-2:]
        start = [l for l in by_id[b]["spoken"].splitlines() if l.strip()][:2]
        jl += [f"## {a} ({styles.get(wa, wa)}) -> {b} ({styles.get(wb, wb)})", "", *[f"> {l}" for l in end], ">",
               "> ---", ">", *[f"> {l}" for l in start], ""]
    (stitched_dir / "joins.md").write_text("\n".join(jl) + "\n", encoding="utf-8")

    sc_path = stitched_dir / "scorecard-hidden.md"
    sc_path.write_text("\n".join(sc_lines) + "\n", encoding="utf-8")

    print(f"Stitched unified VSL: {md_path}")
    print(f"Spoken-only text:     {spoken_path} ({len(spoken_all.split())} words)")
    print(f"Google Docs batch:    {batch_path}")
    print(f"Hidden scorecard:     {sc_path} (keep hidden unless Dan asks)")

    # Run voice_check.py if present in repo
    vc = Path("scripts/voice/voice_check.py")
    if vc.exists():
        print("\n--- voice_check.py ---")
        subprocess.run([sys.executable, str(vc), "--hard", str(spoken_path)], check=False)
        subprocess.run([sys.executable, str(vc), str(spoken_path), "--type", "conversion", "--format", "sales-script"], check=False)


if __name__ == "__main__":
    main()
