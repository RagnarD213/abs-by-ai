# All American Greens VSL: Fable copy polish pass

**For:** a new Claude Code chat in the Abs By AI project, **Fable 5.2, High effort, fast mode off**. Dan starts it.
**Written:** December 1, 2026. Neon gets the same job in its own handoff (`handoff-20261201-neon-all-american-greens-polish.md`). Dan will compare the two polished copies, so work only in your own copy.

## The job
Run the `/copy-edit` skill (v5 rules: most edits typed straight in, tracked suggestions only for the kinds it lists, plus the bold style layer) on Dan's stitched draft:
**ALL AMERICAN GREENS VSL SCRIPT - DRAFT**, Doc `1ou_totUDpxO4OIijJZfjtDGxpiEIfpHvxBQuSdpexNg`.

1. Make a copy with the Drive connector's `copy_file`, titled **ALL AMERICAN GREENS VSL - FABLE POLISH**, and share it anyone-with-link, reader. Never edit Dan's draft itself.
2. Read the copy and the sources the skill lists. For this script those are Dan's Great Again T reference VSL (`.claude/skills/dan-copywriting/examples/great-again-t-vsl-final-20261110.txt`), the facts file `Handoffs/all-american-greens-vsl-20261201/fable/RESEARCH.md`, and the contest result `Docs/ALL_AMERICAN_GREENS_VSL_CONTEST_RESULT_20261201.md`, which says which lines Dan wrote himself.
3. Polish the copy under the skill's rules. Do the two jobs below as well.

## Two jobs Dan asked for inside the draft
- **Shorten the story.** Dan's note in the draft: "[CLAUDE - SHORTEN THIS AS MUCH AS POSSIBLE WHILE RETAINING MARKETING MESSAGE AND CORE STORY. ESTABLISH MY CREDIBILITY WITHOUT DRAGGING FROM THE PROSPECT'S POINT OF VIEW]". Do it as tracked edits from "The traditional approach to fitness" through "take notes." Keep the before photo, the after photo at 41, and detox as the key. Then delete his bracket note.
- **Remove leftover tags.** `[NOTE 6]`, `[NOTE 7]` and `[NOTE 8]` are left over from the Fable draft. Delete them as direct edits.

## Known problems to fix or flag
- **Direct fixes:** "hard to sour" to "hard to source". "All-American Greens" to "All American Greens". The FAQ's "is...NO" has turned into a link; make it plain text. "Testimonials" sits in the spoken copy as a line; make it a bracketed cue.
- **Inconsistent prep time:** the reveal says "about a minute", other lines say "seven seconds". Use seven seconds everywhere as a direct edit.
- **Inconsistent ingredient count:** "29 additional" in one line and "26 more" in another. Both are right in context (31 minus 2, and 31 minus 5), so check each one reads correctly.
- **Duplicate quality claim:** USA and GMP are claimed twice, in the reveal and again after the ingredient list. Track a cut of one.
- **Claims edits (tracked, with the strongest true wording, per copy-edit's claims rule):**
  - "contains the full research studied doses of all five". On the label, broccoli sprout, chlorella and artichoke are 5 mg each, against study doses of 600 to 5,000 mg. Suggest a true line at full strength, such as the 7,000 mg of organic wheatgrass and spirulina, with spirulina at the exact study amount.
  - "give it to your kids". This is a supplement marketed to adults.
- **Facts only Dan can confirm.** List these in the report. Don't change them, and don't put a comment in the Doc:
  - USA sourcing and manufacturing, and GMP
  - "worked for years... hundreds of reformulations"
  - "I personally take All American Greens every day"
  - the promised customer stories
  - the $9.99 shipping figure

## Off limits
Don't touch:
- the section order
- the offer and prices
- the studies and numbers, apart from the claims edits above
- Dan's hook lines
- his outline lines (the 70% veggies, rotten food and 3-4 days lines stay as he wrote them)
- the filming cues' meaning

Never soften a line or add a caveat. Don't add em or en dashes; Dan's " - " pauses stay. Don't rewrite a whole section. If a section reads weak, say so in the report.

## Report
- The copy's link.
- The direct and tracked counts.
- The fact questions above.
- Any weak section, in one line each.
- The two wrap-up boxes.

Then remove this handoff's line from the OPEN section of `Handoffs/README.md` and push it with `scripts/git/safe-push.sh`. If the push stops, report it and move on.
