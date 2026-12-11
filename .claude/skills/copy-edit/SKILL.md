---
name: copy-edit
description: "Polish finished sales letters, pages, VSLs, emails and filming scripts. Use for “proofread,” “final pass,” “fix inconsistencies” or “make it sound less AI.” Excludes drafting, teleprompter-only copies and video reviews. Codex is excluded from this work."
---
For Abs By AI, first read `Docs/rules/copy-and-scripts.md` from the project root.

## When to use

Final polish pass on finished copy before it goes into production: a sales
letter, a landing page, a VSL or ad teleprompter script, a sales email, or the
filming scripts in a shoot doc. Fixes typos and inconsistencies, removes
AI-sounding wording, applies the claims rules on record and keeps Dan's voice.
Edits Dan is sure to accept go straight into the Google Doc; only the uncertain
ones are tracked as suggestions for him to review. It never changes the marketing
message, the structure or the offer. Use whenever Dan asks to polish, sharpen,
tighten, proofread, copy-edit, or "do a final pass" on sales copy, even if he
doesn't say "/copy-edit". Writing the copy is /scriptwriting or /scriptfromoutline;
a teleprompter-only copy is /teleprompterscripts; reviewing a video cut is /revisions.


> **Shared writing rules (2026-10-06):** before writing, read `.claude/skills/_shared/WRITING-RULES.md`. It holds the rules every writing skill follows and the list of memory entries (`Docs/memory/`) to read. Where it and this skill disagree, the newer dated line wins.

# Copy edit: the final polish on sales copy

**STATUS: v1, 2026-09-30.** Built from the first run on 2026-09-29: the "Abs By AI sales
letter: AI Got Me Abs at 40" doc (`1zCLn6pIuxGv4H1hkyieCk2T4NoYAQBnaNKMEFMcYV9o`).
46 suggested changes; Dan accepted 37 as written and rejected or re-edited 9. His verdict:
"overall, these edits were excellent." The DO and DON'T lists below are those 46 decisions.
Every future run adds its accept/reject tally to the calibration log at the bottom.

**v2, 2026-10-11.** Second run: 90 suggestions on the 43 filming scripts of the 10/17 shoot doc. Dan accepted 81 as
written, rejected 6 and rewrote 3, then changed how edits are delivered: the ones he is sure to accept go straight
into the doc, and only the uncertain ones are tracked. Start at "Straight in, or tracked".

**v3, 2026-11-10: BE BOLD. READ FIRST.** On Dan's own Great Again T VSL a light error pass (22 direct, 5 tracked) and then
a bold style pass (26 tracked rewordings: rhythm, punch, repeated openers, flat lines, CTAs, transitions) were accepted
in full. Dan: "you are substantially better at editing than you are at original writing... The next time you do an edit
like this, I want you to be more bold, more confident, and take more risk to improve the script, especially because
there's little downside. If I'm reviewing all the changes, I can just reject whatever is not good. You're good at this,
and you're good at phrasing things." So, by default:
- **Two layers in one run.** Errors go straight in (the list below). Then a bold style pass, every change tracked:
  aim for at least 25 to 40 suggestions on a VSL-length script (about 1 per 150 words), more on weak drafts. Do not
  wait to be asked for the bold layer.
- **Take real swings:** rewrite flat or wordy lines for punch, cut repeated openers and doubled words, vary repeated
  CTAs and make the last one the strongest, show instead of tell, sharpen verbs, tighten transitions, turn reported
  feelings into lived ones ("I experienced some serious negative changes" became "my body and my drive took a serious
  hit"). Borrow the winners' delivery (V Shred, TestoGreens) where it fits.
- **Still off limits:** the marketing message, section order, the offer, prices, facts, numbers, studies, the hook
  lines he wrote, his deliberate disclaimers, filming cues. Never soften a claim or add a caveat (sell first). Never
  introduce AI tells (memory `vsl-scripts-from-dans-outline`).
- **Model:** Fable 5.2 ran both 2026-11-10 passes at Dan's request and he called them excellent: use Fable 5.2 for
  copy-edit passes; Opus 5.5 when his allowance is tight. This replaces the "Model + effort" line below.
- His accepted wording is training data for `/dan-copywriting`: after each run, add the final text to its examples.

**v4, 2026-11-12: MORE GOES STRAIGHT IN.** Dan, starting the ad outlines pass: "Put in the things you're confident
I'll accept right there, and then only put things that you're not sure if I'll accept in Track Changes... Just because
I've accepted almost all of your Track Changes edits before, I want you to be a little bit more confident about what
you just edit directly in the script this time." So a rewording that fixes a clear defect now goes straight in, not
only spelling and grammar: a run of fragments joined (his 11-12 no-staccato rule), a doubled word, a repeated opener,
an unclear "that" given its noun, a tense slip, a hedge removed ("could be" to "can be"), wording brought into line
with his VSL or with a line he already ruled on in the same doc. Still tracked: taste calls, cuts, new lines, claim
changes, and anything in an AI character's dialogue he may have edited. Still never: his hook and intro lines. This is
my reading of "a little bit more confident"; if he changes a direct rewording back, that kind returns to tracked.
On scripts that each won a blind test, expect fewer edits (about 1 per 170 spoken words on the ad outlines); do not
pad to hit a count.

**v5, 2026-11-12 (evening): TYPE IT IN. TRACKED IS THE EXCEPTION.** After ruling on 67 tracked suggestions on the
next-shoot filming scripts (62 accepted, 61 of them as written, 5 rejected, and none of the 56 direct edits changed
back), Dan: "you've gotten really good at this. I'm very confident in your work here. I want you to become
substantially more confident in putting edits in directly. There were a bunch of edits here that I think could have
been made directly without my review... modify the skill to be more confident about making edits directly, which
historically I've accepted. That way, there's less for me to review in the future." So from now on:
- **Every kind of edit he has accepted goes straight in.** That now includes, on top of the v4 list: an empty lead-in
  removed when the next sentence stands alone ("Here's the thing.", "Here's why.", "Here's the problem.", "So here's the
  good news.", "And here's something interesting.", "And what they found is"); a sentence that repeats the one right
  beside it, cut; a wordy line tightened with every idea kept; two sentences merged where the second only finishes the
  first; a colon reveal made a plain sentence; a hedge or padding word removed ("really", "actually", "a little bit",
  "can help" to "helps"); "Number four. What to say when..." made one sentence.
- **Tracked is only for:** a new spoken line; a cut that removes a point, an instruction or a payoff; a claims edit in
  sales copy; a rewording of a line he typed himself that goes beyond fixing an error. Aim for tracked edits to be
  about 1 in 10 of a run, not more than half as they were on this run (67 of 123).
- **Leave these alone, do not even track them (his 5 rejections on 11-12):** a lead-in that sets up a real reveal
  ("Here's what most people don't realize.", "The reason for that is simple.", "And here's what happens."); a short
  punch sentence merged into its neighbour ("And the numbers show it. It's just not safe." stays two sentences); a
  short emphasis line that restates his point with force ("You can't out-train a bad diet, not even on the
  treadmill."). Same family as DON'T 8, 12 and 13.
- **"Ship it" runs:** when he says he has no time to review ("Just make all the edits to the document directly. Don't
  track changes. I don't have time to review these. I just have to ship it."), everything goes straight in and
  anything doubtful is left out instead of tracked. Read every planned edit before sending; on 11-12, 26 of 74
  planned edits were dropped this way (his verdict lines after a clip, a recurring "here's what to steal" device, a
  planned edit that broke a sentence, edits that added a fact).
- Still never: his hook, intro and verdict lines; facts, numbers, order, cues' meaning.
- My reading: this covers content scripts and sales copy alike, with claims edits in sales copy still tracked. If he
  changes a direct edit back, that kind returns to tracked (the rule under "Moving a category between the lists").

**v6, 2026-12-02: MINIMAL TRACKED DIFFS + VSL LESSONS (All American Greens VSL, Gemini 4 Neon High).** After ruling on 31 direct edits (all 31 stood) and 49 tracked suggestions (33 accepted as written, 5 accepted with his own tweaks, 11 rejected, 77.6% adoption), Dan: *"Overall excellent job with this edit... I accepted most of them... You made a lot more human-sounding language and removed a lot of the AI tells. You did a good job with the shortening. The only change I would make is that sometimes you could have just made a tighter edit where you struck out two or three sentences but there were only one or two words changed. I just want you to keep it minimal in terms of your track changes. If it's just one or two words changed and a two-sentence edit, it can sometimes be difficult for me to identify what was changed."* Applies to **Claude, Codex, and Antigravity**:
- **Minimal tracked diffs (MANDATORY in both Docs API and Chrome/browser Find & Replace):** Before applying any tracked suggestion, strip every unchanged word at the start and end so only the exact differing words (plus the shortest unique anchor needed to match `1 of 1`) are struck out and replaced. Never strike out 2 or 3 full sentences when only 1 to 3 words inside changed. If two small edits sit far apart in one paragraph, make them **two tiny separate tracked suggestions** instead of replacing the whole paragraph. Only strike out a full sentence or paragraph when the entire sentence is genuinely rewritten or deleted.
- **What won 100% on VSL polish:** Stripping clinical/PubMed jargon into plain English (`phycocyanin`, `everyday oxidative stress`, `ApoB`, `blood lipids`, `chlorophyll compounds`, `symptom relief and a better quality of life`: 6 of 6 accepted), claims and label-accuracy fixes at full selling strength (2 of 2), math/logic/unanswered-FAQ catches (3 of 3), and back-half emotional/sensory punch upgrades (11 of 11).
- **What Dan rejected or rewrote (new DON'T 14 to 16 below):** Never slip a hedge like `"you can start feeling"` into VSL copy (he changed `"can"` straight back to `"you'll"`); don't cut a closing quality/trust reassurance (USA/GMP at the end of the ingredient pitch) just because it appeared earlier; on multi-sentence empathy or personal-story paragraphs he typed himself (curly apostrophes), use minimal surgical fixes instead of rewriting the whole paragraph into slangier copywriter phrasing or cutting his personal decision/payoff beats (`"After I turned 40, I decided..."`, `"eating a bit of these five detox foods each day"`). Don't replace plain everyday words (`"a sneaky trick"` in an on-page VSL, `"never does any maintenance"`) with "cleverer" alternatives (`"loophole"`, `"flushes the system"`): the `"no trick"` ban is for Google Ads, not spoken on-page VSLs.

**2026-12-03 second-pass lessons (same VSL, Fable 5.2: 12 of 12 direct stood, 17 of 19 tracked accepted as written).**
Dan: "Excellent job overall... You're getting real good at these copy polishes." What moves, so there is less for him to review:
- **Now straight in on sales copy too** (each accepted every time here and on earlier runs): a word or phrase repeated
  inside two neighbouring sentences ("polluted ... pollution", "feeling ... feeling", "for a full month" twice), 4 of 4;
  a clunky sentence tail ("these foods you see here daily" to "all five of these foods every day"); audience wording
  that applies an instruction he gave (All American Greens: "guys" to "people" or "someone", 4 of 4; memory
  `all-american-greens-audience-framing`).
- **Keep tracked, and keep offering:** a line that says the wrong thing as written (the pollutant that "went up",
  "Remember" with nothing to remember), 2 of 2; jargon to plain English, 8 of 8 over two passes (moved to straight in on the upsell pass below, 13 of 13);
  a hedge out of a claim; a one-line bridge that adds no fact ("But you won't pay anywhere near that.").
- **Do not offer:** see DON'T 16 (addition) and DON'T 17.
- **A second pass on a script he already ruled on** yields about 1 edit per 100 spoken words, not 1 per 40. Do not pad.
- **Reading his rulings:** diff the pre-pass text read against the post-ruling read, paragraph by paragraph, then word
  by word inside changed paragraphs. Every changed passage is either a planned edit (accepted) or his own change. His
  recollection is not the count: he said "I think I accepted every edit" and the doc showed two rejections.

**2026-12-03 upsell scripts lessons (All American Greens Upsells 1 to 4, Fable 5.2: 31 of 31 direct stood, 12 of 12
tracked cards accepted as written).** Dan: "Excellent job again." What moves:
- **Now straight in:** jargon to plain English, 13 of 13 over three passes (study and label words out of the spoken
  line: "sedentary adults" to "out-of-shape adults", "easy, low-intensity exercise" to "easy exercise", "a bread meal"
  to "a meal of bread", "overnight repair resets your system" to "your body repairs itself while you sleep"). One
  exception stays tracked: when the plain wording also changes how strong a claim is ("supporting your body's natural
  daily detox system" to "helping your body flush out"), because that is a claims edit.
- **Now straight in:** a contest entry's rewrite of a line he already filmed, put back to his filmed wording ("Still
  significant, but much less than" back to "Just nowhere near what"; "Three levers" back to "Three things"; "one rough
  night in bed" back to "one bad night"). 4 of 4 this run, tracked or direct. Check every stitched contest script
  against the filmed script it was ported from.
- **Keep tracked, and keep offering:** a line that says the wrong thing as written, now 4 of 4 (toxins "in busy
  schedules", an "FDA-registered batch"); a per-bottle or per-day price said as if it applied to every bundle when it
  is only true for one ("That's under $25 a bottle" after three prices became "With six, that's under $25 a bottle"),
  1 of 1; a new run of fragments joined in sales copy, 1 of 1.
- **Leave alone:** lines ported word for word from a script he approved and filmed, including their fragment runs
  ("No caffeine. No jitters. No crash.") and their "every single day". Only the new lines get the usual fixes.
- **Stitched contest winners** take about 1 edit per 160 spoken words. Do not pad.
- **A tracked suggestion cannot be withdrawn through the connector.** Before sending, apply each find and replace to
  the exported text offline and read the whole resulting sentence. A find string cut one word short left a broken
  card on this run and needed a second linked card to repair it.
- **Linked cards are fine:** two cards that must be ruled together were accepted together both times. Say so in the
  report, and keep them next to each other.

**2026-12-03: "soften the risky promises" (Dan's definition, All American Greens sales letter).** When he asks for
risky promises softened for Google Ads, risky means: a specific amount of weight loss ("30 lbs"), very fast weight
loss or weight loss in a set time, and curing or treating a disease or medical condition. Vague promises are fine and
stay at full strength ("you'll feel better", "you'll feel like a new man", "it'll change your life"). This is the one
case where a softening is asked for; DON'T 14 (no hedges) still holds everywhere else. Every softening is tracked,
minimal, and keeps the sentence selling ("got real relief from bloating" to "had less bloating", not "may help").
Check for a named condition in study lines ("adults with chronic indigestion") and treatment words ("relief",
"improved liver health"). His rulings that day: 4 of 6 accepted as written. He reworded one: do not cut who a
study was on, say it in everyday words ("with chronic indigestion" became "with bloating and digestive problems").
He rejected one: an authority subhead ("Why Doctors And Scientists Believe That...") is not a risky promise; do not
offer it.

**2026-12-06 short-form ads lessons (All American Greens Selected Short-Form Ads, 11 ads, Gemini 4 Neon High: 74 of 74 direct edits stood; 13 of 33 tracked cards / 15 of 35 locations accepted as written, 2 accepted with his tweaks, 1 rewritten by him, 17 rejected).** Sharpest Google Ads softening boundary to date:
- **What won 100% (keep offering):** Direct weight-loss or fat-loss promises softened ("lose weight and get healthy" to "stay lean and feel healthier" or "feel leaner and healthier", 3 of 3); drug/treatment/absolute-harm phrasing softened ("can cause a big drop in appetite" to "helped noticeably curb appetite", "gave them way more relief than placebo" to "left them with noticeably less bloating than placebo", "toxins that make you unhealthy" to "chemicals that drag your health down", "more benzene toxins from their body" to "more of an air pollutant called benzene", 4 of 4); plain Dan voice over formal "consuming"/"consume" ("getting" / "easy to drink every day", 3 of 3); cutting back-to-back repeated CTA recipe lines ("below to get my superfood smoothie recipe" to "below to get the full recipe", 3 of 3); logic/stat/missing-CTA catches ("along with the charcoal" to "along with the toxins", "Over 90%" to "Nine out of ten", adding missing final CTA on Ad 11, 3 of 3).
- **What he rejected almost 100% (new DON'T 18 and DON'T 19):** Even when asked to soften risky Google Ads claims, do NOT replace his core detox mechanism ("toxins", "flush toxins out", "detox your body", "support your liver") with FDA supplement-label boilerplate like "support your body's natural detox" or "everyday buildup" (10 of 10 rejected, and on the one weight-loss line he accepted he put "toxin" back into "clean out the toxin buildup"). Do NOT soften food-villain alarm wording ("toxic for your body", "toxic endocrine disruptor"), conversational superlatives ("one of the most powerful detox superfoods in the world"), or taste guarantees ("I guarantee you'll love the taste"). And on quiz ads, do NOT cut his repeated personalization payoff ("personalized detox plan", "built just for you", "for your individual body", "Once you take the quiz").

## What this skill is, and is not

- **It is** the last pass before copy ships: spelling, grammar, consistency, tightening,
  factual consistency with the VSL and with Dan's real story, and the claims rules on record.
- **It is not** a rewrite. The marketing message, the argument order, the section structure,
  the offer, the price, the hooks and the CTAs stay exactly as Dan has them. If a whole
  section reads weak, that is a note in the chat report, never a suggested rewrite.
- **Most edits go straight into the doc. Only the uncertain ones are tracked** (Dan, 2026-10-11; this
  replaces "every change is a suggestion" from 2026-09-29). The two lists are in the next section.

## Straight in, or tracked (Dan, 2026-10-11). READ FIRST.

Dan, after ruling on 90 suggestions: "all the edits that you're highly confident that I will accept are just made
into the document. The only ones you are putting into track changes in Google Docs for me to review are ones where
you're not certain whether or not I'll accept it."

**Straight into the doc, no review:**

- Spelling, names, capitalization and punctuation: a missing period, a comma in a run-on, a missing space,
  "1.5mg" to "1.5 mg", "Brian Johnson" to "Bryan Johnson".
- Any edit to a filming direction: bracketed cues, on-screen text, B-roll and shot lists, header notes, word counts.
  His test: "anything that does not substantially change what I'm reading off the teleprompter".
- A sentence that does not parse without the fix: a dropped word, a doubled word, the wrong form of a word ("safer
  are more effective", "this gradually approach", "show you them", "realized out that AI was the going to").
- A swap he has accepted every time. On record: "every single" to "every" (12 of 12). A padding word that
  appears twice in one sentence loses one.
- A fact or number brought into line with the same script (the cue says "about 200", the line says "over 200").
- The mechanical result of an instruction he gave: renumbering after he adds or removes an item, a title he dictated.

**Tracked, for him to review:**

- Any rewording of a sentence he reads, however likely: a fragment put back into a sentence, a colon reveal made
  plain, a kicker cut. He accepted 18 of 19 on 2026-10-10, but each one is new wording, and three times he kept the
  idea and wrote his own words.
- A category with a mixed record: two short sentences merged into one (5 of 7), "I've got" and "you've got" to
  "I have" and "you have" (9 of 11).
- A new kind of edit, a new spoken line, a spoken line cut.
- In sales copy, every claims edit.

**Never** (he rejected each one): DON'T 10 to 12.

**Moving a category between the lists.** After each run read the doc, count, and fill the calibration log. A tracked
category he has accepted every time over 10 or more decisions moves to the straight-in list with its count. A
straight-in edit he changes back moves that category to tracked; a second one makes it a DON'T. When it is not
clear which list an edit belongs on, track it.

**Reaffirmed 2026-10-13, after a run that tracked everything.** Mid-run he said "make sure you're using the track
changes feature... so I can review all these edits", and the five spelling and capitalization fixes were tracked
along with the cuts. Afterwards: "only changes you're not sure whether or not to accept need to be done with track
changes. Things like correcting a spelling error, capitalization, or things like that should be made directly in the
document... so that I don't spend time reviewing them going forward." So a request to use track changes covers the
edits that need his judgment. Spelling, obvious grammar and obvious capitalization still go straight in.

**A direct edit is still checked and still recorded.** After the send, diff the whole doc against the read taken
before it (`verify_suggestions.py --diff`): every changed line must be one that was planned. Both lists go in the
as-delivered file so the next session can see what he changed back.

**Model + effort:** Opus 5.5, high (updated 2026-10-06 to Dan's 2026-10-02 routing in `AGENTS.md`
and memory `model-routing-plan`: Opus is the default for all writing, ship-critical copy included).
Fable 5.1 is an escalation only, for a one-off second opinion where a rewrite costs a filming day.

## Process

1. **Read the doc and its sources before touching anything.** Pull the doc text with the
   Drive connector (`read_file_content`). Then read whatever the copy was adapted from, so
   the edit matches the language Dan already approved:
   - the long VSL, "AI Got Me Abs at Forty": `1lHzTMJydS7CBH3yigTYDDv1g3z9AJMcqwaPNyyKcIVc`
     (Version A body, Version B "fired them all" intro, and the appendix teleprompter copy)
   - the /start VSL (hero + full cut): `1DL2V34wePN75m1XxAuhpC2nghvobgr4C9RnTyszqqlA`
   - the doc's own header usually names its source ("Adapted from VSL Version A")
2. **Read the rules on record** (all short): memories `ad-suspension-prevention`,
   `ad-copy-no-unbelievable-claims`, `thumbnail-no-claims`, `no-ad-agency-mention`,
   `dan-personal-facts-for-scripts`, `no-em-dashes`, `swearing-never-cut-never-ask`; the
   "Product claims you can make" section of `/scriptwriting` SKILL.md.
3. **Plan every edit offline first**, as a table of exact `find` → `replace` pairs in the
   scratchpad. Copy the `find` string character for character from the Drive export: the
   doc mixes curly (’) and straight (') apostrophes by section, and a mismatch finds nothing.
   Each pair is one sentence or less. Never plan a change that touches a heading's meaning,
   a price, a CTA, or a bracketed layout note (except to fix a typo inside it).
   Mark each edit direct or track (section above). **Steps 4 to 6 are the Chrome fallback; with the Docs connector
   follow "Mechanics: edits through the Docs connector" instead.**
4. **Open the doc in Chrome** (the Claude in Chrome extension, Dan's logged-in Google
   session), switch the mode control (top right, reads "Editing") to **Suggesting**, and
   zoom in on the control to read the word "Suggesting" before doing anything else.
5. **Make ONE test replacement and prove it landed as a suggestion**: green inserted text,
   old text struck through, and a suggestion card under Dan's name with accept/reject.
   Only then run the rest. Dan asked for this confirmation explicitly.
6. **Run the edits through Find and replace** (mechanics and traps below). After each
   batch, re-read the doc with the Drive connector: the export shows every pending
   suggestion as new text immediately followed by the old text, so a missing pair means a
   replacement did not take.
7. **Report in chat** (format below). Leave the Chrome tab open on the doc.

## DO: the changes Dan accepted (37 of 37 in this category)

Fix these every time, without asking.

- **Typos and dropped words.** "Believe it not" → "Believe it or not". "plan just you" →
  "plan just for you". "getting shape" → "getting in shape". "Woop" → "Whoop".
- **Brand and offer consistency across the whole doc.** "Abs by AI" → "Abs By AI".
  "Cancel any time" → "Cancel anytime" everywhere (the trial card and the VSL on-screen line
  say ANYTIME). "7 Day Trial Membership" → "7-Day Trial". "$1000/month" → "$1000 a month"
  when the next paragraph already says "a month". Bullet labels in one case
  ("A Personalized" → "A personalized" when the other bullets are lower-case).
- **Tense and sequence logic.** A heading in the present tense inside a past-tense story:
  "Why Aren't I Using…" → "Why Wasn't I Using…". "First… Next… And finally" → "First…
  Second… And finally". "can AI do" → "could AI do" to match the surrounding "Could AI".
- **Redundancy and filler.** Drop "literally", "also… to", "that" as a
  determiner-heavy connective ("the five ways that it'll help you to finally" → "the five
  ways it'll help you finally"), "as I gained fat" after "as I gained fat" was already the
  point, "I wanted to create something that would be simple for me to use" → "Something
  simple to use". Two sentences that say one thing become one.
- **Awkward phrasing.** "Does it seem like… that making the time… seems nearly
  impossible?" → "Does it feel like… that making time… is nearly impossible?". "That's the
  way that MOST" → "That's how MOST". "can AI do my personal trainer's job better than a
  human trainer?" → "could AI do a better job than my personal trainer?". "in dozens of
  small ways" where "in" was missing.
- **Established compound modifiers get their hyphen:** old-fashioned, all-in-one,
  out-of-shape, easy-to-make. (See DON'T for the one he rejected.)
- **Four-dot ellipses** ("me….to") → the single ellipsis character he uses everywhere else.
- **Facts pulled into line with the VSL and his real story.** "combining multiple different
  frontier AI models" → "combining five different frontier AI models" (the VSL number).
  "After my daily workout, I dedicated my day" → "After my morning workout, I spent the rest
  of the day" (he trains at 8 am; memory `dan-personal-facts-for-scripts`). "One was good
  at" → "One was great at" (VSL wording).
- **VSL phrasing where the letter paraphrases the VSL badly.** "I'll walk you through Abs by
  AI" → "Let me walk you through Abs By AI". The sleep section that opened mid-thought got
  the VSL's opener in front of it ("AI improved my sleep. And once you've got your sleep
  locked in…"). He accepted the structure and then re-worded it himself, so treat VSL
  language as the anchor, not as text to paste over his.
- **Claims rules on record** (the section below). All seven claims edits were accepted:
  "Get Real Six Pack Abs" → "Get Six Pack Abs"; "Thousands of men have used it to get the
  body of their dreams" → "It got me abs at 40, and now you can try it for yourself";
  "ensuring that everyone who tried the app got incredible results" → "beta testing it with
  real guys and fixing everything they ran into"; "instantly and accurately track" →
  "instantly track"; "to make your goal picture a reality" → "built to close the gap
  between your current picture and your goal picture"; "I guarantee these are going to
  surprise you" → "I promise these are going to surprise you"; "the world's ultimate" →
  "the ultimate".
- **Sentence-level tightening that keeps every idea.** "Our videos literally taught millions
  of men to get abs. In my twenties, I devoted my life to fitness. And as a result of this
  obsessive focus, I was able to get in the best shape of my life up until that point." →
  "Our videos taught millions of men how to get abs. In my twenties, I devoted my life to
  fitness, and I got in the best shape of my life up to that point." "It took me from having
  a soft and flabby dad bod at 38, to having the abs I always wanted at 40." → "It took me
  from a soft, flabby dad bod at 38 to the abs I always wanted at 40."

## DON'T: the changes Dan rejected or re-edited (9)

These are the line. A change in one of these categories is not a copy edit; leave it.

1. **Don't rewrite a feature description to match how the app works under the hood.**
   "Integrates with your sleep tracker data from Oura Ring, Whoop, and Apple Watch" was
   rewritten to "Just upload your sleep data…" because the app takes a screenshot. Rejected.
   He fixed the spelling of Whoop himself and kept "Integrates". The mechanism wording is
   marketing message.
2. **Don't swap his sentence for the VSL sentence when his is fine.** "This was me just a
   few years ago." → "This was me at 38. Two hundred pounds." Rejected. The VSL is the
   reference for facts and for wording he has already approved, not a source of
   replacement lines.
3. **Don't "correct" his framing words.** "In today's video and article" → "In the video
   above and the letter below". Rejected. He is happy calling the letter an article.
4. **Don't add grammar he deliberately drops in speech.** "I saw firsthand the technology
   lived up to the hype" → "…firsthand that the technology…". Rejected. Dropped "that" is
   his spoken register.
5. **Don't hyphenate loose comparatives.** "worse tasting meals" → "worse-tasting meals".
   Rejected. Hyphenate the established compounds in the DO list; leave ad-hoc pairs alone.
6. **The AI coach is "he" and "his".** "my AI coach in his own app" → "its own app".
   Rejected. Dan personifies the coach on purpose. Never neuter it.
7. **Never soften his social proof about real people he knows.** "they got incredible
   results" → "they started getting results". Rejected, and he then ADDED a stronger line
   ("Multiple guys I knew lost their belly fat…"). The claims rule removes invented
   numbers ("thousands of men"), not his first-hand statements about friends and clients.
8. **Don't cut a doubled adjective he wrote for weight.** "it was difficult and complicated
   to use" → "it was complicated to use". He accepted "Second" for the sequence fix and put
   "difficult and" back. Trim filler, not emphasis.
9. **Don't convert his parenthetical notes into bracketed notes.** "(Change when the stores
   list the app.)" → "[CLAUDE: change this line…]". Rejected. A note in his format stays in
   his format.

Two things he changed on his own in the same pass, worth knowing (one data point each,
not rules yet): "you'll be SHOCKED" became "you won't believe" (he keeps caps for
emphasis elsewhere: HARDER, FAR, HUGE, NOTHING), and "five AI hacks" became "five AI
techniques" / "five AI tactics" in body copy while the "AI Hack #1" headings stayed.

## Claims rules on record (apply, briefly; this is shipping sales copy)

- **Never promise a body.** No "get real abs", "make it real" as a promise, "make your goal
  picture a reality". The product sells the visualization, the numbers and the plan.
  Dan's own history in the first person is fine ("How I Got Abs At 40", "It got me abs at
  40"). A closing line he took from the VSL ("Then Let AI Help You Make It Real") is his
  call: flag it in the report once, do not suggest against it.
- **No invented social proof.** 75 people had ever completed a generation (2026-09-10).
  Never "thousands", never "everyone got incredible results", never "the world's".
- **Estimates, not measurements.** Photo calorie tracking and body-fat numbers are
  estimates: no "accurately", no "precise".
- **"Promise" over "guarantee"** for anything that is not the trial terms.
- **No drug names, no disease names, no shaming words, no before/after framed as real.**
- **Never say he was a marketer or ran an ad agency.** AI "coded my website, did my
  accounting" is the approved shape (memory `no-ad-agency-mention`).
- **The AI-disclosure line stays where it is**, above the fold or in the offer card.
- **Trial terms always complete:** free days, price, "until you cancel", "cancel anytime in
  two taps". Do not add a claim about an email the system may not send.

## Dan's voice (protect it)

> **Voice method changed 2026-10-10 (Dan Voice P2B; `_shared/DAN-VOICE.md`).** This skill decides WHAT the piece
> says: build the content plan here (points, facts, numbers, order, the ask, length, Dan's own outline wording word
> for word). The sentences are then drafted by the **`dan-voice-writer`** agent, in a clean call that sees only real
> passages of his. Do not draft the words in this session from the voice rules below, and do not polish what the
> writer returns: on the blind bench, rules in the writer's context made Claude easier to catch (92% against 82%).
> The voice rules below remain as background for the content plan and for the final read. Format, length, cue and
> offer rules in this skill still apply in full.

The full guide is `.claude/skills/_shared/DAN-VOICE.md` (with `_shared/voice/sales.md` for letters and VSLs).
Read it before deciding a line is "off voice": lines that look rough (ellipsis beats, a capitalized word, a run-on
sentence, "Listen -") are usually his. The short version:

Short sentences. One-line paragraphs. Ellipses as beats ("How did I do it?…"). ALL CAPS
for a single stressed word. "Guys like us", "regular guys", "dad bod", "slammed",
"stressed out as hell". Dropped "that". The coach is "he". Swearing stays (memory
`swearing-never-cut-never-ask`). Numbers as he writes them ("$1000", "38", "40"). No em
dashes anywhere in anything you write; his hyphen-with-spaces (" - ") is his own device
and stays where he has it.

## When the scripts are final: make the filming documents (Dan, 2026-10-11). Always, without being asked.

Dan: "When we finalize everything, going forward, let's always upload teleprompter documents." A polish pass on
filming scripts is not finished at the last tracked suggestion. It is finished when the documents he films from
exist. "Final" means he has ruled on every tracked suggestion (none pending in the doc) and has said the scripts are
good, or has asked for the filming documents. Then do all of this in the same session:

1. **One teleprompter document per filming set**, words only, built with `/teleprompterscripts` (section v3). The
   sets so far: dark green backdrop, green screen, outside. Ask which set a script is on only if it is not clear.
   **10/23 pool shoot (Dan, 2026-10-20): split by form and length, not by set.** One shoot, one set, so he asked for
   three documents: long form, short form part one, short form part two, "to limit the length of these documents in
   order to not crash the iPad teleprompter app". Keep each teleprompter document short; split a long group in two.
   Plus one Filming document with every filming and editing note together (cues, B-roll list, notes), and the new
   task uploads the teleprompter documents into PromptSmart itself. Handoff: `Handoffs/handoff-20261020-pool-shoot-1023-filming-documents.md`.
2. **No teleprompter script over 50 pages.** A set longer than that is split in two (the build script does it at a
   script boundary). Count the real pages after upload.
3. **Upload each teleprompter document into PromptSmart** (`my.promptsmart.com/scripts`, his Chrome, he is logged
   in). Steps in `/teleprompterscripts`.
4. **A separate B-roll list**, bullets by set, saved in Google Drive only. It is never put in PromptSmart.
5. **If any script reacts to a clip: a reaction clip list**, each link opening at the clip's start time, Drive only
   (Dan asked for one on 2026-10-12; steps in `/teleprompterscripts`).
6. The polished shoot doc stays as it is: it is the editing copy, with every graphic and cue in place.
7. Report the links, the page counts, and which script went on which set.

## Mechanics: edits through the Docs connector (first choice since 2026-10-10)

The Docs connector's `update_doc` writes both kinds: `"writeMode": "EDIT"` types the change in, `"writeMode":
"SUGGEST"` makes a tracked suggestion with its own card. No Chrome and no Find and replace. Tools:
`.claude/skills/scriptfromoutline/references/gdoc_edits/`.

1. `read_doc` saves the doc as JSON. Write the edits in a .py file as `ops = [(section, old, new, 'direct'),
   (section, old, new, 'track'), ...]`.
2. `python3 suggest_builder.py doc.json ops --only direct --show`. It cuts each edit down to the words that differ
   and refuses an `old` that does not match exactly once in its script. Fix every ERROR, read the list, then send
   the batch with `{"writeMode": "EDIT", "targetRevisionId": <the REVISION it printed>}`.
3. `read_doc` again and run `verify_suggestions.py before.json after.json --diff`. Read every changed line.
4. `suggest_builder.py after.json ops --only track`, built from that fresh read, sent with
   `{"writeMode": "SUGGEST", "targetRevisionId": <its REVISION>}`.
5. `read_doc` and verify once more (after a tracked send, "reject-all view equals the doc before" must be True).
   Save both lists as `Docs/COPYEDIT_<doc>_AS_DELIVERED_<date>.md`.

Traps:
- **Dan is often in the doc while this runs.** `targetRevisionId` makes the doc merge the edit with whatever he
  typed since the read, so nothing of his is overwritten. `requiredRevisionId` fails the whole call instead. Send
  within a minute or two of the read, and never send with no revision id at all: stale offsets land in the wrong place.
- Text Dan typed has curly apostrophes and the builder keeps them.
- A missing space after a period may be a soft line break he typed (`\x0b` in the JSON): look before "fixing" it.
- **When `read_doc` is too large to save (2026-12-03).** A VSL-length doc returned 122,507 characters and the
  session could not store it, so the builder had no JSON. Read the text with the Drive connector's
  `read_file_content` and send every edit as `replaceAllText` (`matchCase: true`): the find string is the differing
  words plus the shortest anchor that occurs once in the doc. `writeMode: SUGGEST` makes each one a tracked
  suggestion (tested: 19 of 19). No revision id is needed because nothing is index-based. The reply's
  `occurrencesChanged` must equal the planned count for every request. A suggestion cannot be withdrawn through the
  connector, so make every tracked find string unique before sending. An added sentence strikes and re-inserts its
  anchor, so keep that anchor to a few words. Verify with one more `read_file_content` (new text, then old text).
- A paragraph inserted as a suggestion is one card however long it is. Inserted text takes the format of the
  character before it. A moved line is not worth an edit; name it in the chat report.

## Polishing scripts, not sales copy (first run 2026-10-10: 81 of 90 accepted)

A filming script is spoken, and most of it has already been through his hands. So:

- **Find out whose line it is first.** Curly apostrophes are his typing. In his lines fix only what is on the
  straight-in list: a typo, a dropped word, a missing period, a misspelled name. Leave his loose grammar ("Here's
  the 9 exercises"), his conjunctions and his missing articles (DON'T 11).
- **Change a Claude line only for a tell his own lines do not share.** Count the phrase in his typing and in the
  rest of the same doc before touching it. On the 10/17 doc: "every single" 0 in his lines against 14, "I've got" and
  "you've got" 1 against 14, so those went to "every" and "I have". "Here's", "actually", "exactly" and "right now"
  ran at his rate or below it, so they stayed.
- **Put a fragment back into a sentence** ("No food." "Too hard? Do them from your knees." "Same wake up, same
  workout."), and turn a colon reveal ("Here's what most guys don't realize:") into the plain statement. All
  accepted, all tracked (new wording).
- **Do not smooth, vary or tighten.** That is what gets a draft caught (`_shared/DAN-VOICE.md`). No new sentences.
- Hooks, facts, numbers, the order and anything he rejected in an earlier round are not touched.

DON'T, from his 6 rejections and 3 rewrites (numbering continues the list above):

10. **Don't touch a hook he has left in place, even one Claude wrote.** "Some celebrities on Ozempic look
    incredible. Others look sick. The difference isn't the drug. It's what they did while they were on it." was
    offered as one plain sentence and he kept the original. He rewrites the hooks he wants changed himself.
11. **Don't change the small words in a line he typed.** "But it can be hard to lose your love handles" to "And it
    can be hard..." and "during commercial breaks of a football game" to "during the commercial breaks..." were
    both rejected.
12. **Don't fold a short tag sentence into the one before it.** "...and 1 ab exercise. 3 sets of each." and "At 25%,
    your belly still sticks out in a shirt. You don't have muscle definition anywhere." stayed as two sentences.
    Other merges were accepted, which is why a merge is always tracked and never typed in.

13. **A sentence repeated inside a recap or "why this works" block stays (note, two data points).** 10-14: the tricep
    closer that repeats the opener, cut rejected. 10-20: "Your back muscles are the muscles that pull your shoulders
    back", said in the opening and again under "So why does this work?", cut rejected; the two back-to-back repeats in
    the same beat (5 Muscles abs, Posture stretch) were accepted. He restates the mechanism on purpose when he sums
    up. Cut a repeat that sits next to its twin; leave one that opens a recap.
14. **Never slip a hedge ("can" instead of "will") into VSL copy (2026-12-02).** Suggesting "you can start feeling
    smoother digestion" in place of "most people start noticing" was accepted for the "you / feeling" shift, and Dan
    immediately changed "you can" to "you'll". Sell with certainty.
15. **Don't cut a section-closing trust/quality reinforcement just because it appeared earlier (2026-12-02).** Even
    after accepting an upgraded USA/FDA-registered/GMP paragraph in the product reveal, Dan rejected cutting the
    closing USA/GMP reassurance at the end of the 31-ingredient breakdown. Same family as DON'T 13: closing trust
    anchors stay.
16. **Don't rewrite multi-sentence Dan-typed empathy/story blocks into copywriter slang or cut his concrete decision
    and payoff beats (2026-12-02).** On his All American Greens draft, he accepted tight single-beat upgrades and
    cutting redundant story setup, but rejected rewriting his 70-word symptom paragraph ("catch every bug going
    around... don't have the gas") and kept his personal decision ("After I turned 40, I decided...") and concrete
    payoff ("eating a bit of these five detox foods each day" over vague "what you're about to learn"). Keep edits
    on his typed paragraphs minimal and surgical.
    Second data point 2026-12-03: "This was me back then." (the line beside his own before photo) to "This is what
    I looked like." was rejected, though "back then" meant his twenties two lines earlier. A consistency quibble is
    not a reason to reword a story line he typed.
17. **Don't add a spoken line that carries a new number or comparison he did not write (note, 2026-12-03).** "That's
    over 70% more wheatgrass than the people in that study were taking." (6,000 mg against the study's 3.5 g, correct
    math) was rejected. Facts and numbers are his to add; a new line is only worth offering when it adds no fact (the
    accepted bridge "But you won't pay anywhere near that."). If the script holds an unused number, say so in the
    chat report instead.
18. **Google Ads softening does NOT mean diluting his core detox mechanism or food-villain lines into FDA boilerplate (2026-12-06).**
    Even when Dan explicitly asks to track-suggest softening risky Google Ads claims, target ONLY direct weight/fat-loss
    promises ("lose weight", "losing fat"), drug/treatment claims ("cause a big drop in appetite", "way more relief"),
    and absolute "make you unhealthy" causation. Never replace "toxins", "flush toxins out", "detox your body", or
    "support your liver" with "support your body's natural detox" or "everyday buildup" (10 of 10 rejected on the
    2026-12-06 short ads, and on the one weight-loss line he accepted he put "toxin" back in). Leave food-villain alarm
    phrases ("toxic for your body", "toxic endocrine disruptor"), conversational superlatives ("one of the most
    powerful... in the world"), and taste guarantees ("I guarantee you'll love the taste") at full strength.
19. **Don't trim intentional personalization repetition in quiz ads (2026-12-06).** On both quiz ads (Ads 4 and 11), Dan
    rejected cutting repeated "personalized detox plan", "built just for you", "Once you take the quiz", and "for your
    individual body" (3 of 3 rejected, and on a 4th card he kept "for your individual body" and accepted only trimming
    a third "personalized" to "plus a custom smoothie recipe"). Same family as DON'T 13 and 15: repeating the quiz
    payoff is deliberate persuasion, not filler.

## Cutting a script to length (first run 2026-10-13: 22 of 29 cuts accepted)

Dan asked for the 19 reaction shorts to be cut to 66 seconds with the clip. Whole sentences only, every cut tracked.

- **A leftover draft line that repeats a paragraph he wrote: cut it.** 9 of 9 accepted (straight apostrophes mark
  the draft, curly ones his typing).
- **His own lines: 13 of 20 accepted, 2 replaced by a shorter line of his, 5 put back.** What he put back:
  - short emphasis tags he had just typed ("And you should too." "As in, you should start them right now." "That's
    hard for a lot of people to believe."). Same family as DON'T 8 and 12: they are weight, not filler.
  - the instruction said again at the close ("Just up your Zepbound dose, and you can lose all the weight you want.").
    That is the takeaway, not a restatement.
  - the other half of a contrast ("If you're not fasting, then you'll probably have to eat a small, low calorie dinner").
- **What he cut himself to make room:** a study statistic (the finasteride numbers) and a proof-by-crowd line ("Terry
  Crews does it, I do it, and literally millions of other men are doing it too"). He gives up outside proof before
  his own instruction or emphasis. So cut a quoted study or a second proof before a line that tells the viewer what
  to do. His own numbers (doses, pounds, days) stay.
- **A cut that removes a payoff he wants comes back shorter, in his words.** "And at the same time, you'll actually be
  training a deep ab muscle that makes your belly bulge out less." became "And vacuums will actually make your belly
  bulge out less." Offer the cut and expect this; never write the short version for him.
- **The sentences he typed in his most recent pass are the last to cut.** All five he put back were from the edit he
  made that afternoon.
- **He may leave a script over the limit on purpose.** After his rulings three ran 68 to 72 seconds. Re-count, give
  him the list once, and do not cut again unasked.
- Tool for the sends: a plan of `('sent' | 'para', script, text)` cuts turned into `deleteContentRange` requests,
  highest index first, sent in one call with `writeMode: SUGGEST` and `targetRevisionId`. A whole paragraph takes the
  blank line after it. Verify with `verify_suggestions.py` and re-count the accept-all view.

When he agrees a line is off but the fix needs new words, he tends to write his own: "for almost none of his money"
was offered as "for almost no money" and became "without spending anything"; "Let's start with abs. I have three."
became "Let's start with my three favorite ab exercises." Offer the plainest version and expect it to change.

## Mechanics: Google Docs suggestions from Chrome (fallback)

Use this only when the Docs connector is not connected.

- **Suggesting mode:** click the mode control at the top right of the toolbar ("Editing"),
  choose "Suggesting", zoom on the control and read the word before any edit.
- **Every edit goes through Find and replace, with MINIMAL diff spans (Dan, 2026-12-02).** In Suggesting mode each
  Replace becomes a suggestion with its own accept/reject card, and "Replace all" makes one grouped card. **Always trim
  `FIND` and `REPLACE` down to only the exact words that differ** (plus the shortest unique anchor needed for `1 of 1`)
  before running Find and replace. NEVER pass two or three full sentences when only a few words inside changed (split
  distant tweaks in one paragraph into separate minimal replacements). Per edit: click the Find field, cmd+a, type the
  minimal find string, wait a second, zoom on the counter and confirm "1 of 1" (or the expected count), click the
  Replace field, cmd+a, type the minimal replacement, click Replace. Six to fourteen edits per browser batch is stable
  (stage larger batches in a JSON file so prompts never truncate).
- **Open the dialog from the Edit menu, then confirm it is open before typing.** The
  cmd+shift+h shortcut fails silently when focus is not in the document body. On the first
  run it failed once, so the next "click Find field, cmd+a, type" landed in the doc:
  cmd+a selected the ENTIRE document and the typed text replaced it (as a suggestion).
  Recovered with cmd+z, one step at a time, clicking into the doc body before each undo
  because focus drifts to the suggestion card. Never batch a cmd+a after an unverified
  dialog open. Never type into the doc body except for the single case below.
- **Paragraph breaks** cannot be made through Find and replace. Find the text that should
  end the paragraph, close the dialog with its X (the match stays selected), press Right,
  then Return. Verify with a screenshot.
- **Find ignores suggested-deleted text**, so after a replacement the counter shows 0 of 0
  for the old string; use that as confirmation.
- **Case-only replacements register** ("A Personalized" → "A personalized").
- **Literal asterisks in the Drive export are formatting escapes**, not characters in the
  doc. Search for `**` before assuming a typo.
- **Verification** is the Drive export: each pending suggestion appears as
  `new textold text` back to back. Count them against the plan.

## The chat report

Dan does not see the tool calls. The report is what he reads before opening the doc.

1. The two counts: how many edits went straight in, and how many are tracked for him. Say the direct edits were
   checked with a before and after diff of the whole doc.
2. What is tracked and why it needs his eye, in one line per kind.
3. Three short groups with two or three examples each: claims rules applied, typos and
   inconsistencies, tightening in his VSL language. State that no em dashes were introduced.
4. "Left alone for your call": at most three items, one line each (a VSL line the claims
   rule would flag, a placeholder still in the doc, an unverifiable story). Never a
   compliance lecture.
5. Anything that went wrong and how it was recovered, in one line. He would rather hear it.
6. The doc link, and where the suggestion cards are (right margin, or Tools > Review
   suggested edits).

## Calibration log

| Date | Doc | Changes | Accepted | Rejected / re-edited | What moved into the rules |
|---|---|---|---|---|---|
| 2026-09-29 | Sales letter: AI Got Me Abs at 40 (draft v1) | 46 | 37 | 9 | DON'T 1 to 9 above; the seven claims edits confirmed |
| 2026-10-10 | 10/17 shoot doc, 43 filming scripts (`1gt8Fi_wUaNaksa8sAdMoBvcdlBhZLek82EpBr-leq-0`) | 90 | 81 | 6 rejected, 3 rewritten | DON'T 10 to 12; the straight-in and tracked lists. List and result: `Docs/COPYEDIT_1017_SHOOT_POLISH_AS_DELIVERED_20261010.md` |
| 2026-10-11 | Same doc, "10 Exercises" script rewrite (first run under straight in or tracked) | 46 direct, 5 tracked | pending | pending | `Docs/SCRIPT_10_EXERCISES_REWRITE_AS_DELIVERED_20261011.md`. Next session: read the doc, see what he changed back, fill this row |
| 2026-10-13 | Teleprompter 2, 19 reaction shorts (`1KvL0_IilRCxlofnY5luTfRvjiseGGpGGXU4sAsjbgzQ`): cut to 66 s with the clip | 0 direct, 34 tracked (29 whole-sentence cuts, 5 one-word fixes) | 22 cuts and all 5 fixes | 5 cuts rejected, 2 cuts replaced by a shorter line of his own | "Cutting a script to length" below; simple fixes are never tracked, whatever else is. `Docs/COPYEDIT_1017_REACTION_SHORTS_66S_AS_DELIVERED_20261013.md` |
| 2026-10-14 | Teleprompter 3, 11 outdoor shorts (`1yc2xg1sG4lTncvcAmkA17SN-JZnQSsbB9Q-fpEbXotg`), all still Claude's draft | 7 direct (hyphens, "every single"), 9 tracked (4 merges, 5 repeat-sentence cuts) | 7 as written, plus 1 rewritten in his words ("sit down with good posture") | 1 rejected: cutting the tricep closer that repeats the opener | `Docs/COPYEDIT_1017_OUTDOOR_SHORTS_AS_DELIVERED_20261014.md`. Next session: read his rulings, fill this row |
| 2026-10-18 and 10-19 | Gym Shorts Scripts, 27 shorts for the 10/23 pool shoot (`11nUmri621xbb7K44Wxan7IAljK2mJeizDFCRgK752AA`), after Dan's own edit pass | 48 direct (typos, hyphens, word counts, filming lines matched to his rewrites), 4 tracked (2 repeat-sentence cuts, 1 more cut, 1 "First," fix) | all 4 tracked accepted, all 48 direct stood (read 2026-10-20) | 0 | Opener lessons went to `_shared/HOOKS.md` (he rewrote 23 of 26 openers). Two soft line breaks of his looked like missing spaces: left alone. `Docs/COPYEDIT_GYM_SHORTS_1023_AS_DELIVERED_20261018.md`, `..._20261019.md`. Next session: read his rulings, fill this row |
| 2026-10-20 | Same doc, the seven 10/23 pool long-forms, after Dan's 10/20 line edits (Fable 5.1) | 29 direct (13 "every single", 5 hyphens, 1 period, the leg-press count and two cues matched to his edits, 7 word counts), 5 tracked (3 repeat-sentence cuts, 2 double-introduction fixes) | 4 of 5 tracked, all 29 direct stood. Dan: "these edits were all pretty good" | 1: cutting the posture mechanism sentence repeated inside the "So why does this work?" recap (DON'T 13 note) | "I've got" left alone: his own 10/20 line uses "you've still got", so the tell is his here too; count his lines before swapping. `Docs/COPYEDIT_POOL_LONGFORMS_1023_AS_DELIVERED_20261020.md`. Next session: read his rulings, fill this row |
| 2026-11-10 | Great Again T VSL, Dan's own draft (`1CmK7ZG45x-p7mXATjvlWzuUpvlr7AQMHUbiQcdMYCFI`), light pass (Fable 5.2) | 22 direct (typos, dropped and wrong words, 3 periods, age-related hyphen, $67 a month, SixPackAbs.com, cue spellings, on-screen label numbers put in spoken order), 5 tracked (a " - " inside a list to a comma, "like those that studies show", "pumpkin extract" to "pumpkin seed" from the label, two "XX%" blanks to "31%") | all 5 tracked accepted, all 22 direct stood. Dan: "excellent job with the edit... all the ones you put in line definitely make sense" | 0 | Light pass on his own writing works: fix errors only, track anything worded. He then asked for a bolder style pass (next row). `Docs/COPYEDIT_GREAT_AGAIN_T_VSL_AS_DELIVERED_20261110.md` |
| 2026-11-10 | Same doc, bold style pass (Fable 5.2), asked for at least 10 riskier edits | 0 direct, 26 tracked (7 repeated openers and words, 12 flat or wordy lines, 6 CTAs and transitions, 1 dash) | all 26 accepted ("I accepted, I believe, every edit") | 0 | v3 BE BOLD rule above: bold layer by default, 25 to 40+ tracked on a VSL; Fable for copy edits. Final script saved to `.claude/skills/dan-copywriting/examples/` |
| 2026-11-11 | Great Again T upsell winners, 4 scripts (`1lOl-CdLLIkvMQmECAmHz2WmrHfbpDOzxMuKlTMtXRcc`), after Dan's 13 hand edits; bold pass, Dan asked for at least 20% rejectable (Fable 5.2) | 0 direct, 57 tracked (slang and filler out, flat lines sharpened, repeated openers, CTAs strengthened, 3 new lines: a discount line, what creatine is, "even if you haven't trained in years"; 3 Abs By AI signs rewritten for a man doing nothing; second funnel warning softened) | pending | pending | `Docs/COPYEDIT_GAT_UPSELL_WINNERS_AS_DELIVERED_20261111.md`. Next session: read his rulings, fill this row |
| 2026-11-12 | Great Again T ad outlines, 19 final ad scripts that won the blind tests (`1i_8S6ZkMDMdh17jSYe7K4JJmPNaXwnR-tGXhXhkZYU0`), bolder pass with more typed straight in at Dan's request (Fable 5.2) | 29 direct (fragments joined, doubled words, repeated openers, unclear referents, a tense slip, two hedges, the L05 left and right plate cue made screen-side, VSL and S21 wording), 24 tracked (deadline added to three last CTAs, misfit style markers cut, L23's hedged answer replaced with his S21 answer, L20 disease names cut, L17 credential matched to his standard one, flat lines sharpened) | 22 of 24 tracked accepted, all 29 direct stood (read the same day) | 2: the L20 cut of the disease names (his VSL sentence "low T can increase your risk of cardiovascular disease, your risk of diabetes, and your risk of passing away at an early age" stays in ads; do not suggest cutting it again), and L07 "But just trying to eat fewer calories or less fat doesn't work" (his wording, tightening rejected) | v4 rule above held: no direct rewording was changed back. He then set the talent intro standard (in `/dan-copywriting`). `Docs/COPYEDIT_GAT_AD_OUTLINES_AS_DELIVERED_20261112.md` |
| 2026-11-12 | Next Shoot Filming Scripts, 29 content scripts written by Claude from Dan's edited outlines (`1y9hR6wV0Sj7PEVZbfL6bsV_WTD48W8N8RjUfW6bwcI4`), deadline run with eight parallel planning passes (Fable 5.2); six long reactions left for later | 56 direct ("every single" and "really" out, fragments joined, colon reveals after "Rule number" made periods, hyphens), 67 tracked ("here's the thing" style lead-ins cut, repeat sentences cut, flat lines tightened) | 62 of 67 tracked accepted (61 as written, 1 reworded by him: the retatrutide line in C02), all 56 direct stood (read the same evening) | 5: three lead-ins that set up a real reveal, one merge of a short punch sentence, one cut of an emphasis line (quoted in v5) | A direct edit was kept direct only when it added no new word beyond and/or/because/but/so; anything else was tracked. `Docs/COPYEDIT_NEXT_SHOOT_SCRIPTS_AS_DELIVERED_20261112.md`. v5 rule above came from this run |
| 2026-11-12 | Same doc, the six long reactions (D04, D05, D07, D09, D10, D15), "ship it" run: Dan had no time to review (Fable 5.2) | 48 direct, 0 tracked; 26 of 74 planned edits dropped as doubtful; 8 clip codes that a writer had typed in capitals put back to their real case | not reviewed by him (his instruction) | n/a | v5 "ship it" rule. `Docs/COPYEDIT_NEXT_SHOOT_SCRIPTS_AS_DELIVERED_20261112.md` |
| 2026-12-02 | All American Greens VSL Script (`1ou_totUDpxO4OIijJZfjtDGxpiEIfpHvxBQuSdpexNg`), aggressive VSL polish + story shortening (Gemini 4 Neon High in Antigravity) | 31 direct (typos, grammar, leftover `[NOTE 6/7/8]` & `[CLAUDE...]` tag, `about a minute` -> `seven seconds`, `All-American` -> `All American`, `wheat grass` -> `wheatgrass`, `Testimonials` -> `[TESTIMONIALS]`, broken `is...NO` link cleared, 7 `"every single"` -> `"every"`), 49 tracked (story shortening, 2 claims fixes, $150/$140 math fix, unanswered "calories" FAQ fix, duplicate USA/GMP cut, 6 PubMed-jargon translations, emotional/persuasion punch) | all 31 direct stood (100%); 33 tracked accepted as written + 5 accepted with Dan's tweaks (77.6% adoption). Dan: "Overall excellent job with this edit... made a lot more human-sounding language and removed a lot of the AI tells" | 11 rejected (4 story pivot/promise cuts, 3 Dan-typed empathy rewrites, Corvette "flushes the system", "Forget choking down", "loophole" for "trick", duplicate USA/GMP cut); 5 tweaked (e.g. `"you can start feeling"` -> `"you'll start feeling"`, kept `"We found"` with `"crisp, refreshing"`) | v6 MINIMAL TRACKED DIFFS rule (never strike out 2-3 full sentences when only 1-3 words change) + DON'T 14-16. `Docs/COPYEDIT_ALL_AMERICAN_GREENS_VSL_AS_DELIVERED_20261202.md`; finalized VSL saved to `.claude/skills/dan-copywriting/examples/all-american-greens-vsl-final-20261202.txt` |
| 2026-12-03 | Same doc, second pass one day after the Neon pass and Dan's rulings (Fable 5.2) | 12 direct (3 "greens drinks" to his "green drinks", "3 to 4 days", an unclear "this", a dropped word, a tense slip, a doubled "dime", "daily" to "every day", shop to store), 19 tracked (4 "guys" to "people" from his 12-02 audience note, 2 clarity fixes where a line said the wrong thing, 3 jargon cuts, a hedge, 3 repeated phrases, a price-drop bridge, 1 new line using the 6,000 mg against the study's 3.5 g) | all 12 direct stood (100%); 17 of 19 tracked accepted as written (89.5%), 0 tweaked. Dan: "Excellent job overall. I think I accepted every edit. You're getting real good at these copy polishes." (the doc shows 2 rejections) | 2 rejected: T1 "This was me back then." to "This is what I looked like." (his typed line beside his before photo); T15 the added line "That's over 70% more wheatgrass than the people in that study were taking." (new spoken line with a new number) | Nothing he rejected on 12-02 was offered again; lines matching his Great Again T VSL word for word were left alone. `read_doc` was too large to save, so edits went as `replaceAllText` (see "When read_doc is too large"). `Docs/COPYEDIT_ALL_AMERICAN_GREENS_VSL_PASS2_AS_DELIVERED_20261203.md`. Rulings read 12-03 by diffing the pre-pass read against the post-ruling read: no changes of his own. Lessons: "2026-12-03 second-pass lessons" under v6 and DON'T 17 |
| 2026-12-03 | All American Greens Sales Letter, Draft v1 (`1qmhlQGG4jsJUMmziHQ-x4VBmBZC6HD17PQsXR5H2k5g`), body is the twice-polished VSL word for word; Dan asked for confident edits in plus risky promises softened for Google Ads (Fable 5.2) | 5 direct (2 "Cancel any time" to "anytime", a study card note, 2 internal notes), 6 tracked softenings ("You just need to eat" to "It all starts with eating", "with chronic indigestion" cut, "got real relief from" to "had less", "significantly improved" to "supported", "healthy" before cholesterol, "Doctors And Scientists Believe That" out of a subhead) | all 5 direct stood; 4 of 6 tracked accepted as written, 1 reworded by him, 1 rejected. Dan: "I'm really happy with how you did this" | 1: taking "Doctors And Scientists Believe That" out of his subhead (an authority line is not a risky promise; leave his subheads alone). Reworded: he kept who the study was on, in plain words ("247 adults with chronic indigestion" became "247 adults with bloating and digestive problems", not "247 adults") | `Docs/COPYEDIT_ALL_AMERICAN_GREENS_SALES_LETTER_AS_DELIVERED_20261203.md`. Regular pass found almost nothing, as expected on a third pass; not padded. Verify suggestions with a Word export (w:ins / w:del); the plain-text export hides them |
| 2026-12-03 | All American Greens Upsell Scripts 1 to 4 (`12qNO_rkH_x1r4cFxDUh7WW0Zv4Wez-rUE3P7fOUOWtk`), four contest-winner scripts, about 6,650 spoken words, Upsells 1 to 3 mostly ported from the filmed Great Again T upsells (Fable 5.2) | 27 direct requests, 31 changes (hyphens, button wording, 2 non-ported "every single", repeated words, spoken "milligrams", a colon reveal, dropped and doubled words, ellipsis spacing), 12 tracked cards, 10 changes (4 jargon to plain, 2 lines that said the wrong thing: toxins "in busy schedules", an "FDA-registered batch"; his Great Again T line restored; a new fragment run joined; "under $25 a bottle" tied to the six-bottle price) | all 31 direct changes stood (100%); 12 of 12 tracked cards accepted as written (100%), 0 tweaked. Dan: "Excellent job again. I think I accepted every suggestion." (the doc agrees) | None | About 1 edit per 160 spoken words, not padded; ported lines and their fragment runs left alone. **Trap: two passes landed on the Doc.** Dan answered in a side chat (/btw); a side chat is a copy of the session and ran the whole pass, then the main chat sent its own. Nothing was edited twice only because 6 finds matched nothing. Before any send, and again after a wait for Dan, re-read the Doc: pending cards or already-fixed lines mean another pass ran, so reconcile first and send only what is left. A reply of 0 `occurrencesChanged` is a reason to stop and read, not to retry. `Docs/COPYEDIT_ALL_AMERICAN_GREENS_UPSELLS_1_4_AS_DELIVERED_20261203.md`. Rulings read 12-03 by diffing the post-send read against the post-ruling read: no changes of his own. Lessons: "2026-12-03 upsell scripts lessons" under v6 |
| 2026-12-05 | All American Greens Selected Ad Scripts, 11 ads (`1o3oRtuBoUVyCPlR79hB9xWwwO33gEOROqWgbz_iA2XE`), stitched contest winners with Dan's own rewrites, about 5,000 spoken words; brief `Contest/copy-contest-aag-ads-20261204/closeout/COPY-POLISH-HANDOFF.md` asked for a join pass and all props made green-screen gestures (Fable 5.2) | 107 direct requests, 114 changes (about half are filming directions: props to gesture plus POST action, both perspectives on every left and right, gummy and Corvette sides corrected, live Dan between before and after photos; spoken: typos, the "five more" count, "every single", study jargon to plain words, "exposure" to his "toxin", a repeated reveal cut), 21 tracked requests, 22 cards (ad 10 hook anchored to the empty-pan mistake in 4 linked cards, 5 walk-back or disclaimer cuts, 2 "in just a minute" promises moved to the next video, title 93% to 9 Out Of 10, ad 4 opener back to his outline, ad 2 hook tail to his outline wording) | pending | pending | `Docs/COPYEDIT_ALL_AMERICAN_GREENS_ADS_AS_DELIVERED_20261205.md`. Next session: read his rulings, fill this row. Method note: diff each ad's contest base against the selected final first (`selected-source.json`) to see which lines Dan typed; a fresh agent read of the post-edit text before the tracked send caught 3 things worth changing in the tracked set |
| 2026-12-06 | All American Greens Selected Short-Form Ad Outlines, 11 scripts (`1PB2phm317rVqOzadq9eU4AwIUsiODIa1o24gXBiXNUE`), ~1,616 spoken words, all Dan's own short drafts; requested direct fixes, CTA switch to "Tap the button below", standardized green-screen cues, runtime check under 70 s (all ran 33 to 52 s, zero length cuts), and tracked Google Ads claim softenings (Gemini 4 Neon High) | 74 direct (35 spoken typos/hyphens/missing periods/dropped words and "Watch Now"/"Take Quiz" to "Tap the button below", 38 standardized green-screen cues with dual left/right directions and POST actions, 1 Heading 1 format), 33 tracked cards across 35 locations (20 Google Ads softenings, 12 voice/clarity/repetition tightens, 1 missing closing CTA) | all 74 direct stood (100%); 13 of 33 tracked cards (15 of 35 locations) accepted as written + 2 accepted with Dan's tweaks | 17 rejected, 1 rewritten by Dan (Ad 9 hook and pivot). Accepted 100%: weight/fat-loss softenings (3/3), appetite/relief/unhealthy/benzene study softenings (4/4), "consuming" to "getting"/"drink" (3/3), repeated recipe CTA cut (3/3), logic/stat/CTA catches (3/3). Rejected: diluting "toxins"/"flush toxins out"/"detox your body"/"support your liver" into "support your body's natural detox"/"everyday buildup" (10/10), softening food-villain phrases ("toxic for your body", "toxic endocrine disruptor") or "in the world" / taste "guarantee" (4/4), cutting quiz personalization repeats ("personalized detox plan", "for your individual body", 3/3) | Added DON'T 18 (Google Ads softening boundary: never dilute core detox mechanism or food-villain lines into FDA boilerplate) and DON'T 19 (keep quiz personalization emphasis). `Docs/COPYEDIT_ALL_AMERICAN_GREENS_SHORT_ADS_AS_DELIVERED_20261206.md`; finalized scripts saved to `.claude/skills/dan-copywriting/examples/all-american-greens-short-ads-final-20261206.txt` |

After every run: add a row, and if a rejection reveals a new category, add it to DON'T with
the before and after text. Three rejections of the same kind become a rule; one is a note.
