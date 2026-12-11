---
name: dan-copywriting
description: "Write sales material in Dan Rose's voice from his own work and accepted edits. Use for “write the VSL,” a sales letter, landing page, ad script, offer, pricing, close or sales email. Check the outline first. Excludes organic scripts, final polish and all Codex writing."
---
For Abs By AI, first read `Docs/rules/copy-and-scripts.md` from the project root.

## When to use

Write sales copy the way Dan Rose writes it: VSL scripts and sections, sales letters, ad scripts, sales emails,
landing page copy, offer and price sections, FAQs and closes. Trained only on copy Dan wrote himself (plus Claude
edits he accepted), so a blind reviewer cannot tell his copy from this skill's. Use whenever Dan asks to write,
draft or extend any sales copy or a section of it, even if he doesn't say "/dan-copywriting". Replaces the retired
/scriptwriting skill and the scripting step of /vsl-outline (2026-11-10). Content video scripts are
/scriptfromoutline; polishing finished copy is /copy-edit; finding what the winners do is /vsl-outline research.


# Dan Copywriting

## December 1, 2026 update: section contests

**Updated 2026-12-03: contests now run with two writers on two models, each in a different winner's style (see `.claude/skills/copy-contest/SKILL.md`). The four-writer setup below is history.** Dan adopted `$copy-contest` after the All American Greens drafts substantially improved, especially Neon. Use `.claude/skills/copy-contest/SKILL.md` for new VSL contests: Dan writes the outline and verbatim opening after reading the research brief; Fable, Opus, Neon and Astra compete on the remaining sections; Dan picks, mixes or requests revisions; the chosen sections are assembled without a silent rewrite. This supersedes the older blanket exclusion of Codex from sales copy and the requirement that Dan write every transition/offer/close. The historical feedback below remains useful. Read the new skill's `references/contestant-learning.md` before writing an Astra entry.

Built 2026-11-10 after Dan rejected every AI-written Great Again T VSL ("AI slop ... it would lose all my money") and
then wrote the VSL himself. His verdict on the models: "you are substantially better at editing than you are at
original writing." This skill writes by copying HIS moves, section by section, from copy he wrote. It is the first of
several copywriter skills Dan plans (one per copywriter or company).

**The goal:** a blind reviewer cannot tell which piece Dan wrote and which this skill wrote.

## The training set (read before writing anything)

Only text Dan wrote, or Claude edits he accepted, goes in `examples/`. Never an AI draft he did not approve.

1. `examples/great-again-t-vsl-final-20261110.txt`: **the reference VSL** (5,211 words), Dan's own draft plus the 53
   Fable copy edits he accepted. Read the section you are writing in full before writing it.
2. `examples/all-american-greens-vsl-draft-20261201.txt`: his stitched All American Greens draft (2026-12-01),
   picked passage by passage from three AI entries plus his own lines. Its section lengths show how long he lets a
   price, guarantee and FAQ run. It is not yet fact-checked.
3. `examples/all-american-greens-upsells-1-4-final-20261203.txt`: the four All American Greens upsell scripts
   (prepaid packs, a stacking product, a second product, the app), final after his 2026-12-03 review. The model for
   any upsell video: congratulate, name the gap, the reveal, the offer with its reason why, guarantee, two choices.
4. `.claude/skills/_shared/voice/passages-conversion.md`: his earlier sales letters and launch videos, verbatim
   (the "AI Got Me Abs at 40" letter is the same audience).
5. `.claude/skills/_shared/voice/sales.md`: notes on his sales voice.

## The method

1. **Start from Dan's outline or brief, and add nothing.** No extra items, lists, sections or length targets. A promise
   the outline never pays off stays a tease. No outline: ask Dan for one (AGENTS.md, outline first).
2. **Model Dan himself, section by section.** For each section, open the matching section of the reference VSL (map
   below) and reproduce its moves, its order and its sentence shapes with the new product's facts. Swap facts, keep
   his structure. This is the "swipe and swap" method, with Dan as the source.
3. **Proof sells the bottle.** Every food, nutrient or study builds up an ingredient that is in the product. Pick the
   counterintuitive example the prospect does not already know (potato beat protein shakes; orange juice is common
   knowledge and reads as "repeating YouTube").
4. **Keep his length per section.** A section runs about as long as its twin in the reference. Never pad.
5. **Check the draft against "Never" below**, then give it to Dan. After his edits, diff his final against the draft,
   add what he changed to `examples/LOG.md`, and save his final text in `examples/`.

## Section map of the reference VSL (the moves to copy)

| Section | Dan's moves and lines |
|---|---|
| Hook | Props held to camera, three "eat more of this...and less of this" pairs. No intro, no name. |
| Deep hook | The promise ("you'll feel like a new man in just a few days"), "it isn't just my opinion", "Scientific studies have proven", studies linked below the video. |
| Empathy | "If you're watching this right now, it's because you're a guy who..." then three pains: belly and strength, energy for work and family, love life ("your body was just tapped out. That one is brutal"). |
| Cause | "It isn't your fault. This happens to all men as we age, and it's caused by..." High T versus low T, side by side. |
| Stakes | "And here's the bad news..." 1% a year, "worse and worse", the health risks, two stats with a study card. Then "But here's the good news..." |
| Story | Credential first ("we helped over 4.4 million men"), "Here's what I looked like...", loss told as loss, "I didn't give up on myself", the experts, the research, "everything changed for me", after photos, life now, "it's not your fault" again, "without resorting to drugs or needles". |
| Proof examples | "Let me show you what I mean. Take eggs." One study told as a two-group story, then "That's why I told you to eat more of this, and less of this." The surprise: "Here's a swap that's going to surprise you." ... "That's right. A potato." |
| Teaching beat | "And this is the most important thing I want to teach you today." Nutrients beat foods. Oysters work because of zinc. Only nutrients in the formula. |
| Escalation | "But food is only one way... and it's actually not the most powerful." "Did you know that there are also certain herbal ROOTS..." Each root: where it grows, who used it, one to three studies at a sentence each. |
| Bridge | "But it wasn't a complete solution." Diet too strict for a man with a business and family; the roots are not in food; supplements he found had problems; so he formulated his own. |
| Reveal | "It's called Great Again T." Who it is for, "make your body great again". Why it is better: dose against "other supplements" (400 mg tongkat versus 100 to 200; 50 mg zinc versus 10 to 20), ingredient count, "seven seconds a day ... No needles. No prescription. No doctor's waiting room.", made in the USA, "the testosterone booster I take myself, every single day". |
| Future pacing | "think about what this actually looks like in your day-to-day life": alarm, pants, 2 p.m. crash, gym, work, drive, then the love-life joke ("your wife might appreciate it even more than you do"). "That's what it feels like to be a new man." |
| CTA run | CTA, three "Imagine..." lines, CTA. |
| Price | "And I won't lie - quality like this doesn't come cheap." Premium sourcing against "a sketchy Chinese sweatshop". Anchor ($97, "less than the price of dinner and a movie - or a tank of gas for your truck"), "Many men just like you have paid...", then the deal (first month free, just shipping; then $67 a month, 31% off), why the discount (effects build over months), "Dabblers who just want one bottle ... pay the full $97." |
| Risk reversal | "Still here?" "I'm reaching into my own wallet", "almost every man who tries Great Again T loves it", the guarantee told as a story ("Let's say you try it, you love it..."), a full YEAR. |
| FAQ | "Still here? Maybe you have a final question..." Each answer opens "Some men have asked me..." and ends on the sale. |
| Close | Recap of the deal, "I guarantee you'll love it, or you don't pay", "Many men just like you have changed their life... And now, it's your turn.", the strongest CTA last. |

## Dan's style (from the reference and his feedback)

- **One man, talked to directly:** "you", "guys like us", "men our age", "your wife", "your love life", "your truck".
- **Confident claims stated as fact:** "Scientific studies have proven", "the king of natural testosterone boosters",
  "Your body literally cannot make testosterone without zinc." Never hedge; never add caveats (he adds his own
  disclaimers where he wants them, as in the TRT answer).
- **Short paragraphs** of one to three sentences. Question, then answer: "Why am I...? It's because...".
- **His transitions:** "And here's the bad news...", "But here's the good news...", "Let me show you what I mean.",
  "That's right.", "Here's another...", "Still here?", "Now, before I show you how to get it...".
- **CTAs every two to three minutes** once the product is revealed, mostly "Click the button below...", the last one
  the strongest.
- **Concrete and specific:** real numbers, plain comparisons a working man knows (dinner and a movie, a tank of gas).
- **His marks:** the ellipsis beat ("...and less of this"), " - " pauses, ALL CAPS on one stressed word (ROOTS,
  NUTRIENTS, FREE, BIG, YEAR, NO).
- **Studies in one or two plain sentences** plus a `[STUDY ON SCREEN: ...]` cue. Never a lecture.
- **Filming cues** in `[CAPITALS IN SQUARE BRACKETS]` on their own line.

## Never (each one Dan called out)

- Softened or "moderated" wording: "we reached 4.4 million subscribers" instead of "we helped 4.4 million men",
  "I know I experienced some negative changes in my body", "One thing that deserves your attention is...".
- Essay or lecture voice, proof stacked on proof, and sections that drag before the product appears.
- Common-knowledge examples presented as insight.
- Anything the outline did not ask for (the eight-swap list), and proof for ingredients that are not in the bottle.
- Generic AI shapes: "not X, but Y", colon-then-reveal lines, clever literary lines, balanced both-sides framing.
- Em dashes and en dashes.
- **Staccato fragments (Dan, 2026-11-12: "an AI tell ... it sounds like slop").** No runs of clipped one to three
  word sentences: "Clean. Lean. No fat.", "Same workouts. 12 weeks.", "More strength. Less body fat.", "Option one.
  Keep eating...". Join them into full sentences ("They're marketed as the clean, lean choice with no fat"). This
  cuts hardest against the V Shred style, which leans on fragments; keep V Shred's structure, not its chop. A single
  short line he writes himself ("That's right. A potato.", "Same amount of protein.") is fine.

## Writing a VSL contest entry (Dan, 2026-12-01)

VSLs now run as `/copy-contest`: Dan writes the outline and the opening, and Fable, Opus, Neon and Astra each write
every other section. He picks section by section and stitches the winners. First result, All American Greens
(`Docs/ALL_AMERICAN_GREENS_VSL_CONTEST_RESULT_20261201.md`): Dan said "the Neon entry was especially good". Neon
supplied about half of his draft, including the whole back half from the ingredients to the close. Fable won the
teaching sections (why you must detox, the kitchen friction of the two ways, broccoli sprouts, the taste opener).
Opus won the reveal and chlorella. The stitched draft is in `examples/all-american-greens-vsl-draft-20261201.txt`.
To win more sections:

- **Put the strongest true comparison in the spoken copy, with numbers.** Neon's "Some of the biggest fruit-flavored
  tubs on the market only pack 500 to 1,300 milligrams of total greens", its 7,000 mg callout and its "$150 a month"
  juice-bar math all went in. Fable kept the competitor numbers in its notes, and they lost.
- **Write an unconfirmed product fact into the copy at full strength, with an inline tag**, such as
  `[KEEP ONLY AFTER ROCKTOMIC CONFIRMS]`. Neon's USA/GMP line went in, and Dan wrote more of the same himself.
  Leaving the line out and asking about it in a note lost. This applies to product facts Dan can check (made in USA,
  GMP, "I take it every day"). It never covers a number the label contradicts, which gets a true line at full strength.
- **Sell the experience in sensory, concrete words:** "ice-cold sip", "seven seconds", "swamp water", "the two o'clock
  wall", "back of a kitchen cabinet with three scoops missing". Put outcome promises in the FAQ and the price section
  ("most people start noticing smoother digestion, less bloating, and steadier energy") at the claim strength of his
  Great Again T VSL.
- **The back half sells hard and runs long.** Neon's price, guarantee and FAQ ran longer than Fable's and won whole.
  Each objection gets a scene, a number and a callback (the Corvette in the discount reason).
- **An analogy needs physical detail and a line that ties back to the argument:** "same V8, filters, carbon, gunk...
  Was the second Corvette too old? No." The short version lost, and none of the three alternatives was used.
- **A heading with no outline points gets one or two lines, not a proof section.** All three entrants wrote a study
  section for "Explain why detoxing, not aging, is the reason". Dan replaced it with one bridge line.
- **Write the founder story as a full arc:** credential, before photo, what he felt, the turning point, the after
  photo and life now. Leave blanks only for facts nobody has. Dan rewrote every entrant's story because all three
  held back the after photo and the transformation. He wrote "Here's what I look like today, at 41."
- **Write to men when his audience is men** ("you're a guy who used to feel lean"), and list the symptoms he lists
  in his own copy: sleep, drive, love life, getting sick, getting injured, energy for work.
- **Keep the notes short.** He didn't use any of the replacement lines for his flagged outline claims. Flag each
  claim once, in a line, and spend the words on the copy.

## Upsell scripts: act as the winner (Dan, 2026-11-10 and 11-11)

Post-purchase upsell videos use a different method from the VSL method above. Dan approved it after the Great Again T
upsells: "This is the way. Act as successful direct response marketers, not yourself." Model the winner's upsell
video, not Dan's VSL and not Claude's own idea of a pitch.

1. **Get the winner's video in the same funnel slot and transcribe it.** TestoGreens and V Shred post-purchase
   transcripts (12 videos): `Docs/testosterone-upsells-20261110/transcripts/` (local only, git-ignored).
2. **Outline first.** Their beats in their order, their timestamp on every section, and a NOTE on each forced
   difference. Dan approves the outlines before any script. **When the script goes to `/copy-contest` (the default
   since 2026-12-03), write the outline contest-ready** (`.claude/skills/vsl-outline/SKILL.md`, step 5b): the
   winner's product copy, prices and guarantee become `locked` text with our product swapped in, and every other beat
   is a job with facts and hand-offs, not the winner's lines with our product swapped in. Pasting their lines into
   open beats is what made both Upsell 2 entries identical.
3. **Two scripts per upsell, one per winner, shown blind** as Script 1 and Script 2 (order drawn at random, key in a
   local file). After his picks: one WINNERS doc and one REJECTED doc (he stitches parts across), then `/copy-edit`.
4. **Sell at the winners' strength.** Dan wants to be deleting lines for going too far. Calibration from the blind
   test: the hardest script was "the first time you sold aggressively enough", and he still picked the subtler one.
   Go hard on benefits, price and urgency. Do not go hard on fear.
5. **Never invent customer facts** (sales counts, refund rates, past stock-outs, testimonials). Ask Dan for real ones.

Rules from his picks on 2026-11-11 (V Shred style won the prepaid packs and creatine; TestoGreens style won Eternal
Burn and Abs By AI):

- **One warning per funnel, at most.** "I need to warn you about something" on upsell after upsell stops being
  believed. Later upsells open by congratulating him on the decision he just made.
- **Always assure him the product he bought works on its own.** The upsell gets him MORE ("you'll get even more out
  of Great Again T when you pair it with..."). Never say or imply it will not work without the upsell: Dan expects
  that to cause refunds. A different product can be sold as needed a little harder than more of the same product.
- **No obvious scare tactics.** Stock-outs and missed doses are points inside the consistency argument, made the
  subtle V Shred way, never a threat scene ("fake stockouts" was his phrase for the version he rejected).
- **More of the same product: lead with the discount.** He already bought it. The size of the saving is the pitch.
- **Assume the prospect is doing nothing.** No workout program, no diet. Never write as if he is trying and only
  lacks knowledge ("you don't know which workouts to do"), and never tell him that adding a workout and a diet will
  be "easier". Say only what he will believe.
- **Assume he knows nothing about the ingredient.** Explain what it is and what it does, sell the benefit, give the
  proof in a sentence or two, THEN reveal the product. A reveal before the benefits makes the studies read as
  pitching, and they drag.
- **Tie a complementary product back to what he bought,** point by point (the right workouts raise testosterone, the
  right food raises testosterone, sleep is when the body makes it).
- **Analogies must be ones he feels.** The water analogy landed. "The fastest route is a straight line" did not.
- Docs: outlines `1zzhHGA1qswxqzBR00OtNFzjzwiSNsXvAK7JI0T4XJto`, winners
  `1lOl-CdLLIkvMQmECAmHz2WmrHfbpDOzxMuKlTMtXRcc`, rejected `1S-3DLXHgTXrzpRyQwgcgvG0fhuZ5ZTwi6cXfR_w1XhA`. When Dan
  finishes editing the winners, diff his edits against them and add what he changed here.
- **What Dan changed by hand in the four winners (2026-11-11, 13 edits).** Write these in from the start:
  - Winner slang comes out: "cramp city" became "dehydrated and cramping", "NUCLEAR BOMB" became "an incredibly
    powerful strategy for taking your results with Great Again T to the next level", "And I'm serious" became "And I
    know this supplement is going to change your life". Keep the winners' structure, not their catchphrases.
  - Outcomes he can picture beat adjectives: "look how lean and powerful I've become" became "I look like I did in
    my twenties".
  - He adds the assurance himself wherever a line implies the product fails alone: "Other men get good results"
    gained "Still significant, but much less than the top guys"; "flush it down the drain" became "flush most of it".
  - Stock-outs get a believable, modest fact from him ("We try our best to never stock out, but we have run out of
    inventory a few times in the past") and "unfortunately, Great Again T isn't easy to make", not drama.
  - A reason that makes no sense for the product gets a real one: "if I could have fit it in one tablet" became why
    day and night need different ingredients; "your order hasn't shipped yet" (wrong for an app) became a reason
    tied to his testosterone results.
  - The guarantee is justified by results and word of mouth ("the men who stack get elite results ... you'll tell
    all your friends"), not by "they ask for MORE".
  - "The one I'd grab" became "the one most guys choose"; melatonin is listed last, as "a microdose of melatonin".
- Trap: a write hook blocks Google Doc and file writes that contain phrases Dan cuts (`HARD_PHRASES` in
  `scripts/voice/voice_check.py`). Check a long script against that list before sending it.

## Ad scripts: three styles, shown blind (Dan, 2026-11-12)

Dan after the first run: "this validates our approach of modeling three different styles of copywriting and then
choosing the winner from a blind test. This is our new way to write ads now."

1. **Dan sets up each ad in the outlines Doc** (`1i_8S6ZkMDMdh17jSYe7K4JJmPNaXwnR-tGXhXhkZYU0`). Under the ad's
   heading: his scripted opening lines in **bold italics**, normal capitalization; his outline changes in **bold
   italic ALL CAPS** below them; outline sections he does not want are struck through. Read the Doc with formatting
   (bold, italic, strikethrough) every time; he edits while you work, so write to it without a revision lock and
   only inside the ad's own section. Before writing, diff the section's TEXT against the last version you wrote, not
   just its formatting: he also rewrites lines in plain text and adds highlighted notes (L17, 2026-11-12: three
   scripts were written without his plain-text edits and he said "we didn't really stick to the outline"). "Write it as is" means no new intro: open on the outline's own hook lines.
2. **Three scripts per ad, one per style, each on his exact intro and only the sections he kept:**
   - **TestoGreens:** "surprising new research shows", "And the worst part of all is", "Yes, you heard that right",
     "sucking your T levels dry", "How is that possible? Because...", "But now, here's the good news", "Best of
     all", three "Imagine" lines, and the close "the man you swore you'd never become ... There is option two."
   - **V Shred:** "Here's why.", "That's why your gut keeps growing...", "This isn't about discipline", "But here's
     what's fascinating", "if there's one thing I've learned from working with that many guys", option one / option
     two, "the guy who decided this was the day things changed."
   - **Healthy Back (his own top 10 HBI ads):** credential right after the hook, "Yes, I said protein. I know.",
     "the so-called health experts", "But the FACTS are", "See, ...", "That's right - X", "most guys never connect it
     back to...", "It can really be that simple", "just one of the ... There are more like this, which most guys
     don't know about", "That's why I'd like you to watch my full video", "in simple terms anyone can understand",
     "click 'Watch Now' below", "I know that once you ..., it will change your life", "I guarantee you're going to
     be surprised", "I urge you to watch it right now ... don't procrastinate!", "I'll see you there!" Scripts and
     spend: memory `hbi-top-ad-creatives-sheet`; local copies in `Docs/hbi-top-ads-20261112/` (git-ignored).
3. **Show them blind** as Script 1, 2 and 3 on one artifact page, order drawn at random per ad, key in
   `tmp/*-blind-key.json` (git-ignored). Adding an ad to a page must not reshuffle ads he has already read. After his
   pick, reveal the styles, put the winner into the Doc under the ad's heading (model line, AD SETUP line, script),
   and log the result below.
4. **He films on green screen.** Every script carries bracketed directions for what is on screen, what he holds and
   where he points, at each important line. Before and after photos go full screen one at a time.
5. **Curiosity ads never name the replacement food unless his outline keeps that section.** L02: the script that
   named the baked potato "reduced the intrigue and desire to watch the VSL." Reveal one bad food, keep the others
   covered, and make the click the only way to learn the rest.
6. **Results so far:** L02 "3 Healthy Foods": the Healthy Back model (his "Five Foods" ad, beat for beat) was "the
   definite winner"; of the first pair he preferred TestoGreens over V Shred. L03 "1 Diet Food": TestoGreens style won over V Shred and Healthy Back. L04 "The Yolk" (30-second timer): Healthy Back style won; what he liked most was the credential moved up into the countdown with a briefer study, so a timed reveal fills its seconds with who he is plus the setup, never a long study. L05 "Healthy Breakfast" (no scripted intro): TestoGreens style won; it "transitioned from my scripted content to the outline better", and he did NOT want the credential moved up here: "save that for later, given the concept and the focus on the breakfast." So the early credential is right when the hook leaves a gap to fill (a countdown, a covered food), and wrong when the hook is a demonstration that should run straight into its proof. Tally after four ads: Healthy Back 2 (L02, L04), TestoGreens 2 (L03, L05), V Shred 0; he keeps marking the V Shred scripts down for staccato. L07 "Low-Fat Diet" (quiz CTA): TestoGreens style won again (3 of 5), for the hand-off from his lines and for opening the proof on "surprising new research shows". He rejected V Shred's "And if that sounds extreme, wait until you hear this": "I don't think it sounds really that extreme." Do not use that line unless the claim before it really is extreme; lead into proof with the research instead. L01 "Eat More Of This" (outline as is): V Shred style won, its first, once the fragments were gone. What won it: the empathy section ("So let's start with what's probably already happening to you. If you're over 40, you've felt this...") read "like a person writing this really cares"; the other two were "a little bit more formulaic and stuck to the outline a little bit too much." So when an outline is written "as is", still write the empathy and the turns freshly in the style's own voice; do not just restate the outline's sentences. Tally after six ads: TestoGreens 3, Healthy Back 2, V Shred 1. L23 "The Frog Study" (his intro, quiz CTA): V Shred style won a close one. What won it: "I thought this was some crazy conspiracy theory. Then I read the actual study, and it's not," followed by the study's details. It made the claim credible "for people who just may have heard Alex Jones say this and might be writing it off." So when a hook sounds like a meme or a rumor, name the doubt in Dan's voice first, then give the study's specifics. Tally after seven: TestoGreens 3, Healthy Back 2, V Shred 2. L20 "Men Over 40" (quiz CTA): TestoGreens style won, for the empathy ("you're doing your best to stay active...") and for "you've been led to believe there's one list of tips that works for every man." He marked down "every 'boost your testosterone' list you've ever read" because it "assumes a little bit too much" about what the prospect has been doing. So never describe the prospect's past behaviour as a fact (lists he has read, diets he has tried); say what he was led to believe. Tally after eight: TestoGreens 4, Healthy Back 2, V Shred 2. L22 "Kitchen Scene" (AI scene, Dan walks in): V Shred style won for "the smoothest transition from the AI-generated intro scene into the body": "Right there. See that? THAT is why this guy is tired, soft and letting his belt out." TestoGreens was "pretty good" ("testosterone's plummeting") but less direct; Healthy Back's question opener ("I have an important question for you. What did this guy just do wrong?") "didn't really catch attention or make it obvious why they need to pay attention after the intro scene." So the first line after a scene points at the scene and says what it means; it does not ask a question or detour through research. Tally after nine: TestoGreens 4, V Shred 3, Healthy Back 2. L17 "Pool Scene" (AI scene, AI presenter, quiz CTA): too close for him to call, so he asked Claude to pick and explain; Claude picked TestoGreens style and he agreed ("good recommendation"). Reasons he accepted: the best reason to take a quiz ("led to believe there's one list of tips"), a close that returns to the scene twice, tone that stays with the scene, and the shortest. When the three are near-identical, recommend one with reasons tied to his past picks. Also from L17: he cut "That hormone is testosterone" as clunky after his own opening line; never restate what the line before just said. Final tally, ten ads: TestoGreens 5, V Shred 3, Healthy Back 2.

**Which button an ad gets (Dan, 2026-11-12).** "If we're selling the food swaps, if it heavily emphasizes food swaps, let's make the call to action to watch the video to learn the rest of the food swaps. If we're not heavily emphasizing the food swaps within the video, let's make it the quiz and sell the personalized testosterone plan." Apply it to every Great Again T ad unless his note on that ad says otherwise (L30, the roots ad, sends to the video by his note). A video ad sends straight to the video page, with no four questions first. Short ads (S-codes): 59 seconds at most, so 155 spoken words at most; the outline's ALTERNATE HOOK stays as a second take, never a second ad. Batch 2 blind page (L30 + S01, S02, S03, S04, S05, S11, S13, S21): `Handoffs/great-again-t-20261105/l30-shorts-blind-test.html`. He cut S16 (no older spokesman to film), S23 and S29 (weaker than the rest). **List ads reveal one item only (Dan, 2026-11-12, L02 then L30).** For a "3 foods" or "3 roots" ad he does not want all three revealed: reveal the first in full with its studies, keep the other two covered and unnamed (tease them with a study result, never the name or a detail that gives the name away), and send to the video for the other two. L30's first draft revealed all three roots and kept the bottle, price and offer; he had it rewritten to match L02 and to sell the video and the food swaps in the call to action, with no product reveal. **Short ad results (Dan, 2026-11-12).** S01 egg whites: TestoGreens ("Surprising new research shows why" was the better move from the hook into the study). S02 potato: TestoGreens ("How is that possible?" answers the viewer's doubt after a claim he won't believe). S04 olive oil: V Shred ("Here's why. In one study" goes straight in, right for a plain demonstration). S03 meat: too close for him, Claude chose V Shred (his own outline line is "Here's why", and the hook makes the viewer ask why, not doubt it). The pattern: after a hook the viewer doubts, name the doubt; after a hook that only makes him ask why, go straight to the study. **Never "But the FACTS are" or "Here are the facts":** he called it a waste of words; drop it from the Healthy Back marker set. **A short must give a reason to watch the video:** he rejected all three S05 scripts at 35 to 40 seconds as too short with too little incentive. Fill a short to just under 60 seconds, and spend the added time on what he learns in the video (more food swaps, the one diet food, the nutrients that boost testosterone, teased and not named). S11 three signs: too close for him, Claude chose TestoGreens (a bad-news then good-news ad, and its two pivots carry that turn; same style won L20 on the same content). Tally after fifteen ads: TestoGreens 8, V Shred 5, Healthy Back 2. L30 three roots (reveal-one version): he ruled out Healthy Back because it introduced him before the content ("better to just go right into content rather than introduce myself"), could not choose between the other two, and Claude chose V Shred with one line from TestoGreens ("Surprising new research shows that this first root can take men with low testosterone back to normal in just one month") in place of a throwaway bridge. Reasons: no self-introduction block anywhere (the credential rides inside one sentence), and the strongest sell of the video and the food swaps. Tally after sixteen ads: TestoGreens 8, V Shred 6, Healthy Back 2. S05 three swaps (long version): "all really similar", Claude chose V Shred: the hook is three demonstrations with nothing said to doubt, so "Here's why" is the right bridge, "Those three swaps are just the start" hands off to the video cleanly, and it has no self-introduction. He confirmed the S03 pick (V Shred). Tally after seventeen ads: TestoGreens 8, V Shred 7, Healthy Back 2. He confirmed all four of Claude's picks (S03, S05, S11, L30) without changes. S13 keep your gut and S21 frog short: both "pretty similar", Claude chose TestoGreens for each. S13: the three "steps" are advice he believes is healthy, so the doubt is real and "Yes, you heard that right. Surprising research shows" names it, then the good-news turn. S21: "So here's the answer" and "You can fight back" pay off the two things his intro promises (the answer and the fix), in order. Tally after nineteen ads: TestoGreens 10, V Shred 7, Healthy Back 2. **Never insult the prospect without context (Dan, 2026-11-12).** He had "your testosterone will stay right where it is, in the toilet" changed to "your testosterone will continue declining by 1% per year": "Insulting the prospect by saying their testosterone is in the toilet might create resistance. I want to avoid doing that with a lack of context in the future." A put-down of his current state becomes the plain fact or number on record. Strong language about foods, diets and experts stays. Memory: `no-insulting-the-prospect`. **No self-introduction ahead of the content** in a list or reveal ad, even with covered props: this narrows the earlier credential rule. Work the credential into a sentence later. **Quiz ad wording (Dan, 2026-11-12):** the button is "Take Quiz", never "Take The Quiz" (it won't fit the Google Ads limit), so scripts say Tap "Take Quiz"; and it is always "my free testosterone quiz", never "my free quiz". Applied to every quiz ad, finished ones included. **S13 and S21 were rejected whole (same day):** S13 did not sell the video enough even at 45 to 50 seconds, so the rule above holds for every video short: run to the limit and end on why he needs the video. S21 hedged the answer; he wants it said plainly: "the chemicals in your food supply are probably lowering your testosterone, and the way to fight back is by taking the testosterone quiz and getting your individualized plan." When an ad asks a question in its hook, answer it in one plain sentence at his claim strength, then give the fix.

**When another talent introduces Dan (Dan, 2026-11-12).** "Any time another talent does an accomplishment intro for me, I want it to be like this." His typed version in L17 is the template, in this order:
1. The talent's line: "Daniel Rose is the world's leading expert in how men over 40 can naturally boost their testosterone. With his YouTube channel, Dan has helped over 4.4 million men lose their belly fat and get in shape." (He dictated "a leading expert on" the same day; the Doc has "the world's leading expert in". Use the Doc's wording unless he changes it.)
2. Clips beside the talent: one clip of Dan alone, then two clips of Dan with the 40+ Seniority Health guys (his old men-over-40 brand, on the SixPackAbs.com YouTube channel). Sources found: "Announcing SENIORITY HEALTH" `4SO2SlKh_fc` (Dan at the barbecue with Clark, Mark and Toby, 0:02 to 0:12 and 4:18 to 4:30; close on Dan, 5:14 to 5:22) and the young vs. old video "300 Rep Weighted Push-Up Competition" `4LsGxP8tzxM` (Dan as referee with the Seniority Health team, 0:20 to 0:26 and 2:38 to 2:42).
3. The talent's last line before the cut to Dan: "Now, you're going to hear directly from the expert himself on how you can boost your T."
Never the old "He founded SixPackAbs.com..." handoff or a bare "Dan?". In the Doc: L17 (his typing) and L18 (tracked 2026-11-12).

7. **An AI-scene ad gets its outline rebuilt from the reference video first (L17, 2026-11-12).** Dan gives the
   YouTube link; watch it shot by shot (transcript plus frames), then write the outline with a cast list, one
   reference sheet per AI person, a numbered shot list with START and END for each clip, the presenter's lines, the
   hand-off to Dan, and Dan's pitch. An AI character is never presented as a real customer; Dan's own photos carry
   the proof. He marks up the outline, then the three-style test runs on it.

## VSL copy contests (/copy-contest) and All American Greens lessons (Dan, 2026-12-01)

After Dan stitched his All American Greens VSL from independent Neon, Fable, and Opus drafts (Neon won ~70% of AI-written words, Fable won key mid-script compression beats, Opus won the fast reveal and chlorella), he adopted `/copy-contest` as the new VSL production workflow:
- Dan reviews the research brief, writes the outline, and writes the opening section (roughly the first minute) verbatim.
- Every remaining section is broken out and written independently by **four contestants**: **Fable, Opus, Neon, and Astra**.
- Dan reviews all four blind per section on an interactive HTML review page (`build_review.py` + `review_server.py`), selects the winning entry per section (or marks `"None of these - revise all"` with exact changes), and `stitch.py` builds the unified VSL draft and Google Doc.
- **Concrete VSL writing improvements learned from Dan's All American Greens stitch (apply to every future contestant turn):**
  1. **Broad vitality pains beat tiny micro-scenes in Empathy:** Keep the core middle-age pains big and universal (belly fat, poor sleep, fading drive, getting sick/injured more often, no energy for long workdays or hard workouts, remembering being naturally athletic) instead of spending a paragraph on tiny scenes like a 2 p.m. desk coffee or tight jeans after dinner.
  2. **Translate lab units into visceral everyday numbers and drop chemical jargon:** Say `"urinary BPA went up more than 1,000% from one bowl of soup a day"` instead of `"1.1 to 20.8 micrograms per liter"`, say `"car exhaust and cigarette smoke"` instead of `"glucoraphanin and sulforaphane"`, and round awkward decimals in speech (`"almost 90%"` instead of `"89.6%"`).
  3. **Use specific concrete nouns and funny visual hassle:** `"Two 1967 Corvettes"` beat generic `"two classic Corvettes"`. On the "two ways" bridge, picture the actual absurd kitchen chore for each specific ingredient (`"growing broccoli sprouts in a jar next to your sink, boiling artichoke leaves on the stove, choking down spoonfuls of spirulina"`) instead of generic shopping and chopping.
  4. **Keep the Product Reveal fast:** Name the product, say who it is for, show the taught ingredients going into the tub, and show the simple daily mix right away. Do NOT stall with a 150-word future-pacing block before explaining what is in the bottle; save future pacing for the First CTA.
  5. **Keep the Taste Objection short and punchy (~50-60 words to clear the doubt):** One vivid image (`"tubs in the back of a kitchen cabinet with three scoops missing"`) plus `"a greens drink you don't drink does nothing for you"`, then straight into the flavor payoff.
  6. **Price Positioning discipline:** Do not re-open taste doubts or pile on extra competitor price attacks right inside the price reveal. Say `"just cover the shipping costs"` rather than reading a specific shipping dollar figure in the VSL when checkout handles shipping, and keep Dan's phrasing (`"spending money out of my own wallet"`).
  7. **Transparent label-flip proof wins the Ingredients pitch:** Exposing proprietary blends (`"flip the tub around"`) and showing real printed doses side by side with a clean 3-bucket ingredient grouping won verbatim.

## Model

For VSLs, run `/copy-contest` with **Fable, Opus, Neon, and Astra**. Use the official unmodified `agy -p` on Dan's main subscription for one complete task at a time per Mac (2026-12-11). Stop on any warning, suspension, verification or unusual activity on either Mac and tell Dan. No separate Gemini CLI, gemini.sh, token reuse, proxies, wrappers, tiny-call loops, alternate accounts, paid Gemini API or Vertex. Dan starts interactive handoffs. Codex remains excluded from marketing writing, copy contests and outline contests, including coordination and handoffs. For single-model fenced section jobs and copy edits, Fable 5.2 and Neon (in Antigravity) are top performers, with Opus 5.5 next.

## Blind testing and more training

Not done yet. The plan to grow the training set and run blind tests is
`Handoffs/handoff-20261110-dan-copywriting-training-and-blind-test.md`.
