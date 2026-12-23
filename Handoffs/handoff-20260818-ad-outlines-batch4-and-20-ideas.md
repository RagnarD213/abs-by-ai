# Handoff: Write 4 approved ad outlines + brainstorm 20 new skip-stopper-first ideas

**Date:** 2026-08-18
**Project:** Abs By AI
**Business goal this serves:** Marketing (feeds the ad-production pipeline for the now-running Google Ads account)

## Objective

Two deliverables, in order:

1. **Write out 4 approved outlines in full** (Dan's outline format, mirroring the structure of the existing AD 1–15 outlines) and place them in the Google Doc "Abs By AI ad outlines - batch 1" (`160O1s3xcUGlVU_BjtZR5u_V2WgE9JSREUftUTPuZQEw`), directly below AD 15 and above the first TEMPLATE block. Dan reviews them in the doc, then they flow to `/scriptwriting`.
2. **Brainstorm 20 additional ad ideas** presented in chat as short skeletons (like the 2026-08-18 batch), with the ENTIRE creative effort concentrated on the first 5 seconds. Dan's exact framing: *"if they don't watch beyond 5 seconds (which 80, 90% of people won't for most ads), then the rest of what you write in there doesn't really matter."* Script the first 5–10 seconds in MORE detail than the rest of the skeleton.

## Current State

- The outlines doc holds **AD 1–15** plus 13 blank TEMPLATE blocks. All 15 have finalized scripts already (scripts doc `1r3Jmuihyryq0qv2Y3A--D_yaerF9B_ZqAb-QvOuAwjg`).
- On 2026-08-18 a 10-idea brainstorm was pitched in chat. Dan approved **4** (ideas 1, 5, 6, and a modified 7 — skeletons below) and killed 6. Nothing has been written into the doc yet.
- The `/ad-outlines` skill (`.claude/skills/ad-outlines/SKILL.md`) carries the full calibration history (v3, 2026-08-07 batch review) and the exact Google-Docs delivery mechanics. **Read it in full before writing anything.** Note the file currently has uncommitted local edits from another session — don't sweep them into an unrelated commit.

## The 4 approved skeletons (write these out in full)

**A. Delete Every Fitness App on Your Phone**
- Skip stopper: [SCREEN RECORDING: deleting fitness apps one by one] "Delete all of them. They're why you're still fat." [CUT TO ABS]
- Believable promise: apps give you data; none give you a *reason*. I got the reason first — the AI goal picture — and everything else followed.
- Conditioning: the app graveyard every guy has → knowledge was never the missing piece → goal image + one plan that fits your actual life. CTA 1 / product conditioning (trainer + nutritionist) / CTA 2.

**B. Three Gym Memberships. Zero Results. One Picture.**
- Skip stopper: [THREE GYM KEY TAGS TOSSED ON TABLE] "I paid for three gym memberships I never used. This free picture is what finally worked." [ABS]
- Believable promise: money was never the missing ingredient — a reason was.
- Conditioning: past wasted spend (past tense — does NOT assume a current membership) → goal image as the daily reason → the plan. Distinct from AD 13 (expert-cost tally): this is his own wasted-money confession.

**C. I'm Not Disciplined. I Still Hate Working Out.**
- Skip stopper: [ABS ON SCREEN] "I have abs, and I'm going to be honest: I'm not disciplined, and I still hate working out."
- Believable promise: a guy with abs claiming no discipline opens a gap only watching closes. Answer: I never found discipline — I found a reason I couldn't stop looking at.
- Conditioning: "you don't have a discipline problem" absolution → motivation compounds when the goal wears your own face → the system carried the rest.

**D. I Dare You to Look at Yourself With Abs — WITH DAN'S MODIFICATION (use his version, not the original pitch):**
- Opening is an **AI-generated video of Dan ~20 lbs heavier** saying "This is me with abs." Shown QUICK on his phone held to camera. Then the phone drops out of frame and the REAL Dan says: **"This isn't AI. This is the real me."** Then the dare: generate your own.
- The fake-heavier-Dan clip is a new production asset (an AI video of Dan himself, heavier — his own direction, so consent is not an issue). Per the standing labeling decision, tag the AI clip on screen ("AI-GENERATED") — the script's own reveal line makes the honesty the point, so the label reinforces rather than undercuts it. It is NOT a side-by-side before/after (the two versions never share a frame), so the standing no-side-by-side rule is satisfied — keep it that way when writing the cues.

## Killed ideas — do NOT re-pitch these devices (and fold the reasons into the 20 new ideas)

| Idea | Why Dan killed it |
|---|---|
| My Daughter Asked Who That Was | Too slow-developing; turn not inside 5 seconds |
| Stop Taking Advice From Guys on Gear | First 5s reads as *complaining* about influencers before the payoff — they skip |
| I Ate This Yesterday (burger + abs) | Marketing idea fine, but **inappropriate to upload at this stage of the ad account** (fresh reinstatement) |
| I Used to Blame Genetics | Too slow in the first 5–10 seconds |
| Nobody Looked at Me in This Picture | Too slow in the first 5–10 seconds |
| Three Workouts a Week | **Wrong product framing: Dan wants them working out EVERY DAY with a shorter workout.** Never sell a 3-day week |

New calibration lessons from this round (worth adding to the skill's SKIP STOPPER section when executing):
1. **"Complaining before the payoff" is its own kill category** — an enemy hook where the first 5s is Dan griping (about influencers, apps, whatever) reads as a rant, not a reason to stay. The command/instruction form survives; the complaint form doesn't.
2. **Ad-account risk is now a live filter at the idea stage**, not just wording: indulgence-food-on-camera imagery was killed purely for account-stage risk. When in doubt, flag account risk in the pitch itself like the gear-wording flag.
3. **Product framing rule: daily short workouts, never "N days a week."**

## Key Decisions Already Made

- Brainstorms are pitched in chat first; only approved ideas go into the doc. Approved batch = A–D above, exactly.
- All the settled `/ad-outlines` rules stand: men-only, perceived problem not the analytically-correct one, no assumed paid services, no sleep, no weight-loss-drug names or medication angle, "embarrassing" not "humiliating", no side-by-side before/after outside real app UI, no product-doubt hooks, attraction/relationship stakes encouraged, controversial direct-response tone with the edge in the CLAIM not in reject-able language.
- Dan's facts: before photo 2024 at 38 / 200 lb; abs back at 40; span ~two years; ONE daughter; before = slightly-enhanced photo, after = outdoor shoot frame (trees, hands on hips).

## Detailed Plan

1. Read `.claude/skills/ad-outlines/SKILL.md` in full (skip-stopper rules, 2026-08-07 batch-review lessons, delivery mechanics).
2. Read AD 1 and AD 3 in the outlines doc (Drive MCP `read_file_content`, the export is ~70k chars — extract with jq/python) to re-absorb Dan's exact section skeleton: Skip stopper → Believable promise → Conditioning content → CTA 1 → Conditioning content → CTA 2, with ALL-CAPS bracketed cues.
3. Write the four outlines (A–D) in full, mirroring that skeleton beat-for-beat. Number them **AD 16 — … / AD 17 / AD 18 / AD 19** with a ` - FABLE` (or current-model) author tag matching the doc's convention. Spend the most care on the first 5 seconds of each.
4. Deliver into the doc via the skill's clipboard-HTML mechanics (osascript HTML flavor + utf8 flavor, paste after AD 15's closing `–` separator, screenshot after every paste, verify by Drive MCP re-read; ADs 1–15 must be byte-unchanged).
5. Dan reviews the four in the doc; revise per his notes.
6. **Then** brainstorm the 20 new ideas in chat. Requirements: first 5–10 seconds scripted in detail (near word-for-word for the first line, with the on-screen visual named), turn inside ~12–14 spoken words, nothing that duplicates AD 1–19 or the killed-device list above, each idea ≤6 lines total so the batch is reviewable. Flag any idea carrying account-stage risk or wording risk inline.
7. Update the skill's SKIP STOPPER section with the three new lessons above (its file already has uncommitted edits — commit the skill change deliberately, alone or with a same-topic commit).
8. OPEN: whether any approved-and-written outline should also get an immediate `/scriptwriting` pass — Dan decides after reviewing.

## Things to Avoid / Lessons Learned

- The doc's Drive export exceeds the MCP result cap — it lands as a JSON file; extract `fileContent` with python/jq.
- All the clipboard traps in the skill are real and recurrent: browser-driven `cmd+c`/`cmd+x` never populates the macOS clipboard; the first `cmd+v` can paste a stale image from Docs' internal clipboard even when `clipboard info` looks right; recover with `cmd+z`, re-set both flavors, re-paste. Screenshot after every paste.
- Paste into the plain `–` separator paragraph, never inside a bullet.
- Two agents in one Chrome fight over navigation — check no concurrent session is driving the browser.

## Relevant Files & Locations

- Outlines doc: "Abs By AI ad outlines - batch 1" — `160O1s3xcUGlVU_BjtZR5u_V2WgE9JSREUftUTPuZQEw`
- Scripts doc (downstream): `1r3Jmuihyryq0qv2Y3A--D_yaerF9B_ZqAb-QvOuAwjg`
- Skill: `.claude/skills/ad-outlines/SKILL.md` (has uncommitted local edits from another session)
- This handoff: `Handoffs/handoff-20260818-ad-outlines-batch4-and-20-ideas.md`

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | Claude Opus, standard thinking |
| **If Claude usage is high / approaching a limit** | Claude Sonnet 5, standard thinking |

This is brand-voice ad copywriting — an **always-Claude** task regardless of usage; never Codex. The hook-writing half is genuinely hard (Dan kills ~70–85% of hooks), so don't drop below Sonnet 5.

## Starter Prompt for the Next Task

> Read `Handoffs/handoff-20260818-ad-outlines-batch4-and-20-ideas.md` and `.claude/skills/ad-outlines/SKILL.md` in full. First deliverable: write the four approved outlines (A–D in the handoff — including Dan's modified fake-AI-Dan reveal for D) in Dan's exact outline format and place them in the outlines Google Doc as AD 16–19, below AD 15 and above the templates, using the skill's clipboard-HTML delivery mechanics. Verify ADs 1–15 unchanged via a Drive re-read. After Dan reviews those, brainstorm 20 new ad ideas in chat with the first 5–10 seconds scripted in detail per the handoff's requirements — the payoff must land inside 5 seconds or the idea is dead.
