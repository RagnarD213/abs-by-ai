---
name: copy-contest
description: >
  Run a four-AI blind section-by-section VSL copy contest (Fable, Opus, Neon, Astra) from Dan's outline and verbatim
  intro, deliver an interactive review page where Dan picks the winning section or requests a revision across all four
  entrants, automatically stitch the winning sections into one unified VSL Google Doc, and log the diff lessons back
  into the shared copywriting brain. Use whenever Dan invokes /copy-contest, asks to run a VSL copy contest, wants to
  pit Fable, Opus, Neon and Astra against each other on a VSL, or wants to stitch section winners into one unified VSL.
  For ad scripts (3 styles) or post-purchase upsells use /dan-copywriting; for final polish use /copy-edit; for VSL
  competitor research use /vsl-outline.
---

# Copy Contest (/copy-contest)

Created 2026-12-01 after Dan stitched the All American Greens VSL from independent Fable, Opus, and Neon drafts ("This was a substantial improvement, and the Neon entry was especially good. I think with Neon, that, and what we have here, we can change our process for VSL.").

## Mixed passages and current writing lessons

Read `references/contestant-learning.md` before briefing or writing any entry, especially Astra. This contains December 1 evidence from Dan's actual combined draft, distinguishing explicit feedback from observed retention. Dan's new four-contestant workflow supersedes the November blanket ban on Astra writing sales copy; keep the historical lessons about weak language and wandering from his outline.

Dan can choose entire sections OR combine passages from several entrants and edit them himself. For mixed selection, use `scripts/build_packet_review.py` with `assets/review.html`; see `references/review-packet.md`. This version supports whole-entry picks, appending exact highlighted excerpts, an editable assembly, reject-all feedback, browser autosave, version-bound backup/import, and partial/complete export with a source map. Use neutral labels and omit identifying metadata in a blind packet; the historical worked example uses known names. The packet helper and the blind helper below have different JSON/decision schemas: do not pass one helper's backup directly into the other's stitcher. Use the packet page's assembled export and source map for mixed selections, then the coordinator prepares Google Docs output.

Keep packets immutable. Carry accepted wording and provenance into a new round explicitly; never carry an old approval onto revised text. Retain previous rounds and stable labels once Dan starts reading. Locked intro and selected wording remain exact; show proposed transition changes separately. Do not infer that unselected copy was explicitly rejected, fabricate section rankings, or treat retained medical/product claims as verified facts. A draft is not approval for filming or publication.

Implementation scope: the stitch helper creates local draft/batch files; the coordinator separately writes a Google Doc through an available authorized route and verifies it. Neither helper dispatches contestants or syncs browser decisions into project files automatically. Ingest the decisions backup at review pauses. Verify actual available models at run time instead of relying on the version examples below. Creation of this skill alone does not start a contest or authorize new handoffs.

## The core model

1. **Research brief first** (`/vsl-outline` research + verified product facts/Supplement Facts + competitor VSL transcripts).
2. **Dan writes the spine and the intro verbatim:** After reading the research brief, Dan writes the VSL outline and writes the opening section (roughly the first minute: hook + opening promise/transition) word for word.
3. **Break everything after Dan's intro into numbered sections** matching his outline in exact order.
4. **Four contestants compete blind on every section:** **Fable**, **Opus**, **Neon**, and **Astra**.
   - Every contestant gets the exact same packet: the common research brief, real product facts/label, matched competitor VSL passages for pacing, Dan's verbatim intro (locked, never rewritten), and the ordered section list.
   - Contestants work independently and never read each other's drafts.
   - Each contestant outputs a structured JSON file (`entries/<contestant>.json`) containing spoken copy, filming cues, and any study links or fact flags kept cleanly outside the spoken copy in `notes`.
5. **Interactive blind review artifact (`review_server.py`):**
   - Sections appear in exact outline order with neutral labels (`Entry A`, `Entry B`, `Entry C`, `Entry D`), freshly shuffled per section so there is zero halo bias across sections. Model names never appear in the review HTML, JS, filenames, or chat until Dan asks.
   - On every section, Dan either:
     - **Selects the winning entry** (with optional quick tweak notes), OR
     - Clicks **"None of these - revise all"** and writes the exact modifications he wants all four contestants to make.
   - A live **Preview Stitched VSL** button lets Dan read his verbatim intro plus all picked sections together before exporting his `decisions.json`.
6. **Automated stitching & partial Round-2 loop:**
   - Winning sections stay locked.
   - If any section is marked `revise_all`, `stitch.py` generates a tight Round-2 revision brief containing ONLY the unpicked sections, Dan's exact modification notes, and the locked neighboring lines so transitions join cleanly.
   - Once every section has a winner, `stitch.py` stitches Dan's verbatim intro + every winning section into one unified VSL markdown file, checks it with `scripts/voice/voice_check.py`, builds a clean Google Docs batch JSON for a separate coordinator write, and saves the hidden blind scorecard locally (revealed only when Dan asks).
7. **Continuous learning loop:** After Dan finishes his final hand edits on the stitched VSL, diff his final against the stitched draft and log what won, what lost, and every hand edit in `.claude/skills/dan-copywriting/examples/LOG.md` and shared memory so all four contestants improve on the next VSL.

## Standing safety & orchestration rules (NON-NEGOTIABLE)

- **Never call Gemini or Antigravity from Claude or Codex (`no-google-subscription-from-third-party-apps`, 2026-11-29):**
  - When coordinating from **Claude Code** or **Codex**, NEVER invoke `agy`, `gemini` CLI, or any Google consumer OAuth bridge to produce the Neon entry.
  - Generate **Fable** (Claude Fable 5.2, high effort), **Opus** (Claude Opus 5.5, high effort), and **Astra** (Codex newest Astra, currently `gpt-6.2-astra` at high effort via Codex CLI) directly inside the authorized session, and assemble the self-contained **Neon Handoff Packet** (`packets/NEON-START-HERE.md` + common research) with a ready-to-paste starter prompt so Dan launches **Neon** natively in the official Antigravity app.
- **Never start handoffs yourself (`never-start-handoffs-yourself`, 2026-11-29):** Write the handoff and starter prompt and wait for Dan to launch it unless he explicitly authorized launching in the same request.
- **Contest sidebar task naming (Dan, 2026-12-03):** Every contest handoff and starter prompt must tell the session to name its sidebar chat `<BRIEF DESCRIPTION> - <MODEL>` in ALL CAPS (for example: `Name this chat "VSL COPY - NEON".` or `Name this chat "UPSELL COPY - OPUS".`; use `<BRIEF DESCRIPTION> - COORDINATOR` for a separate coordinator tab). Each AI renames its sidebar conversation immediately at task start (`ConversationService/UpdateConversation` in Antigravity, `set_session_title("self", ...)` in Claude). Use this format for explicit contests only, and never leak model names into blind review files, HTML, URLs, or chat summaries.
- **When running inside Antigravity (Neon):** Write `entries/neon.json` directly (blind to any other entries in `entries/`), then provide the ready-to-paste starter prompt for the Claude/Codex side if the other three entries have not been generated yet. Once all four JSON files exist in `entries/`, any AI can run `build_review.py` and serve the blind review page.
- **Voice & compliance guardrails for every contestant:**
  - Follow `.claude/skills/dan-copywriting/SKILL.md` and `Docs/VSL_SCRIPT_CONTEST_RESULT_20261110.md`: no em or en dashes anywhere, no staccato fragment runs, no insulting the prospect without context, no hedging/essay voice, no invented customer testimonials/sales history/offer terms, no claims for ingredients not in the bottle.
  - Put all study links, verbatim quotes, label-dose gaps, and open confirmations in the section's `notes` array (outside `spoken`), never inside the spoken script.
  - Keep pacing tight: translate lab numbers into plain everyday percentages ("up more than 1,000% from one bowl of soup" beats "1.1 to 20.8 ug/L"), paint concrete physical hassle for each ingredient on the counter, keep the Product Reveal fast (what it is + what's inside, saving future pacing for the First CTA), and keep the Taste Objection short and punchy.

## Contest folder layout

Every contest lives in `Contest/copy-contest-<slug>-YYYYMMDD/` (keep private business financials, unreleased formulas, or customer data out of the public repo):

```text
Contest/copy-contest-<slug>-YYYYMMDD/
  contest.json                 # Product, slug, verbatim intro, ordered sections
  entries/
    fable.json                 # Contestant 1 output
    opus.json                  # Contestant 2 output
    neon.json                  # Contestant 3 output
    astra.json                 # Contestant 4 output
  packets/
    CONTESTANT-BRIEF.md        # Identical shared brief for all 4 contestants
    NEON-START-HERE.md         # Self-contained Neon prompt for Antigravity
  blind-key-r1.json            # Hidden per-section label -> contestant map (never shown in UI)
  review-r1/
    index.html                 # Standalone blind review artifact (served via review_server.py)
  decisions-r1.json            # Dan's exported picks & revision notes
  stitched/
    vsl-unified-draft.md       # Unified VSL draft + Study & Notes Appendix
    vsl-spoken-only.txt        # Spoken words only (checked by voice_check.py)
    batch.json                 # Styled Google Docs batch operations
    scorecard-hidden.md        # Hidden win/word tally per contestant (reveal only when asked)
```

## Entry JSON schema (`entries/<contestant>.json`)

Every contestant writes UTF-8 JSON matching this exact structure (no model name inside `spoken` or `notes`):

```json
{
  "contestant": "neon",
  "round": 1,
  "sections": {
    "sec-01": {
      "spoken": "Plain spoken copy with [FILMING CUES] on their own lines. No em dashes.",
      "notes": [
        "Study link or dose-vs-label note outside the spoken copy.",
        "Any fact Dan needs to confirm before filming."
      ]
    }
  }
}
```

## Step-by-step workflow

### Step 1: Initialize the contest from Dan's outline + verbatim intro

```bash
python3 .claude/skills/copy-contest/scripts/init_contest.py \
  --dir "Contest/copy-contest-<slug>-YYYYMMDD" \
  --title "<Product Name> VSL" \
  --intro-file path/to/dan-intro.txt \
  --sections-file path/to/sections.json
```

`sections.json` is an ordered JSON list of sections after Dan's intro:
```json
[
  {
    "id": "empathy",
    "title": "Relate to the Prospect's Problems",
    "outline": "Dan's exact outline bullets and bracket notes for this section",
    "model_ref": "TestoGreens Max 0:00-2:00 & ~9:00"
  }
]
```

### Step 2: Generate all 4 entries independently

- **Fable, Opus, Astra** (run in isolated prompts that receive ONLY `packets/CONTESTANT-BRIEF.md`, `contest.json`, and the shared research folder, never another contestant's JSON).
- **Neon** (Dan launches natively in Antigravity using `packets/NEON-START-HERE.md`; Neon writes `entries/neon.json` without reading `fable.json`, `opus.json`, or `astra.json`).
- Validate every entry's spoken copy with `python3 scripts/voice/voice_check.py --hard` before building the review page (fix any em/en dashes or banned phrases in that contestant's own turn).

### Step 3: Build and serve the blind section-by-section review artifact

```bash
python3 .claude/skills/copy-contest/scripts/build_review.py \
  --dir "Contest/copy-contest-<slug>-YYYYMMDD" \
  --round 1
```

Then serve `review-r1/` on a local port using the shared review server (so Dan can inspect it in his browser or side pane):

```bash
python3 .claude/skills/_shared/review_server.py <PORT> "Contest/copy-contest-<slug>-YYYYMMDD/review-r1"
```

Send Dan the review link and stop. Do not reveal which entry is which model.

### Step 4: Stitch Dan's picks (or generate a targeted Round-2 revision brief)

Once Dan saves or pastes `decisions-r1.json` into the contest directory:

```bash
python3 .claude/skills/copy-contest/scripts/stitch.py \
  --dir "Contest/copy-contest-<slug>-YYYYMMDD" \
  --round 1 \
  --decisions "Contest/copy-contest-<slug>-YYYYMMDD/decisions-r1.json"
```

- **If any section is marked `revise_all`:** `stitch.py` outputs `round-2-revision-brief.md` with ONLY those sections, Dan's exact modification instructions, and the locked neighboring lines. Run only those sections across the 4 contestants, build `review-r2/index.html` (showing locked winners collapsed and revised sections open for selection), and repeat.
- **When every section has a winner:** `stitch.py` produces:
  - `stitched/vsl-unified-draft.md`
  - `stitched/vsl-spoken-only.txt` (auto-checked with `voice_check.py`)
  - `stitched/batch.json` (ready to write cleanly into a Google Doc via `gdocs mutate batch <DOC_ID> --replace-all -f stitched/batch.json`, followed by `delete-bullets` if updating an existing bulleted doc)
  - `stitched/scorecard-hidden.md` (reveal only if Dan asks)

### Step 5: Capture the learning loop

After Dan finishes polishing the stitched Google Doc:
1. Run a paragraph-level attribution diff between Dan's final VSL and the 4 contestant entries.
2. Record what won each section, why the runner-ups lost, and every hand edit Dan made in `.claude/skills/dan-copywriting/examples/LOG.md` (and update `dan-copywriting/SKILL.md` + shared memory if a pattern repeats).
3. Keep learning in the project and skill. Publish or push only when separately authorized; contest creation does not authorize publishing private copy or research.
