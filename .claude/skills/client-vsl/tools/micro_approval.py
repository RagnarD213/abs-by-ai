"""Build a local, send-free packet of unresolved client clip choices. Never publish or infer consent."""
import argparse
from html import escape
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from delivery_gate import fingerprint, load_json, sha256, write_json

PROBE = Path(__file__).resolve().parents[4] / "Media/video_edit/bin/ffprobe"


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def card(key, item):
    for field in ("timestamp", "request", "question", "version"):
        check(isinstance(item.get(field), str) and item[field].strip(), f"{key}: missing {field}")
    check(re.fullmatch(r"[A-Za-z0-9_-]+", key), "Use a short public clip ID")
    check(isinstance(item["options"], dict) and item["options"], f"{key}: no preview")
    seen = set()
    for label, opt in item["options"].items():
        check(re.fullmatch("[A-Z]", label) and opt["label"].strip(), f"{key}: invalid choice")
        check(opt["sha256"] not in seen, f"{key}: duplicate options")
        seen.add(opt["sha256"])
    header = " · ".join(escape(x) for x in (key, item["timestamp"], item["version"]))
    parts = [f'<section><h2>{header}</h2><blockquote>{escape(item["request"])}</blockquote>',
             f'<p>{escape(item["question"])}</p><div>']
    for label, opt in item["options"].items():
        parts.append(f'<figure><figcaption>{label} · {escape(opt["label"])}</figcaption>'
                     f'<video controls playsinline preload="metadata" src="{key}-{label}.mp4"></video></figure>')
    return "".join(parts) + "</div></section>"


def snapshot(job, key, item):
    """Freeze what each letter meant before a reply can be applied to it."""
    check(re.fullmatch(r"[A-Za-z0-9_-]+", item["version"]), f"{key}: use a short version ID")
    path = job/"micro-history"/key/(item["version"] + ".json")
    data = {k: item[k] for k in ("version", "request", "question", "timestamp")}
    data["options"] = {k: {"label": v["label"], "sha256": v["sha256"]} for k, v in item["options"].items()}
    return path, data


def build(job, dest):
    rows = load_json(job/"micro-approvals.json")
    plan = load_json(job/"revision-plan.json")
    required = {k for k, t in plan["targets"].items() if t["decision"] == "client"}
    check(required == rows.keys(), "Include every difficult decision and only those decisions")
    pending = {k: r for k, r in rows.items() if r["status"] != "approved"}
    check(pending and not dest.exists(), "Use a new folder and at least one pending decision")
    html = ['''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Clip choices</title><style>body{background:#f4f4f0;color:#162930;font:17px/1.5 system-ui;margin:auto;max-width:1100px;padding:3vw}
section{background:white;padding:2vw;margin:2rem 0;border-radius:12px}div{display:grid;gap:1em;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr))}
blockquote{margin:0;border-left:3px solid #198372;padding-left:1em;white-space:pre-wrap}figure{margin:0}video{width:100%;margin-top:.6rem;background:black}
figcaption{font-weight:600}</style><h1>Clip choices</h1><p>Reply with each clip ID and the letter you approve, or say what to revise for that clip.</p>''']
    with tempfile.TemporaryDirectory(dir=dest.parent) as folder:
        out = Path(folder)
        for key, item in pending.items():
            html.append(card(key, item))
            history, presented = snapshot(job, key, item)
            check(not history.exists() or load_json(history) == presented,
                  f"{key}: changed choice, use a new version")
            for label, option in item["options"].items():
                source = Path(option["path"])
                clip = out/f"{key}-{label}.mp4"
                check(source.suffix.lower() == ".mp4" and option["checked"] is True,
                      f"{key} {label}: inspect the finished preview first")
                shutil.copyfile(source, clip)
                check(sha256(clip) == option["sha256"], f"{key} {label}: preview changed")
                kinds = subprocess.check_output([PROBE, "-v", "error", "-show_entries", "stream=codec_type",
                                                 "-of", "csv=p=0", clip], text=True).splitlines()
                check({"audio", "video"} <= set(kinds), f"{key} {label}: missing picture or soundtrack")
        (out/"index.html").write_text("\n".join(html), encoding="utf-8")
        for key, item in pending.items():
            history, presented = snapshot(job, key, item)
            if not history.exists():
                history.parent.mkdir(parents=True, exist_ok=True)
                write_json(history, presented)
        out.rename(dest)


def confirm(job, targets, ledger, inputs):
    required = {k for k, t in targets.items() if t["decision"] == "client"}
    path = job/"micro-approvals.json"
    if not required and not path.exists():
        return {}
    inputs["micro_packet"] = fingerprint(path)
    rows = load_json(path)
    check(required == rows.keys(), "Reconcile packet with all difficult decisions before the full edit")
    notes = {i["id"]: i for i in ledger["items"]}
    sources = {s["id"]: s for s in ledger["sources"]}
    chosen = {}
    for key, item in rows.items():
        check(item["status"] == "approved", f"{key}: awaiting explicit client approval")
        card(key, item)
        history, presented = snapshot(job, key, item)
        check(history.exists() and load_json(history) == presented,
              f"{key}: choice differs from the archived packet")
        inputs["choice_" + key] = fingerprint(history)
        opt = item["options"][item["selected"]]
        proof = fingerprint(opt["path"])
        check(opt["checked"] is True and proof["sha256"] == item["approved_sha256"] == opt["sha256"]
              and item["approved_version"] == item["version"], f"{key}: changed preview or version")
        note = notes[item["approval_id"]]
        source = sources[note["source"]]
        quote = note["quote"].strip()
        check(note["type"] == "approval" and note["status"] not in ("superseded", "waived")
              and source["kind"] in ("message", "picks", "doc") and source["ref"].strip()
              and quote and quote == item["client_words"] and quote in (job/source["copy"]).read_text()
              and key in note["where"].split() and item["unconditional"] is True,
              f"{key}: need an unambiguous client decision tied to this clip")
        inputs["approved_" + key] = proof
        chosen[key] = proof["sha256"]
    return chosen


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("job", type=Path)
    p.add_argument("dest", type=Path)
    a = p.parse_args()
    try:
        build(a.job, a.dest)
        print(f"Private preview only: {a.dest/'index.html'}")
    except (KeyError, OSError, ValueError, AttributeError, TypeError, subprocess.SubprocessError) as exc:
        sys.exit(f"Packet incomplete: {exc}")
