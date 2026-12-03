# Copy edit as delivered: All American Greens VSL Script, second pass (2026-12-03)

Doc: https://docs.google.com/document/d/1ou_totUDpxO4OIijJZfjtDGxpiEIfpHvxBQuSdpexNg/edit (`ALL AMERICAN GREENS VSL SCRIPT - DRAFT`).

Model: Claude Fable 5.2. Second polish pass, one day after the Gemini 4 Neon pass Dan ruled on
(`Docs/COPYEDIT_ALL_AMERICAN_GREENS_VSL_AS_DELIVERED_20261202.md`). Dan: "This has already been edited by Neon, so it
may have fewer opportunities for edits... edits you're confident I'll accept, put those right in the document, and
edits that you think there's a chance I might not accept, track changes."

Nothing Dan rejected on 12-02 was offered again (story decision beat, his symptom and empathy paragraphs, the Corvette
line, "sneaky trick", the "sweet treat" line, the closing USA/GMP block). Lines that match his Great Again T VSL word
for word were left alone ("Still here?", "there's no worries", "100% money back refund", "It's because I know").

## How it was sent (new this run)

`read_doc` returned 122,507 characters and the app could not save a result that large in this session (the session's
project folder is a link), so the index-based builder (`suggest_builder.py`) had no JSON to work from. Every edit went
through `update_doc` as a `replaceAllText` request instead: the find string is the differing words plus the shortest
anchor that occurs once in the doc, `matchCase: true`. `writeMode: EDIT` for direct edits, `writeMode: SUGGEST` for
tracked ones. The reply's `occurrencesChanged` is the check that each find matched exactly as many times as planned,
and a text-matched request cannot touch any other line. One tracked test edit was sent and confirmed as a pending
suggestion before the rest. Cost of this route: an added sentence strikes and re-inserts its short anchor
("wheatgrass in every scoop.") instead of showing as a pure insertion.

## Direct edits (10 requests, 12 changes, typed straight in)

| # | Before | After | Reason |
|---|---|---|---|
| D1 | can take 3-4 days to digest | can take 3 to 4 days to digest | Spoken form for the teleprompter |
| D2 | you need to start doing this now | you need to start detoxing now | Unclear "this" given its noun |
| D3 | adults struggling with weight | adults struggling with their weight | Dropped word |
| D4 | Look at those five foods sitting right here | Look at these five foods sitting right here | "those" against "right here on this counter" |
| D5 | Most big-name greens drinks / A lot of greens drinks / a greens drink you don't drink | green drinks / green drinks / green drink | Consistency with his own "green drinks" (4 uses in lines he typed) |
| D6 | so you cover your bases in one glass | so you cover all your bases in one glass | Idiom |
| D7 | in a drink you love | in a drink you'll love | Tense: the viewer has not tasted it yet |
| D8 | just cancel and you don't pay another dime | ...another penny | "dime" twice in two lines ("without you risking a dime" follows) |
| D9 | exposed to huge amounts of toxins daily | exposed to huge amounts of toxins every day | Bookish sentence-end "daily" |
| D10 | any serious health food shop | any serious health food store | Matches "at the health food store" later in the script |

## Tracked suggestions (19, Suggesting mode)

| # | Before | Suggested | Reason |
|---|---|---|---|
| T1 | This was me back then. | This is what I looked like. | "Back then" two lines earlier means his twenties; here it means age 39 |
| T2 | you're a guy who used to feel lean | you're someone who used to feel lean | His 12-02 audience note: 5 to 10% women, avoid male-only wording |
| T3 | something most guys don't know about spirulina | something most people don't know | Same |
| T4 | greens most guys never get in a week | greens most people never get in a week | Same |
| T5 | a stretch for a lot of guys on a budget | a stretch for a lot of people on a budget | Same |
| T6 | Rotten, undigested food in your intestines builds up when you don't eat enough fruits and veggies. | When you don't eat enough fruits and veggies, rotten, undigested food builds up in your intestines. | Cause first, the ugly image last |
| T7 | the right foods can help it do that job | the right foods help it do that job | Hedge out (DON'T 14); tracked because it is a claim |
| T8 | gave people exposed to the pollution a daily drink | gave the people living there a daily drink | "polluted ... pollution" in one sentence |
| T9 | A second air pollutant called acrolein went up 23%. | And they cleared out 23% more of a second air pollutant called acrolein. | As written it sounds like the pollutant rose |
| T10 | Remember, your liver is your body's main filtration plant. | And your liver is... | The liver is never mentioned before this line, so there is nothing to remember |
| T11 | 247 adults dealing with sluggish digestion and bloating | 247 adults with chronic indigestion | The next sentence repeats "bloating and sluggish digestion" |
| T12 | improved key liver enzymes and cholesterol markers | improved liver health and cholesterol numbers | Lab jargon to plain English (6 of 6 accepted on 12-02) |
| T13 | eat all of these foods you see here daily | eat all five of these foods every day | Clunky tail |
| T14 | But I'm realistic about it. | But let's be realistic. | Brings the viewer in |
| T15 | ...6,000 milligrams of organic wheatgrass in every scoop. | + That's over 70% more wheatgrass than the people in that study were taking. | New line. 6,000 mg against the study's 3.5 g is 71% more: the script had the number and never used it |
| T16 | Today, the regular price for a full 30-day supply | But you won't pay anywhere near that. The regular price for a full 30-day supply | Price drop after the $200 a month anchor; "Today, the regular price" read oddly |
| T17 | Put it to the test for a full month. | Put it to the test. | "for a full month" ends the sentence right before it |
| T18 | feeling lighter after meals, feeling that heavy, bloated gut flatten out | ...watching that heavy, bloated gut flatten out | "feeling" twice in a row |
| T19 | for your daily green detox and micronutrient support, you get | for your daily green detox, you get | Label jargon |

(T10 was the test edit. T2 to T5 are one kind. 19 suggestion cards in the doc.)

Verification: every `occurrencesChanged` matched the plan (direct: 1,1,1,1,3,1,1,1,1,1; tracked: 19 of 19 at 1). A full read of the doc after the last send showed all 19 tracked edits as pending suggestions (new text followed by the old text), all 12 direct changes as plain text, no other line changed, and 0 em or en dashes.

## Left alone for Dan's call

1. Two paragraphs in a row now end on the same promise: "Once you start eating a bit of these foods each day, I know
   they'll change your life." and "...because eating a bit of these five detox foods each day can change your life."
   He kept the first (rejected the cut) and wrote the second himself on 12-02, so neither was touched.
2. The three ingredient groups name 30 ingredients; the script says 31. Fine if the groups are not meant to be the
   full list.
3. Still open from 12-02: the three testimonials, and the supplier confirmations (USA sourcing, FDA-registered, GMP).

## Dan's rulings

Read from the doc on 2026-12-03 after Dan's review, by diffing the doc as it stood before this pass against the doc
after his rulings (21 changed passages, every one a planned edit; he made no changes of his own).

Dan: "Excellent job overall. I think I accepted every edit. You're getting real good at these copy polishes."

- **Direct edits: 12 of 12 stood.** None changed back.
- **Tracked: 17 of 19 accepted as written, 0 tweaked, 2 rejected (89.5%).**
- **Rejected T1** ("This was me back then." to "This is what I looked like."): the line he typed beside his own before
  photo stays, even though "back then" shifts meaning two lines apart. Same family as DON'T 16.
- **Rejected T15** (the added line "That's over 70% more wheatgrass than the people in that study were taking."): a
  new spoken line carrying a new comparison number he did not write. The math was right; he still did not want it.
- **Accepted, by kind:** audience wording "guys" to "people"/"someone" 4 of 4 (T2 to T5); a line that said the wrong
  thing 2 of 2 (T9 acrolein "went up", T10 "Remember" with nothing to remember); jargon to plain English 2 of 2 (T12,
  T19; 8 of 8 with the 12-02 pass); a repeated word or phrase inside two neighbouring sentences 4 of 4 (T8, T11, T17,
  T18); hedge out of a claim 1 of 1 (T7); reorders and clunky tails 3 of 3 (T6, T13, T14); the price-drop bridge
  "But you won't pay anywhere near that." 1 of 1 (T16, a new line that adds no fact).

Final text saved over `.claude/skills/dan-copywriting/examples/all-american-greens-vsl-final-20261202.txt` (header
updated).
