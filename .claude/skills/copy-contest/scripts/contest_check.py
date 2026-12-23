#!/usr/bin/env python3
"""Checks for copy-contest entries (run by every writer before finishing, and by the coordinator).

  entry  --dir D --file entries/<writer>.json   Structure, Dan's first spoken lines and quotes verbatim, fixed text inside
                                                "slots" sections verbatim, banned patterns, dashes, word
                                                range, and voice_check --hard. Exit 1 on any failure.
  diffs  --dir D --round N                      After build_review.py: labeled word differences per contested
                                                section, for writing blind diff notes. Flags near-identical
                                                sections (85%+ alike or 8 or fewer differing words).

contest.json fields used: sections[].mode (open | slots | locked), sections[].opening (Dan's first spoken lines),
sections[].quoted (other exact lines), sections[].locked_text (for slots: fixed text with [[OPEN: slot-id | job]] markers),
word_range [min, max] for the whole entry, banned_patterns (list of regexes, case-insensitive).
"""
import argparse
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

SLOT_RE = re.compile(r"\[\[OPEN:[^\]]*\]\]")


def is_cue(line):
    s = line.strip()
    return s.startswith("[") and s.endswith("]")


def spoken_only(text):
    return "\n".join(ln for ln in text.splitlines() if ln.strip() and not is_cue(ln))


def squash(s):
    return re.sub(r"\s+", " ", s).strip()


def check_entry(root, path):
    contest = json.loads((root / "contest.json").read_text(encoding="utf-8"))
    fails = []
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print(f"FAIL: entry does not parse as UTF-8 JSON: {e}")
        return 1
    secs = data.get("sections", {})
    contested = [s for s in contest["sections"] if s.get("mode", "open") != "locked" and s["id"] not in contest.get("locked_winners", {})]
    total = 0
    all_spoken = []
    for s in contested:
        sid = s["id"]
        if sid not in secs or not str(secs[sid].get("spoken", "")).strip():
            fails.append(f"{sid}: missing or empty")
            continue
        sp = str(secs[sid]["spoken"])
        all_spoken.append(sp)
        spoken = spoken_only(sp)
        n = len(spoken.split())
        total += n
        flat = squash(sp)
        opening = squash(s.get("opening") or "")
        if opening and not (squash(spoken) + " ").startswith(opening + " "):
            fails.append(f"{sid}: Dan's exact opening must be the first spoken lines: \"{opening[:80]}\"")
        for q in s.get("quoted", []):
            if squash(q) not in flat:
                fails.append(f"{sid}: Dan's quoted line is not word for word: \"{q[:80]}\"")
        if s.get("mode") == "slots":
            for chunk in SLOT_RE.split(s.get("locked_text", "")):
                for para in [p for p in chunk.split("\n") if p.strip()]:
                    if squash(para) not in flat:
                        fails.append(f"{sid}: fixed text changed or missing: \"{para.strip()[:80]}\"")
        lo_hi = s.get("length")
        if lo_hi and not (lo_hi[0] <= n <= lo_hi[1]):
            fails.append(f"{sid}: {n} spoken words, outside its range {lo_hi[0]} to {lo_hi[1]}")
        print(f"  {sid}: {n} words")
    joined = "\n".join(all_spoken)
    for pat in contest.get("banned_patterns", []):
        hits = re.findall(pat, joined, re.I)
        if hits:
            fails.append(f"banned pattern {pat!r} found: {sorted(set(hits))[:5]}")
    if "—" in joined or "–" in joined:
        fails.append("em or en dash found")
    wr = contest.get("word_range")
    if wr and not (wr[0] <= total <= wr[1]):
        fails.append(f"total {total} spoken words, outside {wr[0]} to {wr[1]}")
    print(f"  total: {total} spoken words")
    tmp = root / "checks"
    tmp.mkdir(exist_ok=True)
    sp_file = tmp / (Path(path).stem + "-spoken.txt")
    sp_file.write_text(spoken_only(joined) + "\n", encoding="utf-8")
    vc = Path("scripts/voice/voice_check.py")
    if vc.exists():
        r = subprocess.run([sys.executable, str(vc), "--hard", str(sp_file)], capture_output=True, text=True)
        if r.returncode != 0:
            fails.append("voice_check --hard failed:\n" + (r.stdout + r.stderr)[-1500:])
    else:
        print("  (voice_check.py not found: run from the project root)")
    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        return 1
    print("PASS")
    return 0


def show_diffs(root, rnd):
    contest = json.loads((root / "contest.json").read_text(encoding="utf-8"))
    key = json.loads((root / f"blind-key-r{rnd}.json").read_text(encoding="utf-8"))
    edir = root / ("entries" if rnd == 1 else f"entries-r{rnd}")
    if not edir.exists():
        edir = root / "entries"
    near = 0
    for s in contest["sections"]:
        sid = s["id"]
        if sid not in key["sections"]:
            continue
        m = key["sections"][sid]
        labels = sorted(m)
        if len(labels) < 2:
            continue
        txt = {l: json.loads((edir / f"{m[l]}.json").read_text())["sections"][sid]["spoken"].split() for l in labels[:2]}
        a, b = txt[labels[0]], txt[labels[1]]
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        ops = [o for o in sm.get_opcodes() if o[0] != "equal"]
        ndiff = sum(max(a2 - a1, b2 - b1) for _, a1, a2, b1, b2 in ops)
        sim = round(sm.ratio() * 100)
        flag = " NEAR-IDENTICAL" if ops and (sim >= 85 or ndiff <= 8) else (" IDENTICAL" if not ops else "")
        near += bool(flag)
        print(f"===== {sid} ({s['title']}): {sim}% alike, {ndiff} differing words{flag}")
        for _, a1, a2, b1, b2 in ops:
            ctx = " ".join(a[max(0, a1 - 5):a1])
            print(f"  ...{ctx} | {labels[0]}: {' '.join(a[a1:a2])!r}  {labels[1]}: {' '.join(b[b1:b2])!r}")
    print(f"\n{near} contested section(s) identical or near-identical.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("entry")
    e.add_argument("--dir", required=True)
    e.add_argument("--file", required=True)
    d = sub.add_parser("diffs")
    d.add_argument("--dir", required=True)
    d.add_argument("--round", type=int, default=1)
    args = ap.parse_args()
    root = Path(args.dir).resolve()
    if args.cmd == "entry":
        sys.exit(check_entry(root, args.file))
    show_diffs(root, args.round)


if __name__ == "__main__":
    main()
