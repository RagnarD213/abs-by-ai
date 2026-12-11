---
name: tsl-from-vsl
description: "Convert a finished VSL script into the read-it-instead text sales letter for the page. Use for “TSL from this VSL,” “text version” or a Google Doc for the designer. Preserve Dan's wording. Excludes drafting new sales copy, polishing it and designing the sales page."
---
For Abs By AI, first read `Docs/rules/copy-and-scripts.md` from the project root.

## When to use

Turn one of Dan's finished VSL scripts into a text sales letter (TSL), the read-it-instead version that sits under the video on the sales page, delivered as a Google Doc he hands to the design task. Every paragraph of the letter is a line of his script, word for word; the skill only makes the spoken-to-written changes, lifts his own lines into subheads, writes the top-of-page words, the layout and image directions, the study list, and the lists of what changed. Use whenever Dan asks to adapt, convert or turn a VSL, video script or upsell script into a sales letter, asks for the "letter version", "text version", "TSL", "written version" or "prefer to read" copy of a video, or wants a sales letter for a new product page that already has a VSL script, even if he doesn't say "/tsl-from-vsl". Not for writing new sales copy (/dan-copywriting or /copy-contest), polishing copy (/copy-edit), or designing the page (/design-sales-page, which installs this skill's Doc).


> **Shared writing rules:** read `.claude/skills/_shared/WRITING-RULES.md` first. Where it and this skill disagree, the
> newer dated line wins.

# Text sales letter from a VSL script

**STATUS: v1, 2026-12-03.** Built from the third letter made this way. Dan, on the All American Greens letter:
"Overall, I'm really happy with how you did this. I think you did a good job adapting the script into a sales
letter." The log at the bottom lists all three.

## What this is, and why it works this way

The sales page plays the video. Under it sits the same pitch as text, for the visitor who would sooner read. That text
is the TSL.

Dan has rejected every sales script an AI wrote from scratch, and he approves his VSL scripts line by line (outline,
contest, two polish passes). So the letter is not a new piece of writing. It is his approved script, laid out for a
reader. The one rule everything else follows from:

**Every body paragraph of the letter is a line of his script, word for word, in the script's order. Nothing is added
to the body.**

That is why he can approve a 4,000-word letter in one read: he already wrote it. The builder enforces the rule in
code, so a slip cannot reach him.

## Before starting

1. **The script must be finished.** If a polish pass or a contest is still running on the script, wait for it (on
   12-03 Dan paused the letter until the polish was done). Adapting a moving script means doing the work twice.
2. Export the script Doc: `rclone backend copyid gdrive: <docId> ./src/ --drive-export-formats txt`. Save the export in
   the job folder with its date. It is the snapshot the letter is checked against.
3. Read what the page already has: the funnel brief and content file for the product (`Handoffs/<product>-funnel-*/`),
   the research file behind the script's studies, the offer terms, and memory `gat-page-google-ads-words`,
   `vsl-landing-page` and any audience note for the product (for example `all-american-greens-audience-framing`).
4. Skim the last letter's Doc so the wording of repeated items matches what he already approved (text under the video,
   read link, sound box, terms box, footer).

**Do not open with questions.** Decide every open point with a sensible default and list the ones that are his call
in Part E of the Doc. On the greens letter that list had nine items and he changed none.

## The build

Copy `reference/greens-letter/` to a job folder (`Media/research/<product>-sales-letter-<date>/`) and adapt
`build_letter.py`. Never build inside the skill folder. The file is one Python script: the script's spoken lines are
loaded into a numbered list, and the letter is written as a sequence of calls that place lines by number.

| Call | What it does |
|---|---|
| `P(i)`, `P(i, 'b')`, `P(i, 'big')`, `P(i, 'lead')` | Places script line `i` as a paragraph (plain, bold, large, or bold lead-in above a subhead) |
| `H(text, src=i)` + `lift(i, why)` | A subhead taken from line `i`; `lift` marks a line that became the subhead in full |
| `sub(i, old, new, why)` | A spoken-to-written change inside line `i`; logged for Part D |
| `cut(i, why)` | Line `i` is left out of the letter; logged with the reason |
| `csub(i, old, new, why)` | A Google Ads wording change; logged for Part F |
| `ul([i, j, k])` | Script lines as a bullet list |
| `words(text)` | Short page words Dan has not written (labels, captions, terms). Shown with a `[P]` tag so he sees them |
| `note(text)` | A layout or image direction for the design task. Gold, bracketed, never page copy |
| `button()` | A button, shown as a gold `[BUTTON: label]` line |
| `sec(title)` | A section marker (`L7 · Why detox comes first`) |

The build stops with an error unless: every script line is placed, lifted or cut; no line is out of order; there is
no em or en dash and no straight quote in the copy; no word on the banned list is in the copy; the button count is
what you declared. Set the line-count assert after reading the export, and check how that script marks its cues
(the greens script puts every cue on its own line starting with `[`; another script may not).

### The only changes allowed

| Change | Examples from the greens letter |
|---|---|
| Viewer words to reader words | "watching" to "reading"; "to the end of this video" to "to the end of this page"; "close this video" to "close this page"; "in today's episode" to "in today's video and article"; "If you're still here" to "If you're still reading"; "click the button below this video" to "click the button below" |
| A line that announces a topic becomes the subhead | "Let's talk about why doctors and scientists believe that detoxing should be the first step..." became the subhead, minus "Let's talk about". "Number four is chlorella." became a block title. "So how do you get these five foods into your body?" became a question subhead |
| A lead-in keeps its first half and ends in "…" above the subhead | "Now, I know what some of you are thinking…" then the quote as the subhead. "But you're probably wondering…" then the price subhead |
| A repeat a reader would notice, cut | The second "made right here in the USA in an FDA-registered, GMP-certified facility" paragraph. "Can change your life" twice in a row, the second trimmed. A viewer does not notice a repeat; a reader does |
| A promise the page cannot keep, cut | "Later in this video, I'm going to share stories from real people" when no reviews exist yet. It goes back in when the reviews section goes live |
| A video pause, cut | "Still here? " |
| Typography | Straight quotes and apostrophes become curly |

Expect about 85 to 90% of the spoken lines to stay as paragraphs, about 10% to become subheads and titles, and only a
handful to be cut (greens: 150 kept, 19 lifted, 2 cut of 171). If more than a few lines are being cut, stop: that is
editing his script, and it belongs in `/copy-edit` on the script, not here.

### What is never done

- No new body sentence, no transition, no summary, no "in this letter you'll discover" opener.
- No line moved. If the order feels wrong in print, say so in Part E.
- No rewording for style. His accepted wording is the wording.
- No softening at this stage beyond the Google Ads word list (see "Risky promises").
- No invented fact for a card, a caption or a study line. A gap is marked for him.

### The few words that are not his

- **Subhead labels:** numbering ("Reason #1", "Detox Food #3") and a label made from his own phrase ("What Sets All
  American Greens Apart", from "that's not the only thing that sets All American Greens apart"). List each in Part D.
- **The letter's own headline and subheadline** (section L1). The page headline above the video is his script
  headline, unchanged. The letter needs its own start so a reader who taps "Prefer to read?" does not land mid-page.
  Build both lines only from phrases in his script and tell him, in a gold note right there, that these are the only
  lines put together for him.
- **Page furniture** (`words()`): text under the video, read link, sound box, offer-card price lines and terms box,
  button label, notes under buttons, photo labels and captions, founder card, footer. Short and factual, taken from
  the funnel brief and the last approved letter, each flagged `[P]`.

## The Doc

One Google Doc, six parts. Black text is page copy. Gold bracketed bold text is a direction. The design task installs
whatever the Doc says, so Dan edits the Doc and nothing else.

- **Part A · Top of the page.** Logo strip and menu, his headline, the video, the text under it and the "Prefer to
  read?" link, the offer card that appears at the reveal (note, price lines, terms box, button, three small notes),
  the study list, the footer.
- **Part B · The letter.** Sections `L1` to `Ln`, each with one gold note that gives the background, the layout, the
  pictures and the study cards, then the copy.
- **Part C · Directions for the design task.** What comes from the chosen funnel design, the order of the page before
  and after the reveal, a section table, type and spacing, study cards, buttons, pictures to collect with their
  source, desktop and tablet, and the check to pass before showing Dan.
- **Part D · What changed from the script.** Counts (kept, lifted, cut, none moved, nothing added), every cut line in
  full with its reason, every reader rewording, every subhead and where it came from. Generated from the build's log.
- **Part E · Open items.** His calls, each in two lines, with the default already applied.
- **Part F · Google Ads wording.** Every line reworded for Google (was, now, why), how the studies are listed, what
  was left in on purpose, and the ruling on promises.

### Rules the gold notes carry

- **Phone first.** Notes describe the phone layout, then what sits side by side on desktop.
- **Buttons** start at the script's first call to action and not before: none in the story or teaching sections.
  The offer card from the top of the page is reused inside the letter at the offer and at the close. Greens: five
  buttons (end of the "what it feels like" section, in the offer card, after the second question, after the
  guarantee, in the final card). One label, one colour, three small notes under each.
- **Study cards** come from the script's on-screen study cues, one card per cue, each headed with the study's number
  in the list above the letter. A study the letter cites but the film shows no card for is in the list with no card.
- **The study list** gives authors, journal, year, volume, pages, DOI and PMID, **without the paper's title**
  (titles name medical conditions; the Great Again T rule for Google Ads). Leave out a journal name that contains
  the name of a disease. Pull every detail from PubMed the day of the build; when a title search finds nothing, search
  by DOI (`<doi>[doi]`). A sentence with no study behind it in the research file gets no entry and a line in Part E.
- **Photos of Dan:** before and after photos never share a screen; each row carries the label "Real Photos of Me"
  ("Real Photo of Me" for one). Channel history is shown to the two-shot desktop YouTube standard.
- **Reviews:** with no real reviews, the section is built and switched off, and lines that promise customer stories
  are cut until it goes live. Never placeholder reviews.
- **Pictures** from a film that is not shot yet are grey blocks that name what goes there.
- **Bold lead-ins** that end in "…" sit 12 px above the next subhead so the two read as one sentence. Subheads are
  Title Case exactly as typed, one style throughout.

## Risky promises

At build time change only the words on the Google Ads list (memory `gat-page-google-ads-words`; the builder's `BANNED`
check), as little as possible, each through `csub()` so it lands in Part F. Greens needed one: "or take prescription
meds" to "or take any medication".

Then soften risky promises, as tracked suggestions in the copy-edit pass below, using **Dan's definition
(2026-12-03):** risky means a specific amount of weight loss, very fast weight loss or weight loss in a set time, and
curing or treating a disease or medical condition. Vague promises stay at full strength ("you'll feel better",
"you'll feel like a new man", "it'll change your life").

What his rulings on the greens letter showed (4 of 6 accepted as written):
- Accepted: "You just need to eat a bit of these five detox foods" to "It all starts with eating..." (right after
  "you don't have to live in the gym", "just need" says the foods alone do it); "got real relief from bloating and
  sluggish digestion" to "had less bloating and smoother digestion"; "significantly improved liver health and
  cholesterol numbers" to "supported liver health and healthy cholesterol numbers".
- Reworded by him: do not cut who a study was on. Say it in everyday words: "247 adults with chronic indigestion"
  became "247 adults with bloating and digestive problems", not "247 adults".
- Rejected: taking "Doctors And Scientists Believe That" out of a subhead. An authority line is not a risky
  promise. Do not offer it again.
- A softening keeps the sentence selling. Never "may help" or "you can" for "you'll".

## Deliver

1. Run the build. Report its one-line count (spoken lines, kept, lifted, cut, words, buttons).
2. Make the Doc. The second flag is needed or rclone refuses the conversion:
   ```bash
   rclone copyto body.html "gdrive:<Product> Sales Letter - Draft v1.html" --drive-import-formats html --drive-export-formats html
   ```
   ```bash
   rclone link "gdrive:<Product> Sales Letter - Draft v1.html" --drive-export-formats html
   ```
   `rclone link` sets anyone-with-the-link and prints the URL, which holds the Doc id.
3. Check it: `python3 .claude/skills/tsl-from-vsl/tools/verify_doc.py <docId> letter-v1-copy.txt` must report 0
   missing blocks and 0 dashes.
4. **From this moment the Doc is the source of truth.** Never rebuild and upload again: that would wipe his edits and
   suggestions. Later changes go into the Doc through the Docs connector.
5. Run the `/copy-edit` pass on the Doc in the same task, the way he asked for it on 12-03: confident edits typed
   in, risky promises tracked. The body was already polished as the script, so expect almost nothing in the regular
   pass (greens: 5 direct, 6 tracked) and do not pad. Bring the offer wording in line with his own lines ("Cancel
   anytime"). Follow that skill for the mechanics and its records.
6. Report in chat: the Doc link, the counts, the two or three open items that most need his eye, and what is tracked.
   He hands the Doc to the design task himself (`/design-sales-page`); never start that task. Offer the one-line
   starter prompt: `Use /design-sales-page to install the sales letter in this Doc on the <product> page: <Doc URL>`.

## After his review

- Read his changes with `verify_doc.py <docId> <copy file> --pending`: a block reported as not in the Doc is a
  paragraph he changed, and `--pending` lists suggestions he has not answered. Diff a plain-text export for the exact
  words.
- Bring the job folder's builder up to the final wording (his edits as `sub()` or `csub()` calls) so the build's
  output matches the Doc again (0 missing). The builder is then a true record for the next letter.
- Add a row to the log below, and a lesson to the right section above if he changed back something this skill did.

## Model

Fable 5.2 built the greens letter and its copy-edit pass. Opus 5.5 high when his allowance is tight.

## Log

| Date | Letter | Result |
|---|---|---|
| 2026-09-29 | Abs By AI, "AI Got Me Abs at 40" (`1zCLn6pIuxGv4H1hkyieCk2T4NoYAQBnaNKMEFMcYV9o`), adapted from VSL Version A | First letter. Polished with `/copy-edit` (37 of 46 accepted) and installed by `/design-sales-page` on 09-30 |
| 2026-11-17 | Great Again T (`Media/research/gat-sales-page-contest-20261117/letter/`) | The line-indexed builder was written here. A second draft added the Google Ads wording layer (`csub`, Part F) after Google flagged the page; the page later got 20 claim softenings (`.claude/skills/design-sales-page/reference/gat-letter/compliance_edits.json`) |
| 2026-12-03 | All American Greens (`1qmhlQGG4jsJUMmziHQ-x4VBmBZC6HD17PQsXR5H2k5g`), from the twice-polished script | 171 spoken lines: 150 kept, 19 lifted, 2 cut, none moved, nothing added; 4,271 body words; 5 buttons; 12 studies. Dan changed nothing in the letter itself. Copy-edit pass: 5 direct stood, 4 of 6 tracked softenings accepted, 1 reworded, 1 rejected. Dan: "I'm really happy with how you did this." Template: `reference/greens-letter/` |
