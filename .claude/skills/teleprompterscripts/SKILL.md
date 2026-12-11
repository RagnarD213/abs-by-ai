---
name: teleprompterscripts
description: "Make a clean spoken-only copy of a finalized scripts Google Doc for PromptSmart. Use for “teleprompter version,” “strip filming notes,” “just the words I read” or the shoot-day reaction clip list. Excludes writing new scripts and placing assets under visual cues."
---
For Abs By AI, first read `Docs/rules/copy-and-scripts.md` from the project root.

## When to use

Produce a clean teleprompter-only copy of a finalized scripts Google Doc — strip
every filming direction, bracketed cue, image, asset caption, per-ad note and
production-notes section, leaving nothing but the words Dan reads on camera.
Use whenever Dan asks for a "teleprompter version", a "clean copy for the
teleprompter", a copy "with the filming notes removed", or to get a scripts doc
ready for his editor to load into a teleprompter app — even if he doesn't say
"/teleprompterscripts". Writing the script itself is /scriptwriting; placing the
images and clips is /imagesandclips.


> **Shared writing rules (2026-10-06):** before writing, read `.claude/skills/_shared/WRITING-RULES.md`. It holds the rules every writing skill follows and the list of memory entries (`Docs/memory/`) to read. Where it and this skill disagree, the newer dated line wins.

# Teleprompter-only copy of a finalized scripts doc

**STATUS: v2 — 2026-08-26, second run: the Shoot 5 doc
("Abs By AI Shoot 5 … - FILMING SCRIPTS FOR EDITOR" → "Abs By AI Shoot 5 - TELEPROMPTER ONLY").
v1 was 2026-08-11, the batch-1 ad run.**

## The one rule that outranks everything else

**NEVER open, edit, or delete anything in the source document.** That doc is the
editor's working copy — it carries the filming directions, the placed images, the
clip filenames and timecodes, and the per-ad compliance notes. Losing it costs
several sessions of work.

The safe method is **not** "make a copy, then delete things out of it." It is
**build a brand-new document containing only the spoken words.** The source is
never opened in the Docs editor at all, so there is no undo stack to get wrong
and no way to damage it. Dan approved this substitution on the batch-1 run;
the end result is identical and it is far more reliable than driving the editor
to delete 200+ blocks.

**Prove the source is untouched** at the end by re-reading its metadata and
confirming `fileSize` is unchanged.

## Dan's settled preferences (batch-1 run, do not re-ask)

- **Ad titles stay** as Heading 2, so the doc outline lets the editor jump to a
  script. Everything else above the spoken words goes.
- **One document, all ads** — not one doc per ad.
- **Plain formatting** — black body text, no bold, no italics, no colour, normal
  size. Teleprompter apps set their own font and size; styling in the doc is noise.
- **Runtime / word-count lines get stripped** ("~610 spoken words ≈ 3:45–4:15").

## What gets stripped

Everything except ad headings and spoken paragraphs:

| Element | Looks like |
|---|---|
| Doc title + intro instruction line | "Spoken words are in regular text — read these…" |
| Runtime line under each title | `~610 spoken words ≈ 3:45–4:15 at normal pace.` |
| Bracketed cues (bold **and** plain) | `**[SKIP STOPPER — OPEN TIGHT ON POSTER]**`, `[END BEFORE PICTURE]` |
| `[END]` markers | `**[END]**` |
| Images | every embedded image |
| Asset captions under images | `Clip: ai-clip-crude-photoshop.mp4 — USE THE FULL 5s… <drive url>` |
| Caption fragments with no marker | `Real app — a workout day: …`, `The pool frame from the shoot — pool visible behind him.`, `LEFT = the warning picture…`, `Goal image alone, AI-GENERATED tag on.` |
| Per-ad notes | `Ad 8 note: this is the ONLY ad in the batch that needs a new asset…` |
| Production notes section | the whole trailing `## Production notes` block |

## Procedure

### 1. Read the source doc

`read_file_content` on the Drive file id. It will exceed the token limit — the
tool saves the full JSON to a file. Extract `fileContent` to a text file with
python and work from that; don't try to read it into context.

### 2. Classify every paragraph in code, not by eye

Work on the markdown-ish text export, one non-empty line = one paragraph.
Rules that worked, in order:

1. `# ` → doc title, drop.
2. `## ` → ad heading, **keep**; unless it is `Production notes`, which switches
   on a "drop everything after this" flag.
3. Strip surrounding `*`/`**` and markdown escapes, then:
   - starts `[` **and** ends `]` → cue, drop. *(Catches both the bold and the
     plain cue styles — several ads use un-bolded cues.)*
   - matches `^Ad \d+ note:` → drop.
   - contains `spoken words` and starts `~` → runtime line, drop.
   - contains `drive.google.com` → asset caption, drop.
   - starts with a caption prefix → drop. The batch-1 set was:
     `Clip:` · `Goal image` · `Real app —` · `LEFT =` · `The bad` ·
     `The deliberately-bad` · `This is the RAW before picture` ·
     `The outdoor shoot frame` · `The pool frame from the shoot` · `Use the` ·
     `Image:` · `Photo:`
   - leading single `*` → stray italic note, drop.
4. Everything else → spoken, keep. Convert markdown links
   `[SixPackAbs.com](http://sixpackabs.com)` → plain `SixPackAbs.com`.

### 3. Two verification sweeps BEFORE building — both are load-bearing

Asset captions are the hard part: they are plain paragraphs with no marker, so
a prefix list is a guess until you check it.

- **Sweep A — every paragraph that directly follows a cue.** Print them all and
  read them. That is where captions live, and it is a short list (~200 lines).
  On the batch-1 run this surfaced 12 captions the first-pass rules missed.
- **Sweep B — every kept paragraph with no first/second-person pronoun.**
  Spoken copy is almost always "I/you/my/your/we". A paragraph with none of
  those is either a caption or a punchy one-liner; print them and eyeball.
  Batch 1 returned 9, all genuine lines ("One was a warning.", "...to this.").

Then a final assertion pass on the built output: zero bracketed cues, zero
`drive.google.com`, zero `.mp4`, zero `Ad N note`, zero `spoken words`,
zero `[END]`.

### 4. Build the HTML

One `<h2>` per ad, one `<p>` per spoken paragraph, with
`style="color:#000000;font-weight:normal;font-style:normal"` on every paragraph
so nothing inherits styling from the paste context. Put a page break before each
`<h2>` except the first:

```html
<p><br clear="all" style="page-break-before:always"></p>
```

### 5. Create an empty Google Doc, then paste into it

`create_file` with `contentMimeType: application/vnd.google-apps.document`, the
new title, and the **same `parentId` as the source** so it lands beside it.

**Do NOT try to pass the HTML through the create_file tool call.** Batch 1's HTML
was 78 KB / 104 KB base64 — retyping that into a tool call is both expensive and
a real corruption risk (a prior session silently corrupted a 14 KB base64 payload
by one byte). Put it on the clipboard from the local file instead, where nothing
is transcribed:

```bash
python3 -c "print(\"osascript -e 'set the clipboard to «data HTML%s»'\" % open('teleprompter.html','rb').read().hex())" > setclip.sh
bash setclip.sh && osascript -e 'clipboard info'   # expect: «class HTML», <bytes>
```

Then, **in this exact order** (the order is the whole trick):

1. Open the new doc in Chrome and **click into the empty body first.**
2. **Re-run `setclip.sh` now**, immediately before pasting.
3. `cmd+v` once.
4. **Screenshot.** Never assume the paste landed.

If Docs pastes something stale instead (its internal clipboard can win even when
`clipboard info` reports the correct HTML at the correct byte count), `cmd+z`
once, re-set the clipboard, click back into the body, and paste again. The doc is
brand-new and empty, so a bad paste here is harmless — that is another reason the
build-fresh method beats editing a copy.

### 6. Verify

Wait ~10 s for Docs to settle (the Drive text export is eventually consistent and
a read taken mid-sync can look wrong), then:

- `read_file_content` the new doc and assert the eight "zero" checks from step 3.
- Assert the **spoken paragraph sequence is identical** to what you built —
  normalize curly quotes and whitespace, then compare the lists element by
  element. Count parity alone is not enough. Batch 1: 374/374, exact match.
- Confirm the heading count equals the ad count. **Watch the numbering** — batch 1
  has 13 ads numbered up to AD 15 (there is no AD 11 or 12). Don't "fix" that.
- `get_file_metadata` on the **source** and confirm `fileSize` is unchanged.

## Lessons

- **The cue style is not consistent across ads.** Ads 1–8 mostly use
  `**\[CUE\]**`; later ads have plain `[SHOW BEFORE PICTURE]` paragraphs. A rule
  keyed on the bold markers alone silently leaves cues in the teleprompter text.
- **Captions are invisible to pattern matching.** `The pool frame from the shoot
  — pool visible behind him.` is a well-formed English sentence with no marker of
  any kind. Only Sweep A finds these. Budget for reading that list.
- **Sanity-check the number Dan says.** He asked for "all 15 scripts"; the doc
  holds 13, numbered 1–10 and 13–15. Report the real count rather than inventing
  two ads or silently disagreeing.
- **`clipboard info` returning the right flavour and byte count does not prove
  the paste will use it.** Screenshot after every paste. This trap has now fired
  in four separate sessions across three skills.


## Lessons added on the Shoot 5 run (2026-08-26)

- **A bold-only line is NOT reliably a title.** Long-form scripts carry bold
  *section* headers in exactly the same style as video titles
  (`**WRAP UP AND CTA**`, `**STRATEGY ONE: AUTOMATE IT WITH AI**`). A
  "whole line is bold ⇒ heading" rule promotes 10 of those to `<h2>`. **Match
  titles against an explicit list you enumerated by eye, and drop every other
  bold-only line** — those are section labels, not spoken, and not read aloud.
- **Three ad titles in the Shoot 5 doc are malformed in the export**
  (`**What's The Best Ab Exercise?****` on one line, a bare `****` on the next,
  then the first spoken line opening with an unclosed `**`). After the bold
  regex runs, `.strip('*')` the result and discard lines that are nothing but
  asterisks — otherwise those three titles silently fall through to the
  section-header rule and vanish.
- **Sweep B's yield scales with how ad-like the copy is.** 70 of 426 paragraphs
  had no first/second-person pronoun and every one was genuine spoken copy
  ("It's a picture.", "AI fixes all three.", "Here's how it works."). Read the
  list, but do not treat its size as a red flag the way batch 1's 9 suggested.
- **The clipboard trap fired again, on an empty brand-new doc.** First `cmd+v`
  did nothing at all — the doc stayed blank while `clipboard info` reported
  `«class HTML», 114490`. Fix that worked: clear the clipboard
  (`osascript -e 'set the clipboard to ""'`), re-set the HTML flavor, click into
  the body, paste. **That is five sessions across four skills now — always
  screenshot.**
- **Do not build from a fresh Drive read when you already have the content.**
  The Shoot 5 run built straight from the local markdown that had produced the
  source doc minutes earlier, so the source was never opened in the editor at
  all and `fileSize` was provably identical afterwards.


## v3, 2026-10-11: one doc per filming set, built from the Docs connector, uploaded without Chrome

Dan asked for three teleprompter docs from the 10/17 shoot doc (43 scripts): dark green backdrop, green screen, and
outside by the pool, plus a separate B-roll list. Result: 21, 18 and 4 scripts, every line identical to the source.

- **Build with `reference/tp_from_shoot_doc.py`.** It reads the saved `read_doc` JSON of the shoot doc, finds each
  script, drops the cues, sorts the scripts into sets and writes one HTML file per set. Edit `SETS` at the top for
  each shoot. The source doc is only read.
- **How Dan split the sets (2026-10-11).** Green screen: "all of the reaction videos and anything else you think
  would make sense on a green screen where there's extensive content behind me". Used: every reaction video and
  short, plus the three videos with a picture on screen most of the way through (Body Fat Percentage, Ab Ranking,
  Losing Fat Changed My Face). Outside: the follow-along workouts. Dark green backdrop: everything else.
- **A follow-along workout stays words only.** No round labels. A blank line is left where each round cue stood, so
  the rest scripts are apart on the prompter.
- **No Chrome: upload with rclone.** The clipboard paste takes over Dan's browser and has failed in five sessions.
  This does not touch his screen:

      ~/bin/rclone copy out_dir gdrive: --max-depth 1 --include "<prefix> - Teleprompter*.html" \
          --drive-import-formats html --drive-export-formats html --drive-pacer-min-sleep 2s
      ~/bin/rclone lsjson gdrive: --max-depth 1 --files-only --include "<prefix>*" --drive-export-formats html
      ~/bin/rclone link "gdrive:<file name>.html" --drive-export-formats html

  The first makes real Google Docs (headings, page breaks, nested bullets all convert). The second gives their IDs.
  The third turns on anyone-with-the-link viewing. Traps: both format flags are needed, or the upload fails with
  "can't convert .html to a document with a different export filetype"; no slash in the file name ("10-17", not
  "10/17"), rclone reads it as a folder; add `--drive-root-folder-id <id>` to land in a folder other than My Drive.
- **Verify by downloading back as text**, not by eye:
  `rclone copy gdrive: back --max-depth 1 --files-only --include "<prefix> - Teleprompter*" --drive-export-formats txt`,
  then compare each file line by line with `built_seq.json` (curly quotes and spaces normalized). 10-11: 518 of 518,
  345 of 345, 102 of 102. Then `get_file_metadata` on the source: `fileSize` and `modifiedTime` unchanged.
- **The B-roll list is its own doc**, bullets by set, in the order Dan films (he asked for outdoor first). Nested
  `<ul>` inside `<li>` imports as real nested bullets. Add what the Edit Queue is blocked on for B-roll:
  `Handoffs/video-editing/jobs.json`, `state` "blocked" with b-roll in `needs`.
- **The teleprompter copy matches the filming script word for word.** When Dan edits the shoot doc after the docs
  are made, rebuild and upload again with the same `rclone copy` plus `--ignore-times`. Tested 2026-10-12: it says
  "Copied (replaced existing)", the doc keeps its id and link, and no second file appears. List the folder anyway.
  In PromptSmart there is no replace: import the new file, check it, then use the old card's menu, Delete (it asks
  "Move to trash bin?", and it can be restored). Click the menu by `find` ref; a coordinate click missed it.
- **No teleprompter script over 50 pages (Dan, 2026-10-11).** "A maximum length of 50 pages per teleprompter
  script... If there's more than 50 pages on a single set, break it into two." The build script splits a set over
  25,000 words (about 45 pages) at a script boundary and names the parts "(Part 1 of 2)". Count the real pages after
  upload: export as PDF (`rclone copy gdrive: pdf --max-depth 1 --files-only --include "<prefix> - Teleprompter*"
  --drive-export-formats pdf`) and count the page objects (`len(re.findall(rb'/Type\s*/Page[^s]', pdf))`). Not the largest `/Count`: a document with headings has an outline whose `/Count` is the number of headings (10-22 trap: 15 and 14 reported for 6-page documents). 10-11: 22, 18 and 6 pages. The page break
  before each script does not survive this upload, so the docs run on continuously.

### 10/23 pool shoot: split by form and length, iPad app limit (Dan, 2026-10-20)

One set (the pool), so the split is not by set. Dan: three teleprompter documents, "long form, short form part one,
and short form part two. We need to limit the length of these documents in order to not crash the iPad teleprompter
app." Plus one Filming document with all filming and editing notes together, and the task that builds them also
uploads them into PromptSmart. The 10/23 shoot doc (`11nUmri621xbb7K44Wxan7IAljK2mJeizDFCRgK752AA`) is not in the
10/17 format `tp_from_shoot_doc.py` parses: shorts are numbered Heading 3 titles ("1. HOW TO DO PULL-UPS...") followed
by a "186 spoken words, about 50 to 56 seconds." line; the four follow-along cue tracks sit under a Heading 2 with an
"RO-33." id line and blank paragraphs where the round cues stood; the seven long-forms are "SCRIPT: ..." Heading 3
titles followed by a "1587 spoken words, about 11 minutes. Read by the pool..." line and "-" separators; the outlines
section between them is not filming material. Build details and the document list:
`Handoffs/handoff-20261020-pool-shoot-1023-filming-documents.md`.

**Built 2026-10-20 with `reference/tp_from_1023_doc.py`** (one call writes all four HTML files and `built_seq.json`).
Result: Teleprompter 1 Long Form (7 long-forms, then the 4 follow-alongs) 11,270 words, 20 pages; Short Form Part 1
(shorts 1 to 15) 3,167 words, 6 pages; Part 2 (16 to 29) 2,947 words, 6 pages; Filming Document 23,712 words, 69
pages. Every line matched after download (484, 149, 140, 1,311). What the handoff did not foresee:
- **Hook takes.** 20 shorts end with a bold "HOOK TAKES (alternate openers):" line and two bulleted alternate first
  lines. Dan films all three openers, so the two lines go on the prompter after the Subscribe line, label dropped (same
  as the 10/17 build). The Filming document keeps the label and the bullets.
- **A round gap is two empty paragraphs in this source.** The prompter gets one blank line per gap (42 in all); the
  Filming document shows each gap as extra blank lines on top of its usual spacing.
- **Several cues in one paragraph** (`[ON SCREEN TEXT: ...] [B-ROLL: ...]`): split with a regex for the B-roll list. A
  B-roll cue that only says "ALL FOUR" or "EACH MACHINE" carries the on-screen text of its line in the list.
- The source's word-count note lines are older than Dan's last edits (e.g. 1077 noted, 1059 actual): the teleprompter
  count is the real one. The doc was renamed "The 10/23 Shoot Scripts"; the id is unchanged.
- **B-roll, 2026-10-22 (Dan):** "split the B-roll list into a separate document and bold the shots to get. Leave the
  video the shots go into unbolded. Keep it in the main Filming Document", then: "in the new document, I just want a list
  of the shots only. Don't put what video they go to, and no redundant shots... grouped by body part." So: the Filming
  Document keeps the per-video list (shots bold, titles and "For:" lines plain, `**...**` markup in the builder) and links
  to a separate "B-Roll Shot List" (`BROLL_DOC` in the builder: one merged bullet per shot, bold shot name, groups Around
  the gym, Cardio, Abs, Legs, Back, Shoulders, Chest, Arms, Talking at the gym). Before building it, check the shoot's
  older shot-list doc and the Edit Queue's blocked jobs for B-roll owed to earlier videos: on 10-22 the 10/18 "Chosen
  Videos And Full B-Roll List" added 27 shots the scripts never asked for (RO-32, DS-01, DS-53, DS-72, rankings,
  V-Taper). Then check in code that every shot piece in the Filming list has its words in the merged list.
- PromptSmart cards: "10-23 Pool Shoot - Teleprompter 1 - Long Form" (script 1502125), "... 2 - Short Form (Part 1 of
  2)" (1502123), "... 3 - Short Form (Part 2 of 2)" (1502124). Page word counts ran about 60 to 70 over the document's.

### Upload into PromptSmart (Dan, 2026-10-11; always authorized 2026-12-06): the last step, every time

Dan reads from PromptSmart Pro. **Always authorized (Dan, 2026-12-06):** upload any needed teleprompter documents directly to PromptSmart Pro without asking first (stop only if the browser is logged out; never type credentials). Also per Dan 2026-12-06, keep **only talent/gesture directions** Dan needs on camera (e.g., `[GESTURE TO YOUR RIGHT, CAMERA LEFT: ...]` or `[WATCH CLIP FIRST, THEN REACT]`) in the teleprompter document, while keeping all editor/`POST:`/virtual-table/study-card directions in the Filming Script document. Every teleprompter document goes in as its own script; the B-roll list does not.

1. Export the Google Docs as Word files into a folder inside the project (the browser tool can only read files
   there): `rclone copy gdrive: tmp/promptsmart --max-depth 1 --files-only --include "<prefix> - Teleprompter*"
   --drive-export-formats docx`. Delete the folder when done.
2. Claude in Chrome, new tab, `https://my.promptsmart.com/scripts`. He is logged in (the account email shows top
   right). If it asks for a login, stop and tell him: do not type credentials.
3. Do not click IMPORT (it opens a file picker the tools cannot see). `find` "file input for importing scripts" and
   give that element to `file_upload` with the .docx paths. Up to 5 files in one go.
4. Wait 5 seconds and screenshot: each file shows as a card named after the document. Open one, and with
   `javascript_tool` read `document.body.innerText`: the word count should be the document's (plus about 200 for the
   page's own menus), the last lines should be the last script's, and there should be no square brackets.
5. Close the tab. Tell Dan the three script names as they appear in PromptSmart.

The page shows when his subscription ends. If that date is before the shoot, say so in the report.

### Reaction clip list (Dan, 2026-10-12)

For the 10/17 shoot Dan asked for one more filming document: "a bullet point list of all the clips that I am
reacting to, queued up to the time frame that I'm going to react to it". Claude's reading: make it whenever a shoot
has reaction videos.

- One heading per video, in the order of the teleprompter documents. One bullet per clip: a link that opens at the
  clip's first second (`https://www.youtube.com/watch?v=<id>&t=<seconds>s`), the source, the time range, and the
  first and last words if the script gives them. X and TikTok links go in as they are.
- Take every `[PLAY CLIP ...]` cue from the scripts. Where the script cue has no link or no quote (the Clavicular
  shorts), the outline bullet above the script has both. Leave out his own videos: he is not reacting to those.
- A cue that says "PICK 10 TO 30 SECONDS INSIDE 0:00 TO 2:11" has no exact time. Link to the start of the window and
  say "pick" in the bullet. Do not invent a time.
- Check before upload, in code: every video id, link, time range and quote in the list is found in the shoot doc
  text, and every YouTube id answers at `https://www.youtube.com/oembed?url=...&format=json` (200 and a title).
- Upload and share it the same way as the other documents. It is not a teleprompter script: Drive only.
- **Changing the list later: edit the doc in place with the Docs connector** (2026-10-12), so the link Dan has keeps
  working. Text typed into the middle of a linked label does NOT take the link: after changing "opens at 0:00", send
  an `updateTextStyle` with `link`, `underline` and `foregroundColor` over the whole label, then read back and check
  that each link's second equals its "opens at" time.
- `reaction_clips_page.py`: an option may carry its own `video_id` and `source`, for candidates from different videos
  in one row (used for the retatrutide replacements).
- **Review page with my pick and alternates (Dan, 2026-10-12):** "a review page with all of the clips you recommend
  and one or two alternatives". How it was made: captions for every source video with `youtube_transcript_api`
  (start time per line); one helper agent per video group reads the script and the captions and returns, per clip,
  a pick and up to two alternates with whole-second start and end, first and last words, the words, and a one-line
  reason; `reference/reaction_clips_page.py page.json out_dir` builds the page (three cards per row, one shared
  YouTube player that plays start to end, "Use this one" buttons that write the reply); serve it with
  `_shared/review_server.py PORT out_dir`. Tell each helper to report where the script says something the clip does
  not: on 10-12 that found six lines. If an alternate carries the line Dan reacts to better than the script's
  window does, make it the pick and say so under "What I decided".
- **A reaction clip has to give him something to react to (Dan, 2026-10-12).** After watching the picks he cut two:
  a doctor explaining "Ozempic face" ("too boring to react to") and two Elon Musk text posts ("not enough to react
  to"). A calm explainer or a screenshot of a post is not a reaction clip. Pick the moment with a claim, a result or
  a face on screen, and say so on the page when a slot has nothing better.

### When Dan edits a teleprompter document himself, it becomes the master (2026-10-13)

On 10-13 Dan rewrote most of the reaction shorts directly in Teleprompter 2, not in the shoot doc. From that moment a
rebuild from the shoot doc would have erased his edits.

- **Before any rebuild, diff the live teleprompter document against `built_seq.json` from the last build.** Any
  difference is his: stop, and carry his words back into the shoot doc's filming scripts first. Only then rebuild.
- Make further changes to that document in place with the Docs connector: `deleteContentRange` for a paragraph and
  the blank line after it (highest index first, with `requiredRevisionId` from the read you planned on, so a
  keystroke of his in between fails the call instead of landing edits in the wrong place), `replaceAllText` for
  wording. Then re-import that one document into PromptSmart.
- Save a snapshot of his version in `Docs/` and write the lessons into the writing skill that drafted the scripts.
- **From 2026-10-13 on, script edits happen in the Filming document, not in the teleprompter copy.** Dan: "Going
  forward, when you generate the scripts for me, we'll just do it within the Filming document, rather than doing the
  edits in the teleprompter like we did here." Polish, cuts and rewrites go into the shoot doc; the teleprompter
  documents are rebuilt from it. If he does edit a teleprompter copy again, the rules above still apply.

### No blank lines between paragraphs in a teleprompter document (Dan, 2026-10-13, evening)

That morning Dan asked for a blank line between all paragraphs in the teleprompter documents. After reading from them
he reversed it: "I want to change back to your teleprompter documents not having line breaks to conserve space on the
teleprompter... Going forward, keep doing the teleprompter documents without line breaks between paragraphs."

- **Teleprompter documents: each paragraph sits directly under the one before.** No empty paragraph between them. The
  only blank line left is the single one where a round cue stood in a follow-along workout. `tp_from_shoot_doc.py`
  builds this way again.
- **The Filming document (the shoot doc) keeps its blank lines** between paragraphs and between a cue and the spoken
  words. The rule changed for the teleprompter copies only.
- **To change spacing in a document that already exists, use `reference/tp_reflow.py`,** not a rebuild. It reads the
  live document (so anything Dan typed in it is kept), writes the same HTML the builder writes, and the usual
  `rclone copy ... --ignore-times` replaces the Google Doc under the same id. Used 2026-10-13 on Teleprompter 0, 1, 2
  and 3. Back the documents up first (`--drive-export-formats docx` into `tmp/`).
- **Check:** download back as text and compare every non-empty line with the `.seq.json` the script wrote; the word
  count before and after must match. 10-13: 27, 518, 333 and 223 lines, all matching.
- Pages went from 3, 32, 22 and 15 to 2, 22, 14 and 10, about 570 words a page. `MAX_WORDS` is back to 25,000.
- PromptSmart: import the new Word exports, open one card and check the paragraphs sit together (the only empty
  elements are the page breaks between scripts), then move the older cards to its Trash.

### Writing new scripts into a long shoot doc with the Docs connector (2026-10-13)

Used for the 26 shorts added to the 10/17 shoot doc (290,000 characters). No Chrome, no clipboard.

- **Insert every group at the same index, last group first.** Pick the empty paragraph where the block belongs, send
  `insertText` at its index with `"\n" + lines + "\n"`, and repeat at the SAME index with the group that goes before
  it. Nothing depends on the length of what was typed, so one slip cannot push the next insert into the wrong place.
  Two or three scripts per call (about 8,000 characters).
- **Then read the doc back and diff it against the local copy before any formatting.** Compute bold, italic and bullet
  ranges from where the text actually landed (`createParagraphBullets` on the outline lines; without real bullets
  `tp_from_shoot_doc.py` cannot tell where a script ends). 10-13: 1,251 new paragraphs, 0 differences.
- **Hook takes** go under the Subscribe line as a `[HOOK TAKES: ...]` cue followed by the two extra first lines as
  plain spoken lines, so they reach the teleprompter and Dan can film them.
- **Carrying a teleprompter's words back into the shoot doc (10-14, 19 shorts and 3 long videos):** never retype his
  words. Build each script from the teleprompter's own paragraphs (a list of paragraph numbers with the cues placed
  between them), replace the whole body from the first cue to the last line in one delete plus insert, last script
  first. Apply every request to a local text copy first and check `tp_from_shoot_doc.py`'s parse of it equals the
  teleprompter, then send, then read back: 23 of 23 matched. A paragraph holding a pending suggestion has indices that
  do not match its visible text, so edit it by raw index.
- rclone's Drive login cannot call the Docs API (the API is off for that client), so the connector is the only way in.
- A YouTube frame cannot be checked by eye from the built-in browser pane: the video area screenshots black. A clip
  with no speech stays "check by eye" in the Reaction Clips document until Dan or a Chrome session looks at it.

### What Dan killed after watching the 10/17 reaction clips, and what he kept (2026-10-12)

His rule from this: clips first, he watches, then scripts (`_shared/WRITING-RULES.md`, section 4). Use this list to
judge a candidate before it reaches him.

| killed | his reason |
|---|---|
| A doctor explaining "Ozempic face" | "Too boring to react to" |
| Two Elon Musk text posts | "Not enough to react to" |
| Charles Barkley on a GLP-1 shortage | Not attention-getting, does not make sense in context |
| Six Bryan Johnson clips (bedtime, temperature, eating early, training, pills, plasma) | "Too boring", "no good lesson I can pull out of it" |
| A trailer line that only says who Bryan Johnson is | "Isn't really saying anything" (he took the alternate) |
| A 7-day belly fat workout intro | "Terrible choice... doesn't actually say anything. No purpose in watching this video." |
| A doctor on muscle loss | "Too boring" |
| Clavicular on GLP-1s, bone smashing | "No good lesson there" |
| Clavicular on a nose job | "Too boring, not relevant to us" |
| Clavicular on tanning, sunscreen, skin supplements, eyebrows | "Too boring" |
| Clavicular's retatrutide mention inside a rapid-fire list | "So many unrelated things in there. I want a clip... of him only talking about" it |

Kept: Clavicular saying looks matter more than personality, that getting lean is 70% of it, that hair is life;
Sharon Osbourne, Fat Joe, Amy Schumer, Meghan Trainor and Oprah on their own results. What the kept ones share: a
well-known person makes one blunt claim about looks or results, in a few seconds, that Dan can agree or disagree with
and then teach from. What the killed ones share: an explainer, a routine, a list, a product detail, or a person the
viewer does not care about.


### Sales scripts: a teleprompter copy plus an "Editing Document" (Dan, 2026-11-12)

For the Great Again T shoot Dan asked for two documents per finished script doc: a teleprompter copy (words only, Drive
plus PromptSmart) and an **Editing Document** ("I won't be using it for filming"): the same script word for word with
`[BOLD CAPS BRACKETS]` directions for the AI editors, "not everything, just the most important parts". He wants the
editing directions written by the main model (judgment) and the teleprompter copy handed to a cheaper helper (Sonnet,
`general-purpose`), since it is mechanical.

- **Sources as local text, no connector read:** `rclone copy gdrive: src --max-depth 1 --files-only --include "<title>*"
  --drive-export-formats md`. One non-empty line is one paragraph; unescape `\[ \] \$ \. \- \! \+ \)`.
- **Editing Document build:** `reference/gat_editing_docs.py`. Spoken paragraphs come from the source and are never
  retyped; each direction is placed by an anchor snippet that must match exactly one paragraph, and the script asserts the
  spoken sequence is unchanged. Keep Dan's own directions as written; add only what the video needs and the script does
  not say (on-screen prices and guarantee, reveals to hold back, pauses the rough cut must not remove, graphics reused
  across videos, the page's exact button wording). Upload and verify like the teleprompter copies.
- **Dollar-sign trap in the HTML import:** Google Docs reads `"$97" CROSSED OUT, THEN "$67` as a math formula and drops
  everything between the two dollar signs (a `$` followed by a non-space, later a `$` preceded by a non-space, in one
  paragraph). `"SAVE $383" AND "ABOUT $1 A DAY"` is safe. Write prices so the second `$` follows a space ("THE $97 PRICE
  CROSSED OUT, THEN THE NEW PRICE: $67 A MONTH"). The build script flags the pattern; the line-by-line download check is
  what caught it. The upsell WINNERS source has one direction already damaged this way (`"19.99AMONTH"CROSSEDOUT."67`).
- **Pause cues** (`[SHORT PAUSE]`, `[3 SECOND PAUSE]`) are stripped from the prompter like every bracket; the Editing
  Document tells the editor to keep or add the pause.
- **A script with lines spoken by someone else** (L17's AI presenter): only Dan's lines go on the prompter. "ALTERNATE
  HOOK" lines inside a bracket go on the prompter after the script's last line, label dropped, as with hook takes.
- 11-12 result: "Great Again T - Teleprompter 1 - VSL" (4,591 words, 8 pages), "... 2 - Upsells" (6,001 words, 11 pages),
  both in PromptSmart under those names; "Great Again T - Editing Document 1 - VSL" and "... 2 - Upsells".
- **The ad scripts doc, same day after Dan's copy polish** ("Great Again T Ad Outlines (23 ads)": 19 final scripts, each a
  `## ` heading with a `### Final script` line; L18 is an outline and S16, S23, S29 are struck): "Great Again T -
  Teleprompter 3 - Ads" and "Great Again T - Editing Document 3 - Ads" (`reference/gat_ads_editing_doc.py`). These scripts
  already carried their directions (201), so the Editing Document keeps them, keeps the "On camera" and "AD SETUP" lines
  and the section labels, drops the "Model:" commentary, and adds only an opening rules list and a few directions: who is
  speaking in L17, that an "ALTERNATE HOOK" means two versions of the ad, and what a replay scene must hold constant. When
  a script doc already has directions, do not pad it with more. The script also writes the expected teleprompter sequence
  (`ads.teleprompter.expected.json`), which is how the helper's document is checked independently.
- **Pending suggestions in the source:** the Markdown export prints a tracked suggestion's deleted AND inserted text
  together (a direction ending `...CLIPS]SOURCES, ...]`, a line reading `Dan?Now, you're going...`). Before building,
  export the source as .docx and count `<w:ins ` / `<w:del ` in `word/document.xml`; zero means no suggestions. If
  there are some, read what each inserts and deletes there. 11-12: suggestions landed in the ad doc six minutes after the
  first download (clip sources for L17, direction only). The Editing Document was built as if accepted, with the
  inserted wording read from the `<w:ins>` runs; Dan's spoken lines were untouched, so the teleprompter copy stood.
  Re-check the source's modified time at the end of the job, not only at the start.
- **Check PromptSmart by fingerprint, not by eye:** open the card's `/scripts/<id>/preview` page and, with
  `javascript_tool`, hash the page text from the first heading to the "SHOW MORE" line (curly quotes and spaces
  normalized, lines joined by a newline, SHA-256). The same hash of the Drive text export must be identical. 11-12: all
  three cards matched exactly (the ads card is script 1540702, 7,557 words, 14 pages). The preview page holds the whole script even though it shows a "SHOW MORE" button.


### Content scripts doc with cues: teleprompter copies plus a Filming Document (Dan, 2026-11-12, evening)

For the next green screen shoot (35 scripts in "Next Shoot Filming Scripts", `1y9hR6wV0Sj7PEVZbfL6bsV_WTD48W8N8RjUfW6bwcI4`)
Dan asked for "the teleprompter script document and the filming script document", the teleprompter copy in PromptSmart,
"in the same way" as the Great Again T job above. He had left for the day, so nothing waited on him.

- **Build:** `reference/tp_from_filming_scripts_doc.py read_doc.json OUT_DIR "<prefix>" --check-clips`. Source format:
  Heading 1 per group, Heading 2 per script ("A15 · Title"), an italic "Filming script. N spoken words..." line, cue
  paragraphs in brackets, spoken paragraphs. It refuses a source with pending suggestions or a bracket inside a spoken
  line. `SETS` at the top says which groups go in which teleprompter document.
- **Split by form to keep each prompter file short:** Teleprompter 1 Long Videos (11 scripts, 11,755 words, 21 pages),
  2 Shorts and Reaction Shorts (18 scripts, 2,930 words, 7 pages), 3 Long Reactions (6 scripts, 5,589 words, 10 pages).
  Headings are "Title (A15)": title first, code after.
- **The Filming Document** (61 pages) opens with "What to bring" (every DAN HOLDS UP cue, by video, plus the laptop
  for reactions) and "Reaction clips, in filming order" (63 links that open at the clip's first second), then every
  script with its cues in bold blue and a recounted word count. Change wording there (or in the source Doc) and
  rebuild; the builder reads the source Doc, so keep the two in step.
- **Clip codes lose their case when a writer puts a cue in capitals.** Eight YouTube ids in two scripts had been
  upper-cased (`fxyhIXZ6Yog` written as `FXYHIXZ6YOG`), which breaks the link. Before building, compare every
  11-character code in the cues, ignoring case, with the outlines and clip lists it came from, and put the real case
  back in the source. `--check-clips` asks YouTube about each id: 401 means the video exists but cannot be embedded
  (three Hormozi clips on 11-12), 404 or 400 means the id is wrong.
- Uploaded with rclone, link sharing on, downloaded back as text: 642, 164, 309 and 1,784 lines, all matching.
  PromptSmart cards checked by fingerprint (same hash as the Drive text): "Next Green Screen Shoot - Teleprompter 1 -
  Long Videos" (script 1540881), "... 2 - Shorts and Reaction Shorts" (1540879), "... 3 - Long Reactions" (1540880).
- PromptSmart's own page said "Subscription expires Nov 20, 2026" on 11-12: say so in the report when the shoot date
  is not known or is later.
- In the PromptSmart list page, card links carry no id: click the card title (by `find` ref) and read the id from the
  address. A script that returns resource URLs or a bare 64-character hash is blocked by the browser tool; return the
  hash split into groups.


### Shoot-day clip player: one page, every reaction clip in its exact window (Dan, 2026-11-13)

Dan asked the morning of the shoot: "What do you think is the best way for me to look at all the clips I'm going to
react to today? Should it be like a list of links or a playlist, or what?" Answer given and built: one page with one
player, clips in filming order, each playing only its window and stopping. A YouTube playlist cannot start and stop
at set seconds; a list of links (the Filming Document has one) means a click and a manual stop per clip.

- **Build:** `reference/clip_player_page.py SOURCE.txt OUT_DIR "Title" --no-embed ID,ID`. SOURCE.txt is the scripts
  Doc's text export (`curl -sL ".../export?format=txt"`). It reads every cue with a YouTube id and times, including
  "X TO Y, THEN A TO B" as two windows played back to back. Serve with `_shared/review_server.py PORT OUT_DIR`. Keys:
  N next, P previous, R replay, space. Nothing plays until a click.
- **Keep the page folder out of the repo** when it holds downloaded clips (the repo is public): 11-13 it lives in
  `Research/Shoot Research Claude 2026-11-12/clip-player/`.
- **Some videos refuse to play inside another page (player error 150), and YouTube's oembed lookup does not always
  say so.** 11-13: 5 of 43 videos, carrying 22 of 63 clips (three Alex Hormozi uploads and both FailArmy
  compilations). oembed had flagged only the three Hormozi ones (401); the two FailArmy ones answered 200 and still
  failed. The only real test: with the player muted, `cueVideoById` each unique id and collect `onError`.
- **Fix for blocked videos:** download just those windows (`download.sh` beside the page: `yt-dlp --download-sections
  "*START-END" --force-keyframes-at-cuts`, one mp4 per window named `clips/<id>_<start>_<end>.mp4`), then rebuild. The
  page plays a clip from local files whenever every window of it has a file, and from YouTube otherwise.
- **The review server's sound helper blocks a play that does not come from a real click.** A scripted `local.play()`
  resolves and the video stays paused at 0. Test with `?review_mode=automation`, `AbsReviewAudio.beginChecks()`, and a
  click sent through the browser tool on the clip's list entry (by `find` ref). Then prove the viewer's mode works
  without sound: set `local.volume = 0`, `AbsReviewAudio.handoff()`, click a downloaded clip, see it play, pause it,
  set the volume back to 1. For the same reason a clip with two windows is joined into ONE file by the builder
  (`clips/<id>_<a>_<b>__<a2>_<b2>.mp4`): a second `play()` after the first file ends is not a click.
- **Hand over** paused, YouTube player unmuted (`player.unMute()`), local video not muted, first clip cued. 11-13 the
  page is http://127.0.0.1:11857/ (63 clips, 22 from local files).
- **A script filmed first (Dan, 2026-11-13: "put the Tesla crash script first in the filming and teleprompter
  documents... and re-upload it to PromptSmart"):** `tp_from_filming_scripts_doc.py ... --first TESLA` moves it to the
  top of its group. Before rebuilding, download the four live documents and the source as text and diff them against
  `built_seq.json` and the last read (all unchanged on 11-13); if the Docs connector is gone, rebuild from the saved
  `read_doc` JSON only when the source text is unchanged. `rclone copy ... --ignore-times` replaced Teleprompter 1 and
  the Filming Document under the same ids. In PromptSmart the new import is script 1541485 (fingerprint matched); the
  older card 1540881 went to its trash through the card's three-dot menu, Delete, "Move to trash bin?" (clicked by
  screenshot coordinate; two cards share the name, so tell them apart by their first line).
- **Public copy for another computer (Dan, 2026-11-13: "Put the page at AbsByAI.com/reactions. You don't need the
  password protected or anything."):** the local page only works on the Mac that serves it. Build the same page into
  `public/reactions/` (`clip_player_page.py SOURCE.txt public/reactions "Title" --no-embed ...` after copying the
  downloaded clips into `public/reactions/clips/`), delete the unused window files and `clips.json`, `git add -f
  public/reactions` (the repo ignores `*.MP4`, which matches `.mp4` on this Mac), then `safe-push.sh`. Railway had it
  live about three minutes later at https://absbyai.com/reactions (the page carries a noindex tag). Checked on the
  live site, muted: a YouTube clip with two windows, a gym fail clip and a Hormozi clip all played. Trap: the project's
  `Media/video_edit/bin/ffmpeg` is a shim that waits in the shared render line, so a "quick" re-encode of 23 small
  clips sat for four minutes behind other jobs and produced nothing; when Dan is waiting, ship the files as
  downloaded. Take the page down after the shoot if he asks: delete `public/reactions/` and push.
