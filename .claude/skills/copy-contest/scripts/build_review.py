#!/usr/bin/env python3
"""Build a standalone blind section-by-section VSL copy-contest review page (HTML)."""
import argparse
import html
import json
import random
import re
from pathlib import Path

LABELS = ["Entry A", "Entry B", "Entry C", "Entry D", "Entry E", "Entry F"]
EXPECTED_CONTESTANTS = ["fable", "opus", "neon", "astra"]


def word_count(text):
    lines = []
    for ln in (text or "").splitlines():
        s = ln.strip()
        if s.startswith("[") and s.endswith("]"):
            continue
        lines.append(s)
    return len(" ".join(lines).split())


def load_entries(root, round_num):
    entries_dir = root / ("entries" if round_num == 1 else f"entries-r{round_num}")
    if not entries_dir.exists() and round_num > 1:
        entries_dir = root / "entries"
    loaded = {}
    for name in EXPECTED_CONTESTANTS:
        p = entries_dir / f"{name}.json"
        if p.exists():
            data = json.loads(p.read_text(encoding="utf-8"))
            loaded[name] = data
    return loaded


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", required=True, help="Contest directory")
    ap.add_argument("--round", type=int, default=1, help="Round number (default 1)")
    ap.add_argument("--seed", type=int, default=None, help="Optional RNG seed for reproducible shuffle")
    ap.add_argument("--allow-partial", action="store_true", help="Allow fewer than 4 contestants")
    args = ap.parse_args()

    root = Path(args.dir).resolve()
    contest = json.loads((root / "contest.json").read_text(encoding="utf-8"))
    entries = load_entries(root, args.round)

    missing = [c for c in EXPECTED_CONTESTANTS if c not in entries]
    if missing and not args.allow_partial:
        raise SystemExit(
            f"Missing contestant entries: {', '.join(missing)}. "
            "Deposit all four JSON files (fable, opus, neon, astra) or pass --allow-partial."
        )
    if len(entries) < 2:
        raise SystemExit("Need at least 2 contestant entries to build a blind review page.")

    rng = random.Random(args.seed if args.seed is not None else random.SystemRandom().randint(1, 10**9))
    locked = contest.get("locked_winners", {})

    blind_key = {
        "title": contest["title"],
        "round": args.round,
        "sections": {},
    }
    review_sections = []

    for sec in contest["sections"]:
        sid = sec["id"]
        if sid in locked:
            lw = locked[sid]
            review_sections.append({
                "id": sid,
                "order": sec["order"],
                "title": sec["title"],
                "outline": sec.get("outline", ""),
                "locked": True,
                "locked_spoken": lw["spoken"],
                "locked_notes": lw.get("notes", []),
                "locked_label": lw.get("picked_label", "Locked winner"),
                "candidates": [],
            })
            continue

        avail = [c for c in sorted(entries.keys()) if sid in entries[c].get("sections", {})]
        rng.shuffle(avail)
        mapping = {}
        cands = []
        for idx, cname in enumerate(avail):
            label = LABELS[idx]
            sec_data = entries[cname]["sections"][sid]
            spoken = str(sec_data.get("spoken", "")).strip()
            notes = sec_data.get("notes", [])
            if isinstance(notes, str):
                notes = [notes] if notes.strip() else []
            wc = word_count(spoken)
            mapping[label] = cname
            cands.append({
                "label": label,
                "spoken": spoken,
                "notes": [str(n) for n in notes if str(n).strip()],
                "words": wc,
                "seconds": round(wc / 2.58),
            })
        blind_key["sections"][sid] = mapping
        review_sections.append({
            "id": sid,
            "order": sec["order"],
            "title": sec["title"],
            "outline": sec.get("outline", ""),
            "locked": False,
            "candidates": cands,
        })

    key_path = root / f"blind-key-r{args.round}.json"
    key_path.write_text(json.dumps(blind_key, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    payload = {
        "title": contest["title"],
        "round": args.round,
        "intro_verbatim": contest["intro_verbatim"],
        "sections": review_sections,
        "contestant_count": len(entries),
    }

    out_dir = root / f"review-r{args.round}"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_html = out_dir / "index.html"
    out_html.write_text(render_html(payload), encoding="utf-8")

    print(f"Built blind review page: {out_html}")
    print(f"Saved hidden blind key:  {key_path}")
    print(f"Contestants included:    {len(entries)} (blind labels only in HTML)")
    print(f"Serve durably with:")
    print(f"  python3 .claude/skills/_shared/review_server.py <PORT> \"{out_dir}\"")


def render_html(payload):
    safe_title = html.escape(payload["title"])
    data_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{safe_title} - Round {payload['round']} Blind Copy Review</title>
<style>
  :root {{
    --bg: #f5f6f3;
    --card: #ffffff;
    --ink: #1b241e;
    --muted: #56635a;
    --accent: #1d5b3e;
    --accent-soft: #e7f2ec;
    --warn: #9a3412;
    --warn-bg: #fff3e6;
    --border: #d7dfd9;
    --cue-bg: #eef1ef;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font: 16px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }}
  header {{
    position: sticky;
    top: 0;
    z-index: 20;
    background: rgba(255, 255, 255, 0.96);
    backdrop-filter: blur(8px);
    border-bottom: 1px solid var(--border);
    padding: 12px 18px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
  }}
  .title-wrap h1 {{ margin: 0; font-size: 18px; color: var(--accent); }}
  .title-wrap p {{ margin: 2px 0 0; font-size: 13px; color: var(--muted); }}
  .toolbar {{ display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }}
  .pill {{
    background: var(--accent-soft);
    color: var(--accent);
    font-weight: 600;
    font-size: 13px;
    padding: 6px 12px;
    border-radius: 999px;
  }}
  button {{
    cursor: pointer;
    font: inherit;
    font-size: 13px;
    font-weight: 600;
    border-radius: 8px;
    border: 1px solid var(--border);
    background: #fff;
    color: var(--ink);
    padding: 7px 12px;
    transition: background 0.12s, border-color 0.12s, color 0.12s;
  }}
  button:hover {{ border-color: var(--accent); }}
  button.primary {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
  button.primary:hover {{ background: #164830; }}
  button.warn-btn.active {{ background: var(--warn); color: #fff; border-color: var(--warn); }}
  main {{
    max-width: 1120px;
    margin: 0 auto;
    padding: 18px 14px 80px;
    display: grid;
    grid-template-columns: 1fr;
    gap: 18px;
  }}
  @media (min-width: 960px) {{
    main.with-rail {{
      grid-template-columns: minmax(0, 1fr) 290px;
      align-items: start;
    }}
  }}
  .rail {{
    position: sticky;
    top: 76px;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px;
    font-size: 13px;
  }}
  .rail h2 {{ margin: 0 0 8px; font-size: 15px; color: var(--accent); }}
  .rail-list {{ list-style: none; margin: 0 0 12px; padding: 0; max-height: 55vh; overflow: auto; }}
  .rail-list li {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    padding: 6px 8px;
    border-radius: 6px;
    cursor: pointer;
  }}
  .rail-list li:hover {{ background: var(--bg); }}
  .rail-status {{ font-weight: 600; font-size: 12px; white-space: nowrap; }}
  .st-picked {{ color: var(--accent); }}
  .st-revise {{ color: var(--warn); }}
  .st-open {{ color: var(--muted); }}
  .card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 18px;
  }}
  .card.decided {{ border-left: 5px solid var(--accent); }}
  .card.revise {{ border-left: 5px solid var(--warn); }}
  .sec-head {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: baseline;
    gap: 8px;
    margin-bottom: 8px;
  }}
  .sec-head h2 {{ margin: 0; font-size: 19px; }}
  .outline-box {{
    background: #f9faf8;
    border: 1px dashed var(--border);
    border-radius: 8px;
    padding: 10px 12px;
    font-size: 13px;
    color: var(--muted);
    white-space: pre-wrap;
    margin-bottom: 12px;
  }}
  .tabs {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 12px;
  }}
  .tab-btn {{
    padding: 7px 12px;
    font-size: 13px;
    border-radius: 8px;
    background: #f2f4f2;
    border: 1px solid transparent;
  }}
  .tab-btn.active {{
    background: #fff;
    border-color: var(--accent);
    color: var(--accent);
  }}
  .tab-btn.winner-tab {{
    background: var(--accent-soft);
    border-color: var(--accent);
    color: var(--accent);
  }}
  .compare-grid {{
    display: grid;
    grid-template-columns: 1fr;
    gap: 12px;
  }}
  @media (min-width: 760px) {{
    .compare-grid.side-by-side {{
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }}
  }}
  .entry-pane {{
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px;
    background: #fff;
  }}
  .entry-pane.selected {{
    border: 2px solid var(--accent);
    background: #fbfdfb;
  }}
  .entry-meta {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    margin-bottom: 10px;
    padding-bottom: 8px;
    border-bottom: 1px solid #edf0ee;
    font-size: 13px;
    color: var(--muted);
  }}
  .entry-body p {{ margin: 0 0 10px; }}
  .cue {{
    background: var(--cue-bg);
    color: #3f4b43;
    font-size: 13px;
    font-weight: 600;
    padding: 6px 10px;
    border-radius: 6px;
    margin: 8px 0 10px;
  }}
  details.notes {{
    margin-top: 10px;
    background: #f7f9f7;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px 10px;
    font-size: 13px;
  }}
  details.notes summary {{ cursor: pointer; font-weight: 600; color: var(--accent); }}
  details.notes ul {{ margin: 8px 0 0; padding-left: 18px; }}
  details.notes li {{ margin-bottom: 5px; word-break: break-word; }}
  .decision-bar {{
    margin-top: 14px;
    padding-top: 12px;
    border-top: 1px solid #edf0ee;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
  }}
  textarea {{
    width: 100%;
    min-height: 70px;
    margin-top: 8px;
    padding: 9px 10px;
    border-radius: 8px;
    border: 1px solid var(--border);
    font: inherit;
    font-size: 14px;
  }}
  .modal-backdrop {{
    position: fixed;
    inset: 0;
    background: rgba(15, 23, 18, 0.55);
    display: none;
    align-items: center;
    justify-content: center;
    padding: 16px;
    z-index: 40;
  }}
  .modal-backdrop.open {{ display: flex; }}
  .modal {{
    background: #fff;
    border-radius: 14px;
    max-width: 820px;
    width: 100%;
    max-height: 86vh;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}
  .modal-head {{
    padding: 14px 18px;
    border-bottom: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .modal-body {{
    padding: 18px;
    overflow: auto;
    white-space: pre-wrap;
    font-size: 15px;
    line-height: 1.65;
  }}
  .toast {{
    position: fixed;
    bottom: 18px;
    right: 18px;
    background: var(--ink);
    color: #fff;
    padding: 10px 14px;
    border-radius: 8px;
    font-size: 13px;
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.2s;
    z-index: 50;
  }}
  .toast.show {{ opacity: 1; }}
</style>
</head>
<body>
<header>
  <div class="title-wrap">
    <h1>{safe_title} - Round {payload['round']} Blind Review</h1>
    <p>Neutral labels shuffled per section. Select the winning entry on each section, or ask all contestants to revise.</p>
  </div>
  <div class="toolbar">
    <span class="pill" id="progressPill">0 / 0 decided</span>
    <button id="layoutToggleBtn" type="button">View: Tabs</button>
    <button id="previewBtn" type="button">Preview Stitched VSL</button>
    <button id="copyJsonBtn" class="primary" type="button">Copy Decisions JSON</button>
    <button id="downloadJsonBtn" type="button">Download JSON</button>
  </div>
</header>

<main class="with-rail">
  <div id="sectionsCol">
    <div class="card">
      <div class="sec-head">
        <h2>Dan's Locked Verbatim Intro</h2>
        <span class="pill">Locked</span>
      </div>
      <details open>
        <summary style="cursor:pointer;font-weight:600;color:var(--accent);margin-bottom:8px;">Show / hide verbatim intro</summary>
        <div id="introBody" class="entry-body"></div>
      </details>
    </div>
    <div id="sectionsRoot"></div>
  </div>

  <aside class="rail">
    <h2>What I Decided</h2>
    <ul class="rail-list" id="railList"></ul>
    <div style="display:flex;flex-direction:column;gap:8px;">
      <button id="railPreviewBtn" type="button">Preview Stitched VSL</button>
      <button id="railCopyBtn" class="primary" type="button">Copy Decisions JSON</button>
      <button id="railResetBtn" type="button" style="color:var(--warn);">Reset All Picks</button>
    </div>
  </aside>
</main>

<div class="modal-backdrop" id="previewModal">
  <div class="modal">
    <div class="modal-head">
      <strong style="font-size:16px;">Stitched VSL Preview (Live From Your Picks)</strong>
      <div style="display:flex;gap:8px;">
        <button id="copyPreviewBtn" type="button">Copy Text</button>
        <button id="closePreviewBtn" type="button">Close</button>
      </div>
    </div>
    <div class="modal-body" id="previewText"></div>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
const DATA = {data_json};
const STORAGE_KEY = "absbyai_copy_contest_" + DATA.title + "_r" + DATA.round;

let state = {{
  layout: "tabs",
  activeTab: {{}},
  decisions: {{}}
}};

try {{
  const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null");
  if (saved && saved.decisions) state = Object.assign(state, saved);
}} catch (e) {{}}

function saveState() {{
  try {{ localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); }} catch (e) {{}}
}}

function toast(msg) {{
  const t = document.getElementById("toast");
  t.textContent = msg;
  t.classList.add("show");
  setTimeout(() => t.classList.remove("show"), 2200);
}}

function escapeHtml(s) {{
  return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
}}

function linkify(s) {{
  return escapeHtml(s).replace(/(https?:\\/\\/[^\\s<]+)/g, '<a href="$1" target="_blank" rel="noopener">$1</a>');
}}

function formatSpoken(text) {{
  return String(text || "").split(/\\n\\s*\\n/).map(p => {{
    const trimmed = p.trim();
    if (!trimmed) return "";
    if (trimmed.startsWith("[") && trimmed.endsWith("]")) {{
      return '<div class="cue">' + escapeHtml(trimmed) + '</div>';
    }}
    return "<p>" + escapeHtml(trimmed).replace(/\\n/g, "<br>") + "</p>";
  }}).join("");
}}

function getDecision(sid) {{
  return state.decisions[sid] || {{ status: "open", picked_label: null, notes: "" }};
}}

function setPick(sid, label) {{
  const cur = getDecision(sid);
  state.decisions[sid] = {{
    status: "picked",
    picked_label: label,
    notes: cur.notes || ""
  }};
  state.activeTab[sid] = label;
  saveState();
  renderAll();
}}

function setReviseAll(sid) {{
  const cur = getDecision(sid);
  state.decisions[sid] = {{
    status: "revise_all",
    picked_label: null,
    notes: cur.notes || ""
  }};
  saveState();
  renderAll();
}}

function setNote(sid, val) {{
  const cur = getDecision(sid);
  state.decisions[sid] = Object.assign({{}}, cur, {{ notes: val }});
  saveState();
}}

function buildDecisionsExport() {{
  const out = {{
    title: DATA.title,
    round: DATA.round,
    exported_at: new Date().toISOString(),
    sections: {{}}
  }};
  for (const sec of DATA.sections) {{
    if (sec.locked) {{
      out.sections[sec.id] = {{ status: "locked", picked_label: sec.locked_label, notes: "" }};
    }} else {{
      out.sections[sec.id] = getDecision(sec.id);
    }}
  }}
  return out;
}}

function buildStitchedPreview() {{
  const parts = [];
  parts.push(DATA.title.toUpperCase() + " - STITCHED PREVIEW");
  parts.push("==================================================\\n");
  parts.push("[DAN'S LOCKED VERBATIM INTRO]\\n" + DATA.intro_verbatim.trim());
  for (const sec of DATA.sections) {{
    parts.push("\\n--- " + sec.order + ". " + sec.title + " ---\\n");
    if (sec.locked) {{
      parts.push(sec.locked_spoken);
      continue;
    }}
    const d = getDecision(sec.id);
    if (d.status === "picked") {{
      const cand = sec.candidates.find(c => c.label === d.picked_label);
      parts.push(cand ? cand.spoken : "[Missing entry]");
      if (d.notes && d.notes.trim()) {{
        parts.push("\\n[DAN NOTE: " + d.notes.trim() + "]");
      }}
    }} else if (d.status === "revise_all") {{
      parts.push("[REVISE ALL REQUESTED: " + (d.notes || "No instructions written yet") + "]");
    }} else {{
      parts.push("[NOT PICKED YET]");
    }}
  }}
  return parts.join("\\n");
}}

function renderAll() {{
  document.getElementById("introBody").innerHTML = formatSpoken(DATA.intro_verbatim);
  document.getElementById("layoutToggleBtn").textContent =
    state.layout === "tabs" ? "View: Tabs (switch to Side-by-Side)" : "View: Side-by-Side (switch to Tabs)";

  const root = document.getElementById("sectionsRoot");
  const rail = document.getElementById("railList");
  root.innerHTML = "";
  rail.innerHTML = "";

  let openTotal = 0;
  let decidedCount = 0;

  for (const sec of DATA.sections) {{
    const d = sec.locked ? {{ status: "locked", picked_label: sec.locked_label }} : getDecision(sec.id);
    if (!sec.locked) {{
      openTotal++;
      if (d.status === "picked" || d.status === "revise_all") decidedCount++;
    }}

    // Rail item
    const li = document.createElement("li");
    let stClass = "st-open", stText = "Open";
    if (sec.locked) {{ stClass = "st-picked"; stText = "Locked"; }}
    else if (d.status === "picked") {{ stClass = "st-picked"; stText = d.picked_label; }}
    else if (d.status === "revise_all") {{ stClass = "st-revise"; stText = "Revise all"; }}
    li.innerHTML = '<span>' + sec.order + '. ' + escapeHtml(sec.title) + '</span><span class="rail-status ' + stClass + '">' + escapeHtml(stText) + '</span>';
    li.onclick = () => document.getElementById("sec-" + sec.id).scrollIntoView({{ behavior: "smooth", block: "start" }});
    rail.appendChild(li);

    // Section card
    const card = document.createElement("section");
    card.id = "sec-" + sec.id;
    card.className = "card" + (d.status === "picked" || sec.locked ? " decided" : (d.status === "revise_all" ? " revise" : ""));

    let inner = '<div class="sec-head"><h2>' + sec.order + '. ' + escapeHtml(sec.title) + '</h2>';
    if (sec.locked) inner += '<span class="pill">Locked Winner</span>';
    else if (d.status === "picked") inner += '<span class="pill">Selected: ' + escapeHtml(d.picked_label) + '</span>';
    else if (d.status === "revise_all") inner += '<span class="pill" style="background:var(--warn-bg);color:var(--warn);">Revise All Requested</span>';
    inner += '</div>';

    if (sec.outline) {{
      inner += '<div class="outline-box"><strong>Dan&#39;s outline:</strong>\\n' + escapeHtml(sec.outline) + '</div>';
    }}

    if (sec.locked) {{
      inner += '<div class="entry-pane selected"><div class="entry-body">' + formatSpoken(sec.locked_spoken) + '</div></div>';
      card.innerHTML = inner;
      root.appendChild(card);
      continue;
    }}

    const activeLabel = state.activeTab[sec.id] || (sec.candidates[0] && sec.candidates[0].label);

    if (state.layout === "tabs") {{
      inner += '<div class="tabs">';
      for (const c of sec.candidates) {{
        const isAct = c.label === activeLabel;
        const isWin = d.status === "picked" && d.picked_label === c.label;
        inner += '<button type="button" class="tab-btn' + (isAct ? ' active' : '') + (isWin ? ' winner-tab' : '') + '" data-tab="' + escapeHtml(sec.id) + '|' + escapeHtml(c.label) + '">'
          + escapeHtml(c.label) + ' (' + c.words + 'w)' + (isWin ? ' ★' : '') + '</button>';
      }}
      inner += '</div>';
    }}

    inner += '<div class="compare-grid' + (state.layout === "grid" ? ' side-by-side' : '') + '">';
    for (const c of sec.candidates) {{
      if (state.layout === "tabs" && c.label !== activeLabel) continue;
      const isWin = d.status === "picked" && d.picked_label === c.label;
      inner += '<div class="entry-pane' + (isWin ? ' selected' : '') + '">';
      inner += '<div class="entry-meta"><strong>' + escapeHtml(c.label) + '</strong><span>' + c.words + ' spoken words (~' + c.seconds + 's)</span>'
        + '<button type="button" class="' + (isWin ? 'primary' : '') + '" data-pick="' + escapeHtml(sec.id) + '|' + escapeHtml(c.label) + '">'
        + (isWin ? 'Selected ★' : 'Select ' + escapeHtml(c.label)) + '</button></div>';
      inner += '<div class="entry-body">' + formatSpoken(c.spoken) + '</div>';
      if (c.notes && c.notes.length) {{
        inner += '<details class="notes"><summary>Notes & Study Links Outside Spoken Copy (' + c.notes.length + ')</summary><ul>';
        for (const n of c.notes) inner += '<li>' + linkify(n) + '</li>';
        inner += '</ul></details>';
      }}
      inner += '</div>';
    }}
    inner += '</div>';

    // Decision bar
    const isRev = d.status === "revise_all";
    inner += '<div class="decision-bar">';
    for (const c of sec.candidates) {{
      const isWin = d.status === "picked" && d.picked_label === c.label;
      inner += '<button type="button" class="' + (isWin ? 'primary' : '') + '" data-pick="' + escapeHtml(sec.id) + '|' + escapeHtml(c.label) + '">'
        + (isWin ? 'Selected ' + escapeHtml(c.label) + ' ★' : 'Select ' + escapeHtml(c.label)) + '</button>';
    }}
    inner += '<button type="button" class="warn-btn' + (isRev ? ' active' : '') + '" data-revise="' + escapeHtml(sec.id) + '">None of these - revise all</button>';
    inner += '</div>';

    const ph = isRev
      ? "Required: tell all four contestants exactly what to change in Round " + (DATA.round + 1) + " for this section..."
      : "Optional note or small tweak to apply when stitching this winning section...";
    inner += '<textarea data-note="' + escapeHtml(sec.id) + '" placeholder="' + escapeHtml(ph) + '">' + escapeHtml(d.notes || "") + '</textarea>';

    card.innerHTML = inner;
    root.appendChild(card);
  }}

  document.getElementById("progressPill").textContent = decidedCount + " / " + openTotal + " decided";

  // Bind events
  root.querySelectorAll("[data-tab]").forEach(btn => {{
    btn.onclick = () => {{
      const [sid, lbl] = btn.getAttribute("data-tab").split("|");
      state.activeTab[sid] = lbl;
      saveState();
      renderAll();
    }};
  }});
  root.querySelectorAll("[data-pick]").forEach(btn => {{
    btn.onclick = () => {{
      const [sid, lbl] = btn.getAttribute("data-pick").split("|");
      setPick(sid, lbl);
    }};
  }});
  root.querySelectorAll("[data-revise]").forEach(btn => {{
    btn.onclick = () => setReviseAll(btn.getAttribute("data-revise"));
  }});
  root.querySelectorAll("[data-note]").forEach(ta => {{
    ta.oninput = () => setNote(ta.getAttribute("data-note"), ta.value);
  }});
}}

document.getElementById("layoutToggleBtn").onclick = () => {{
  state.layout = state.layout === "tabs" ? "grid" : "tabs";
  saveState();
  renderAll();
}};

function openPreview() {{
  document.getElementById("previewText").textContent = buildStitchedPreview();
  document.getElementById("previewModal").classList.add("open");
}}
document.getElementById("previewBtn").onclick = openPreview;
document.getElementById("railPreviewBtn").onclick = openPreview;
document.getElementById("closePreviewBtn").onclick = () => document.getElementById("previewModal").classList.remove("open");
document.getElementById("copyPreviewBtn").onclick = () => {{
  navigator.clipboard.writeText(document.getElementById("previewText").textContent);
  toast("Copied stitched VSL preview");
}};

function copyDecisions() {{
  const txt = JSON.stringify(buildDecisionsExport(), null, 2);
  navigator.clipboard.writeText(txt);
  toast("Copied decisions JSON to clipboard");
}}
document.getElementById("copyJsonBtn").onclick = copyDecisions;
document.getElementById("railCopyBtn").onclick = copyDecisions;

document.getElementById("downloadJsonBtn").onclick = () => {{
  const txt = JSON.stringify(buildDecisionsExport(), null, 2);
  const blob = new Blob([txt], {{ type: "application/json" }});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "decisions-r" + DATA.round + ".json";
  a.click();
  toast("Downloaded decisions-r" + DATA.round + ".json");
}};

document.getElementById("railResetBtn").onclick = () => {{
  if (!confirm("Reset all picks for this round?")) return;
  state.decisions = {{}};
  saveState();
  renderAll();
}};

renderAll();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    main()
