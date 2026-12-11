---
name: vsl-outline
description: "Research winning video sales letters and outline a VSL before scripting after Dan's approval. Use for “outline a sales video,” “what are the winners doing?” or studying category leaders on VidTao. Excludes paid ad outlines, organic scripts and Codex marketing writing."
---
For Abs By AI, first read `Docs/rules/copy-and-scripts.md` from the project root.

## When to use

Outline (and, once Dan approves the outline, script) a video sales letter (VSL) by modeling the winning VSLs in its
category instead of Claude's own taste: find who is spending the most on VidTao right now, download and transcribe
their VSLs, map their structure, timing and tactics, then build an outline that is unique and attention-grabbing in
the first minutes and follows the winners closely after that. Use whenever Dan asks for a VSL, a sales video, a
sales video outline, a funnel to model, "what are the winners doing", or a VSL contest between AIs, even if he
doesn't say "/vsl-outline". For ads use /ad-outlines and /scriptwriting; for organic videos /scriptfromoutline.


# /vsl-outline

## Outlines are written for copy contests (Dan, 2026-12-03)

VSL and upsell scripts are now written through `/copy-contest`: two writers on two models, each in a different proven
winner's style, compete section by section and Dan picks. **Every outline this skill produces must be
contest-ready**, in the format in "Contest-ready outline format" below (step 5b). Why: on All American Greens Upsell 2
the outline was already near-finished copy (about 1,740 words for a 2,100-word script), so both writers transcribed it
and 9 of 12 sections came back 93% to 100% identical. Dan: he wants "two more substantially different entries and not
so many things that are identical or nearly identical." The research steps below are unchanged.

Built 2026-11-08 from the Great Again T work (`Handoffs/great-again-t-20261105/vsl-outlines-AB-20261108.md` is the
worked example; the research is in `Docs/testosterone-funnels-20261105/`).

## READ FIRST: Dan's 2026-11-09 verdict (overrides the steps below where they conflict)

Dan read the Great Again T scripts this skill produced (Claude's outline, Claude's scripts, AI operator panels rating
them "top 10%") and called them "awful, terrible ... absolutely unacceptable output ... it would lose all my money." He
tested every other AI and concluded that **AI cannot write a VSL like this without an outline from him.** So:
- **Dan writes (or co-writes) the outline.** The script follows his outline section by section, keeps his lines nearly
  verbatim, and expands only where he left an instruction. Never script from a Claude-only outline (steps 5 to 7 below
  are research support for Dan's outline, not a substitute for it).
- **No default Claude copy.** Write like Dan, V Shred and TestoGreens write: their sentence shapes, their plain
  claims, their selling language, modeled closely in the body (ingredients, reveal, price, guarantee, close).
- **The intro = a proven idea + an original attention idea.** Claude's intros were "just a weaker version of the proven
  ideas." Dan's fix for Great Again T: "eat this, not that" food swaps, held up to camera, which combine the winners'
  proven food angle with another proven format (the Healthy Back Institute "do this, not that" commercial) and are new
  in testosterone VSLs. If the first 30 seconds don't grab, nothing after matters.
- **AI panels are not proof.** Their "top 10%" scores did not survive Dan's read. Use them only to catch leaks.
- Worked example of the new process: `Handoffs/great-again-t-20261105/contest2/` (Dan's outline, blind three-model
  script contest: Opus 5.5, Fable 5.2, Codex Astra). Memory: `vsl-scripts-from-dans-outline`.

## Contest result and the new workflow (Dan, 2026-11-10)

The blind three-model contest on Dan's own outline failed for every model (Fable 5.2 1st, Opus 5.5 2nd, Codex Astra 3rd; none shippable). Before any sales-copy work read `Docs/VSL_SCRIPT_CONTEST_RESULT_20261110.md`: Dan's feedback word for word, the seven reasons the models failed, and the approach Dan adopted on 2026-11-10 (Dan writes the spine; AI does fenced section jobs with his line before and after, a word cap and the winner's passage; swipe-and-swap for closely modeled body sections; idea menus ranked by how surprising they are to the prospect; line edits only on request; Fable 5.2 for section jobs; a separate fact-check pass that never softens). Do not write a whole VSL again unless Dan explicitly asks.

## The rule this skill exists for

Dan, 2026-11-08: *"Using Claude's own judgment and taste for these things doesn't work. That's why so many people have
tried to make ads with Claude, and they didn't work. That's why a lot of our ads previously that we made didn't work.
We need to use the judgment of people who are proven to be successful."*

What went wrong before this skill, all in one session, all caught by Dan: Claude recommended opening on Dan's story
(neither winner does); paid off every food in its own section (neither winner does: the foods are bait); and on audit
had about 15 more places where it followed its own preference (length, shock proof, stats montage, client story,
"food first, supplement second", voiceover vs on camera, Q&A questions, page details). Memory:
`model-proven-funnels-exactly`.

**So the default is: copy what the winners actually do, checked line by line against their transcripts and pages.**
The only allowed reasons to differ, and each one is written down next to the change:
1. **Rip-off risk**, mostly in the first few minutes (see "Unique up front" below).
2. **Untrue for us**: a fake regular price, invented scarcity, a doctor we don't have, testimonials we don't have. Keep
   the tactic and write the truthful version of it; never drop it for a softer substitute.
3. **Product difference**: our ingredients, our mechanism, our offer.
4. **Dan's explicit call.**

Anything else that differs from the winners is a mistake. A deliberate experiment is allowed only when labeled as an
untested bet, never presented as the recommendation.

## Steps

### 0. Before anything
- AGENTS.md "Sales videos: outline first": the outline is agreed with Dan before any script. Dan can waive it explicitly.
- AGENTS.md "Marketing advice: proven direct response only": name who runs each tactic.
- Category check: a VSL is sales copy that ships, so the claims rules on record apply (briefly). No em or en dashes in
  anything outward facing.

### 1. Find the winners (VidTao, Dan's login, Claude in Chrome)
- Ad search sorted by recent spend: `https://www.vidtao.com/ad-search?q=<term>&sort=spend30&dir=desc`. Search the
  category words and the hero ingredient. Brand pages `https://www.vidtao.com/brand/<id>` show lifetime spend, last 30
  days, monthly spend, top ads with lengths and hooks, and **landing pages ranked by share of spend**.
- **Recent spend beats lifetime spend.** A brand at its peak month right now (TestoGreens, Oct 2026) is stronger evidence
  than a big lifetime number that has cooled off.
- Pick two models: usually the biggest current pure-marketing funnel (no brand to lean on) and the closest big brand
  to Dan's position (a fit founder: V Shred). Note how many ads each tests into one page; volume is often the real edge.
- Never start the paid VidTao trial. If the page redirects to onboarding, pick the niches and go back to the URL.
- JS output that contains `?`, `=` or `&` gets blocked as cookie data: strip them before returning (`.replace(/[?=&]/g,' ')`).

### 2. Get the full VSLs and transcribe them
- On the sales page, list the video streams:
  `performance.getEntriesByType('resource').map(e=>e.name).filter(n=>/m3u8/.test(n))` (strip `?=&` before returning).
  Most use Vidalytics: `.../stream.m3u8` plus `..._variant.m3u8` files; the variant name shows the format
  (`1920x1080` horizontal, `720x1280` vertical).
- Download audio only with the repo ffmpeg and a Referer header, then transcribe: `scripts/transcribe.py` (usage and
  traps in its header). An 80-minute pair takes roughly 20 minutes.
- Ads: VidTao's ad modal often has no transcript; play the ad in the modal and read the YouTube id from the iframe
  (`embed/<id>`), then yt-dlp the audio.
- Save one transcripts file, paragraphs with start timestamps: `Docs/<topic>-funnels-<date>/VSL_TRANSCRIPTS.md`.

### 3. Inspect the funnel itself
- **Take the quiz** with "No" on every answer and see where it goes. V Shred's 4-question quiz is a dummy: every answer
  lands on the same video. Its jobs are the "Take the quiz" call to action, small yeses, and previewing the video's
  promises. Dan, 2026-11-08: no data questions (Google Ads already reports age; asking is intrusive).
- Note every page element: headline, "click to unmute," resume watching, "In this video you'll learn" bullets, when the
  buy button appears, study references under the video, the price ladder, the guarantee, bonuses, upsells.
- Check every landing page the brand runs (VidTao's list): a no-quiz and a quiz version of the same VSL is a real
  head-to-head (V Shred: ~$4.0M direct vs ~$2.2M quiz; the quiz version is the one still running).

### 4. Map the structure
- `python3 scripts/sections.py <transcripts.md> "<start heading>" "<end heading>"` gives words per paragraph and a
  running total. Build a table: section, timestamp, words, what it does.
- Write down specifically: what the headline promises and **when (or whether) it is paid off**; when the spokesman
  first appears (in both winners: after the hook, about minute 3); the mechanism's name and how often it repeats; the
  shock proof; the stats montage; where the client story and testimonials sit; ingredient lore; the price staircase;
  the bonus stack and its curiosity bullets; scarcity; the close (option one and option two); the Q&A after the close.

### 5. Write the outline
- **Unique up front, modeled after.** Dan: *"It's really the beginning that we need to make unique and especially
  attention-getting. The later part... we can model more closely, except for things that clearly need to be
  different."* The first 2 to 3 minutes get a different opening line, different foods or objects, a different shock
  proof, a different villain and mechanism name, and different wording. Same category is fine (both winners open on
  foods; ours does too, with other foods). After that, same section order, proportions and machinery.
- Every section header carries the model's matching time in brackets, e.g. `[V Shred 7:38 to 17:10]`.
- Include: a claims table (each claim, the study, the institution or country, verified); a **truthful-version table**
  for every tactic we can't copy literally; Dan-fact slots; a rip-off check table (first line, shock proof, villain,
  foods, messenger, hero ingredient, theirs vs ours); a short "Decisions for Dan" list.
- **Dan's facts: ask, never invent.** Personal story, numbers, blood work, client stories. Missing = a marked blank.
  Use only what earns its place (memory `personal-facts-only-when-relevant`).
- **Check our own label against our villains.** Great Again T contains licorice extract, so licorice could not be a "bad
  food"; it uses zinc oxide, so V Shred's "cheap zinc oxide" argument would attack our own product; two tablets already
  hold 50 mg zinc, so TestoGreens' "double dose" tactic was a safety problem.
- Deliver as a Google Doc (`scripts/md2html.py` then Drive create_file as text/html, set anyone-with-link) plus the
  repo markdown, and list it in `Handoffs/README.md` OPEN.

### 5b. Contest-ready outline format (Dan, 2026-12-03)

Write the outline as **jobs, not sentences**, so the contest writers have to write the copy themselves.

1. **Port or new.** A port moves a proven script to a new product (most text locked, contest only the gaps). A new
   script contests nearly everything. Say which at the top.
2. **Group sections into 3 to 5 blocks** (for example Story and problem, Mechanism and proof, Product, Offer and
   close). Dan picks per block, and writers' styles can change only at block boundaries.
3. **Give every section a mode:**
   - `open`: the writers write it.
   - `slots`: fixed text with gaps, `[[OPEN: slot-id | job]]` (for example Eternal Burn AM's product copy with an open
     "why zero stimulants matters for greens buyers" beat).
   - `locked`: text that must stay word for word (product facts from the model, prices, the guarantee, the
     disclaimer). Write it once, with the forced changes from the model (product name, audience words) shown in bold
     in the review Doc so Dan approves only the changes.
4. **For each open section or slot write:** the Job (what the viewer must feel or believe by the end), the Facts
   allowed (studies, numbers, product details), Dan's exact lines in quotes, what it picks up from and hands off to,
   a length range (about 0.8x to 1.4x the model passage) and the model passage reference.
5. **Do not write speakable copy for open beats.** Only Dan's own lines go in quotes. Bad (Upsell 2, copied by both
   writers): "Deep sleep is when your body does its repair work. If you don't sleep like you used to, the night shift
   never clocks in." Good: "Job: show that bad sleep makes the problem worse at night. Facts: deep sleep is when the
   body repairs itself and burns the most fat. Hands off to: the greens clear what comes in while the belly leaks the
   old stuff back."
6. **No style instructions in the outline.** `/copy-contest` assigns each writer a style; the outline stays neutral.
7. **Self-check before Dan sees it:** the open sections' outline text is well under a third of their target spoken
   words, and no open bullet reads as a finished line. If it does, turn it back into a job.
8. **Deliver two things:** the Google Doc for Dan (each section with its block, mode, job, facts, quoted lines and
   locked text) and `sections.json` in the copy-contest format (`.claude/skills/copy-contest/SKILL.md`, "Outline
   format"), ready for `init_contest.py`.

### 6. Audit before Dan sees it
Go through the outline element by element against the transcripts: proven (say where) or a deviation (say which of the
four allowed reasons). Fix everything else. This audit is what Dan asked for on 2026-11-08 and it found 15 items.

### 7. The first 30 seconds
- Rules: `.claude/skills/_shared/HOOKS.md` (first sentence stops the scroll alone, payoff by second 5, open loop, blame
  a thing, stay true). Write three hooks per VSL; film all three as hook takes.
- **Panel 1, blind, first 30 seconds.** Put the winners' real openings (first ~100 words, with a line on what's on
  screen) unlabeled among ours; two independent agents judge them (a supplement copy chief, and the target viewer: when
  he'd leave, what he believes). Use it for similarity pairs and concrete leaks, **not as the verdict**: on 2026-11-08
  a general panel scored the proven winners 20 to 77 out of 100. Generic AI taste punishes exactly the things that
  convert (scare language, conspiracy shocks, "you need to know" stalls). Dan: "Don't use default Claude judgment,
  think like the guys running V Shred and TestoGreens."
- **Panel 2, operators, first 5 minutes.** Give two agents the winners' real first 5 minutes labeled as proven
  controls (with spend) and ours as challengers. One plays the winner's head of marketing, one the winner's lead
  copywriter; they judge by the controls' standards: would you split test it expecting it to beat your control, where
  do viewers leak, which lines would a control viewer recognize, and line edits using only our true facts. Iterate until
  both say the challenger beats or matches its control with no recognizable lines. Dan's bar: top 5% of VSL openings,
  better than the winners, not a rip-off, and a smooth transition into the marketing message.
- **The operators' first-5-minute playbook** (both winners do all of it): threat inside something he trusts; damage in
  manhood terms within about 20 seconds; an escalating shock ("wait till you hear this"); the threat is everywhere; a
  named hidden enemy; why his effort fails; not his fault; a big, simple promise (seconds a day, no prescription); an
  early "imagine"; open loops repeated; authority at about minute 3; a symptom list he recognizes; transformation with
  numbers; identity stakes (provider, father, "shell of the man").
- **What the operator panels taught on Great Again T (2026-11-08, four rounds):** never reveal the product format
  ("two tablets") or name or locate the hero ingredient in the first 5 minutes (neither winner does; a named root lets
  savvy viewers leave and search); the enemy needs a present-tense edge, not only a past one (V's "sprayed every single
  day... in the air you breathe"); a symptom block after the hook must pay off a promise ("what this is really costing
  you"), not rewind; never end minute 5 on a stall; check every six-word run against the transcripts (a quick n-gram
  script) because "modeling closely" drifts into copied signature lines; one reviewer's verdict is not the answer,
  so use at least two fresh, unanchored reviewers for the final call.
- **Panel mechanics learned 2026-11-09:** cut every excerpt (control and challengers) to the same minute mark, or the
  longer one gets marked down for "pace"; put two or three unlabeled challengers in one packet (drafts and the other AIs'
  entries) and shuffle the order per reviewer; when reviewers split, merge each one's top fix rather than picking a side.
  On Great Again T this took Script A from about 30% to about 45% top-5% odds; Codex's entry scored 2 to 3% against the
  control ("a reflective essay": hedges its own hook, no villain, no "not your fault").
- **What still separates top 10% from top 5%** is one shock image the viewer can't stop seeing (V Shred's frogs that grew
  ovaries). A number is not an image: turn the best true stat into a picture ("put seven normal guys at a table and feed
  them this; before lunch, one tests low"). Plant the "every man" fear (V: food, water, air; ours: the 1987 same-age
  decline) inside the first 30 seconds so the viewer who doesn't eat the hook food can't leave, and never offer a free
  fix without the reason it isn't enough.
- **The founder's story only claims what's true.** If the transformation also involved other things (Dan's included
  Zepbound, training and calorie tracking), the script must not let the product or the food swap take the credit.

### 8. Scripting (only after Dan approves the outline). SUPERSEDED 2026-11-10: write with `/dan-copywriting`; Dan writes the spine
- Match the model's proportions section by section (`scripts/sections.py --script <file>`). Dan reads about 165 words
  a minute; the winners read faster (V Shred ~206, TestoGreens ~187), so match time and section share, not raw words.
- His voice: plain, direct, his charged words kept (memory `claude-softens-strong-language`); the dan-voice method is
  `/dan-voice`. Swap blocks for sale versions (`[JANUARY VERSION: ...]`). Every bracketed note is for the edit, not read.
- Close each script with a section map table: our section, time, model section, deviation and reason.

### 9. Contest
Run contests with `/copy-contest` (two writers, two models, two styles, swapped every contest) from the step 5b
outline. The older one-brief-per-AI contest (`Handoffs/great-again-t-20261105/contest/`) is history.

## Files
- `scripts/transcribe.py`: Whisper transcription (render-queue aware), with the audio download commands in its header.
- `scripts/sections.py`: words per section for the model and for our script.
- `scripts/md2html.py`: markdown to HTML for a Google Doc upload.
- `scripts/copycheck.py`: lists every 6+ word run our script shares with a model transcript, with its minute; rewrite
  runs of 8+ words, and keep the first 5 minutes at zero.
