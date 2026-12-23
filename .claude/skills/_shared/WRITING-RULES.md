# Writing rules shared by every writing skill

Read this before writing or editing any words that carry Dan's name: scripts, outlines, shorts, ad copy, titles,
descriptions, articles, sales pages, emails. It holds only the rules that apply to MORE than one writing skill. A rule
that belongs to one skill lives in that skill. Where a skill and this file disagree, the newer dated line wins.

Each line: the rule, who said it and when, and why. Added 2026-10-06 from a sweep of Dan's past chat corrections, so the
rules no longer live only in old chats and local memory. A cloud session has no chat history: this file and
`Docs/memory/` are all it gets.

## 1. Read these memory entries first

They are in `Docs/memory/<name>.md`. Read the ones that fit the job before drafting.

| Job | Entries |
|---|---|
| Anything in Dan's voice | **`.claude/skills/_shared/DAN-VOICE.md` first** (the voice guide, with real examples in `_shared/voice/`; added 2026-10-06), then `dan-voice-guide`, `no-em-dashes`, `no-ad-agency-mention`, `dan-relationship-status`, `dan-personal-facts-for-scripts`, `swearing-never-cut-never-ask` |
| Ad scripts, ad outlines, ad copy | `ad-copy-no-unbelievable-claims`, `ad-copy-headline-voice`, `ad-retry-rule-and-no-trick`, `ad-suspension-prevention`, `thumbnail-no-claims`, `proven-direct-response-only`, `ad-vs-organic-classification`. Voice references (2026-10-06): `_shared/voice/ads.md` (his HBI and other winning ad scripts), `_shared/voice/borrowed-keith-wes.md` (outside writers' techniques, never his voice), `_shared/voice/dan-edits-2026-10-06.md`, `.claude/skills/scriptfromoutline/references/dan-edits-2026-09-21.md`, `.claude/skills/scriptfromoutline/references/dan-edits-2026-09-21-calories-pair.md`, `Docs/SCRIPTS_923_SHOOT_LONGFORM_DAN_EDITED_20260921.md`. `.claude/skills/scriptwriting/references/finalized-ad-scripts.md` is Tier B only for Ads 5, 6, 7, 8, 10, 13 and 14; Ads 1 and 2 in it are Claude's words and its em dashes are Claude's |
| Content scripts and outlines | `video-outline-style`, `script-zero-edit-lessons`, `organic-drug-names-allowed` |
| Shorts | `shorts-reason-to-watch`, `shorts-organic-research`, `shorts-show-whole-exercise`, `shorts-production-style` |
| Sales letters, VSL, page copy | `vsl-landing-page`, `vsl-version-b-intro`, `cart-follows-start-button`, `proven-direct-response-only`. A sales letter made from a finished VSL script: `/tsl-from-vsl` (added 2026-12-03) |
| Messages to editors | `editor-message-voice`, `revision-docs-in-dans-voice` |
| Google Docs output | `google-docs-nested-bullets`, `drive-always-public`, `pasted-text-is-dans` |
| Which model writes | `model-routing-plan` (Opus 5.5 high is the default for all writing, ship copy included) |

A name with no file in `Docs/memory/` is private on purpose. Do not guess what it said.

## 2. Who Dan is on the page

- **Never call Dan a marketer, a professional marketer or an ad agency owner.** Say AI coded his website or did his
  bookkeeping. (Dan, 2026-09-18.) Why: it makes him read as a marketer pitching, not a fitness expert. Older lines in
  skills and outlines that say "a dad running a successful ad agency" predate this and are not to be reused.
- **He is not married. He has a girlfriend. He has one child, a daughter.** Never "my wife", "my kids" or "my son" in
  his voice. A loose hook ("same business, same kids, same stress") is fine. (Dan, 2026-08-07.) Why: he killed an
  outline over this error.
- **Use his real facts and numbers only. Never invent a habit, a number, a story or a credential.** The facts on record
  are in `dan-personal-facts-for-scripts` and in each skill's own facts section. If a fact is missing, leave a marked
  gap for Dan, do not fill it. (Standing; restated by Dan 2026-09-21 when he corrected "6 am" to "8 am".)
- **Before photo: 38 years old, about 200 lb. Abs back at 40.** About two years apart. (Dan, 2026-08-07.)
- **A personal fact goes in only where it carries the point of that paragraph.** Never wedge one in because it is on
  record. Dan on the 10/17 scripts: the facts "actually made the scripts worse" where they were not relevant, for
  example his own bedtime in a section about a consistent bedtime. Use them the way he does: when they prove or show
  the thing being said. (Dan, 2026-10-07.) Detail: `/scriptfromoutline`, section Q.

## 3. Sound like Dan, not like an assistant

- **No em dash and no en dash, anywhere.** Use a comma, a colon, parentheses or two sentences. Count them before
  delivering; the count must be 0. (Dan, 2026-09-18.) Why: it is the first giveaway of AI writing.
- **Kill the AI tells.** Dan's words on a draft: "it seems like generic Claude writing", "very inoffensive", "bland",
  "never says anything controversial". Write it the way his own scripts read. His finished scripts are the reference,
  not a general idea of good writing. (Dan, 2026-08-24.)
- **For paid ads, cut unnecessary claim walk-backs.** Dan means lines such as “the study didn't test whether,”
  “I don't mean every pancake,” “none of these is a diagnosis,” and “this isn't a magic sponge for everything.”
  State what was tested and measured in the proof itself, then move to the payoff. Keep useful audience hooks,
  buyer reassurance such as “you don't have to quit rice,” and practical directions.
  Before delivering, run `python3 scripts/voice/voice_check.py draft.txt --type ads --format ad-own` on the
  spoken copy and use a separate AI read to flag those specific disclaimers. Read across each proposed cut.
  The check stays in working notes. (Dan, 2026-12-05.)
- **Take a side and say it bluntly.** Dan's scripts are opinionated and sometimes controversial. A script that offends
  nobody reads as AI. Swearing belongs in organic opinion scripts, done his way: rarer than Claude writes it, the
  plain name of junk or an excuse inside a full sentence, never at a person, and a floor of zero. Rules and real lines:
  `voice/profanity-and-controversy.md`. (Dan, 2026-08-24 and 2026-10-06.) Ad copy that Google reviews stays clean.
- **On dating, attraction and relationships, write in line with the looksmaxxing community and the philosophy of
  attraction of Rich Cooper, Myron Gaines and Andrew Tate.** Never the generic mainstream AI view. (Dan, 2026-08-24.)
  Why: it is the view he holds and, in his words, the one most men online hold.
- **Do not add compliance, legal or policy commentary** unless the job is shipping sales copy or Dan asks. Then apply
  the rules on record, briefly. (Dan, 2026-09-25.)

## 4. What every piece must do for the viewer

- **Plan the first 5 seconds word by word.** If the interesting thing lands at second 8, it is too late. (Dan,
  2026-08-07 and 2026-09-21.) Hook patterns: `.claude/skills/_shared/HOOKS.md`.
- **Keep Dan's written skip stopper close to the outline.** Preserve the first visual, first words, and reveal
  order. Wordsmith for speech. Replace the opening only when the new one has a clear, persuasive advantage.
  At the close, tell viewers the concrete thing they will learn or see on the next page. (Dan, 2026-12-05.)
- **Script paid ads for green screen by default.** Assume the props are composited unless Dan explicitly names
  a physical prop. Direct the performer to gesture or look at the target, and direct post to reveal, swap or
  move the object. Give both sides and the target in each lateral cue, e.g. “my left, camera right, toward the
  virtual sprouts.” Match the opening layout and every callback. (Dan, 2026-12-05.)
- **Give a reason to watch.** No brag-only piece. The viewer leaves with a tactic. (Dan, 2026-08-17.)
- **Every point must feel new and worth having.** Cut a point that is obvious ("cut ultra-processed restaurant food") or
  not tightly tied to the title. No generic listicles ("The Five Foods I Never Eat"). (Dan, 2026-07-29 and 2026-09-21.)
- **Keep it to what the viewer personally cares about.** An aside about someone else (bodybuilders' bubble gut) goes.
  (Dan, 2026-08-25.)
- **Reaction videos: find the clips first, and Dan watches them before any script is written (Dan, 2026-10-12).** After
  watching the clips scripted for the 10/17 shoot he killed 18 of 30: "a lot of what you chose is boring or not
  relevant." A reaction video needs two things. One: "a very attention-getting or controversial clip, ideally under
  20 seconds, ideally from a big influencer or celebrity people care about". Two: "some type of good lesson I can
  teach them in 45 seconds", so there is a point in watching him react. Put candidate clips on a review page (pick
  plus alternates), and script only the ones he keeps. What he killed and why: `/teleprompterscripts`, "What Dan
  killed".
- **A reaction short opens on the clip, not on Dan talking (Dan, 2026-10-13).** He is on screen watching it in
  silence, then reacts. No spoken line before the clip, no HOOK TAKES, and his first line is his verdict, never a
  repeat of what the clip said. Detail and his own first lines: `/shorts-scripting`, "REACTION SHORTS"; memory
  `reaction-shorts-clip-first`.
- **A short cut from a long-form idea gets its own hook.** Do not transcribe the long-form's points in order.
  (Dan, 2026-09-21.)
- **Proof stays brief and plain: under 90 seconds, no pile of science talk up front, but it must still prove the
  claim.** Pick the study that shows the result the viewer wants (weight lost), not a lab marker. (Dan, 2026-09-21.)

## 5. Selling

- **In sales copy, persuasion beats scientific precision.** Give the prospect a named idea he did not know (his
  "somatotype") over a restatement of what he knows ("you are 50 lb from abs"). (Dan, 2026-09-22.) This is about
  framing. It never licenses an invented fact or an unbelievable claim.
- **A sales video is long.** Never recommend or write a 60 to 90 second video to do the job of a VSL. The proven funnels
  run 20 to 40 minutes. (Dan, 2026-08-24 and 2026-09-02.)
- **Only proven direct-response structures.** If V Shred, MadMuscles, BetterMe or Noom do not run it, do not write it
  or recommend it. (Dan, 2026-09-24.)
- **The entry offer is the 7-day free trial on the /start sales page, not a free AI image.** Since 2026-09-24 the
  photo generation is a member feature shown inside the pitch, not the hook and not the call to action. Do not write
  "generate yours free" or "upload your photo free" as the ask in new copy. Sections of `/scriptwriting` and
  `/ad-outlines` written before that date still say to sell the generation first; this line replaces them.
- **State the offer exactly as the cart does.** Monthly: 7 days free, then $19.99 a month. Lifetime: 7 days free, then
  one charge of $69.99, no recurring billing. 365-day guarantee. (Dan, 2026-10-02; source of truth `Docs/WEB_CART.md`.
  Check it before writing any price.) Do not promise a reminder email before the charge. (Dan, 2026-09-30.)
- **No invented social proof.** Never "thousands of guys", never a member count. (On record since 2026-09-10.)
- **An ad says "tap the button below". Organic content says "go to AbsByAI.com" and never mentions a button.**
  (Dan, 2026-09-28.) Why: that line is how an ad is told apart from content, and an ad is never posted organically.
- **Ad headlines must make the fitness topic obvious on their own** and must still make sense next to any video or
  image they can be paired with. "Fire Your Personal Trainer" shapes are his. Headlines in Title Case.
  (Dan, 2026-09-08 and 2026-10-02.) Detail: `/ad-copy`.
- **Words Google Ads has refused or that Dan bans in ads:** "trick", "humiliating", disease names, drug names, any
  promise of a physical result. (Dan, 2026-08-07, 2026-08-11.) Organic content may name the drug.

## 6. Documents

- **Outlines keep real nested bullets** (sub-points indented under their parent), never a flat list of dashes.
  (Dan, 2026-08-14.)
- **Scripts: a blank line between paragraphs and between a filming note and the spoken words.** (Dan, 2026-09-16.)
- **Teleprompter documents are the one exception: no blank line between paragraphs (Dan, 2026-10-13, evening).** He
  asked for blank lines in them that morning and reversed it the same day, to save space on the prompter. The Filming
  document (the shoot doc) and every other script document keep the blank lines. Detail and the tool for changing an
  existing document: `/teleprompterscripts`. Memory `teleprompter-no-blank-lines`.
- **A script written for a shoot is a FILMING script.** Every graphic, photo, B-roll shot, on-screen text, clip and editor
  note goes in as its own ALL CAPS bracketed line, before the words it covers. Label the note line "Filming script". The
  clean teleprompter copy is made later (`/teleprompterscripts`). (Dan, 2026-10-06; memory `filming-scripts-first`.)
- **The teleprompter copy matches the filming script word for word.** Change one, change the other. (Dan, 2026-09-19.)
- **When moving or reorganizing existing text, add nothing.** No new content appears in a doc Dan asked you only to
  sort. (Dan, 2026-08-05, after a session invented content while splitting an outline doc.)
- **When Dan edits a draft, diff his version against yours and write the lesson into the skill** before the next piece.
  The goal is a draft he does not need to edit. (Dan, 2026-09-21.)

## 7. Running in the cloud (no Chrome, no Mac clipboard)

The delivery steps in `/scriptwriting`, `/shorts-scripting`, `/ad-outlines` and `/copy-edit` paste into Dan's Google Docs
through his own Chrome and the Mac clipboard. A cloud session has neither. The writing rules are unchanged; only the
delivery changes. (Added 2026-10-06.)

- **Write the piece in full and show it in chat first.** That part needs no browser.
- **If a Google Docs connector that can edit an existing doc is connected, use it** and re-read the doc afterwards to
  confirm the text landed where the skill says.
- **If not, create a NEW Google Doc through the Drive connector** holding the finished text, titled
  `<name of the real doc> - CLOUD DRAFT <date>`, and give Dan the link plus the exact heading it belongs under in the
  real doc. He or a local session pastes it in. The Drive connector can share only to an email address, so a cloud
  session cannot set anyone-with-link view: say so in the report and leave the doc in Dan's Drive, where he can open
  it. A local session sets the link sharing (memory `drive-always-public`).
- **`/copy-edit` edits through the Docs connector** (`update_doc`): the edits Dan is sure to accept are typed straight
  in, the uncertain ones are tracked suggestions (Dan, 2026-10-11; lists and steps in `/copy-edit`). Only when that
  connector is missing: deliver the table of exact find and replace pairs, each marked direct or tracked with a
  one-line reason, and the polished text. A local session applies them.
- **Never say the real doc was edited unless you re-read it and saw the change.**
- Images called for by an outline are listed by name where they go; a cloud session does not move images between docs.
