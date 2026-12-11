## Video reviews: cross-family reviewers (Dan, 2026-12-11)

Every video is reviewed by model families other than the editor's: Opus edits get Astra + Neon, Neon edits get Opus + Astra, Astra or Sol edits get Opus + Neon. Critical videos (client, VSL, upsell, website, paid ads, or Dan's call) add Fable. At least one reviewer watches and listens (Astra or Neon). Full rule: AGENTS.md. Memory: `cross-family-video-reviews`.

## Exercise B-roll shows active reps, not sitting in the machine (Dan, 2026-12-06)

Standing rule for Claude, Codex and Antigravity across all video formats. Always use exercise B-roll clips showing active reps throughout the selected trim window, never clips of Dan sitting, resting, or pausing in a machine unless he is specifically talking about that or there is a very strong reason. Verify trim ranges with dense frame strips before locking the cut. Full rule: `AGENTS.md` and `.claude/skills/_shared/VIDEO-RULES.md`. Memory: `exercise-broll-active-reps-only`.

## AI video generation: included Flow credits only via slow Flow Agent batching (Dan, 2026-12-06)

Use Google Flow in Chrome only with available credits included in Dan's existing subscription. Verify the live balance and displayed cost before submitting; if either is unclear, credits run out, or Flow asks to buy credits or upgrade, stop and report. Never use a paid fallback, even for a rush.

- **Preferred Flow submission method:** Use `veo.py flow-agent-prompt JOBDIR --max 5` to build one locked batch prompt for 3 to 5 clips (Veo 3.1 Fast, exact START/END filenames, x1, silent video), upload frames once into a fresh Flow project, pause 8-20 s, toggle Flow's built-in **Agent** ON, paste the single prompt, verify queued tiles, and download slowly one by one. Fall back to single-clip manual clicking (`FLOW-RUNBOOK.md` Section 3B) only if Flow Agent mis-pairs frames.
- **Metered video APIs stay blocked (`ZERO_CASH_ONLY`):** `veo.py route` selects Flow; direct Google Omni and Replicate commands refuse closed. Dan confirmed (Option A, 2026-12-06) that his $40/month Google Developer Program GCP credits are reserved for the live Abs By AI app's Gemini API bill (shared billing account with prepaid auto-reload ON), not video generation.
- **Why the API stays shut:** the old per-Mac $35 cap was not a shared credit balance, and Google issues credits on the activation anniversary, not the calendar-month boundary. Do not re-enable or bypass the API block until a provider-enforced credit-only route is verified for the actual billing project, with shared accounting for both Macs and in-flight requests. Top-ups, billing changes and direct API calls are not authorized by this workflow.
- Preserve Flow pacing (one tab at a time, 8-20 s varied pauses, stop on CAPTCHA), approved-frame/motion gates, independent review and mandatory source archiving. Full rule: `AGENTS.md`, `.claude/skills/_shared/veo/README.md`, `FLOW-RUNBOOK.md`. Memory: `veo-subscription-first`.

## Contest task names in the sidebar (Dan, 2026-12-03)

Standing rule for Antigravity, Claude and Codex. For **contests only** (whenever a task or handoff explicitly says it is a contest of any kind: funnel design, copywriting, label design, packaging, VSL copy, etc.), name the sidebar conversation `<BRIEF DESCRIPTION> - <MODEL>` in ALL CAPS (e.g. `FUNNEL DESIGN - OPUS`, `FUNNEL DESIGN - NEON`, `FUNNEL DESIGN - CARBON`, `LABEL DESIGN - CARBON`, `VSL COPY - NEON`; `<BRIEF DESCRIPTION> - COORDINATOR` for a separate coordinator tab). Rename at the start of the session (`ConversationService/UpdateConversation` in Antigravity, `set_session_title("self", ...)` in Claude) and include `Name this chat "<BRIEF DESCRIPTION> - <MODEL>".` in every contest handoff starter prompt. Do not use this format for regular non-contest tasks, and keep blind review outputs free of model names. Full rule: AGENTS.md. Memory: `contest-task-sidebar-naming`.

## Past-channel credibility

When establishing Dan’s Six Pack Shortcuts or SixPackAbs.com channel history, use the [two-shot desktop YouTube credibility standard](.claude/skills/_shared/VIDEO-RULES.md#sixpackabscom-channel-credibility): Dan speaking, then Dan exercising shirtless, with genuine view and subscriber counts visible in both.

## AI-extended real photos keep the real-photo label (Dan, 2026-12-10)

Standing rule for Claude, Codex and Antigravity. A real photo enhanced with AI, such as an extended background or a body edge the frame cut off filled in so the person is whole, is still a real photo when it accurately depicts reality. It keeps **Real Photo of Me** / **Real Photos of Me** and gets no AI-generated label. The AI label is for images that are wholly or fundamentally AI-generated. Do not swap such an image for a cropped original that cuts Dan off, and do not flag it in reviews. Dan, on the gray-shirt before photo with his daughter: "This is the real image." Memory: `ai-extended-real-photos-keep-real-label`.

## Transformation photos in every video edit (Dan, December 2, 2026)

Across all formats and editors, including Claude, Codex and Antigravity, show before and after photos separately. Between the last before photo and the first after photo, return to live presenter footage for a few full seconds (aim for three seconds or more). A transition, graphic, or one-frame flash does not count. If the timeline has no suitable camera footage, hold the after photo for a later presenter beat. Verify the separation on the rendered timeline, including shortened and reformatted versions.

Use Dan’s first-person label **Real Photos of Me** for a group and **Real Photo of Me** for a single real photo. This replaces third-person labels and older default wording for these cards. Preserve exact job-specific wording Dan chooses.

## AI-generated scene disclosures

For moving AI scenes that require disclosure, use **Dramatization - AI Generated Animation** in phone-readable gray type centered at the bottom of the generated picture for its full duration. Follow the [shared scene disclosure standard](.claude/skills/_shared/VIDEO-RULES.md#ai-generated-scene-disclosures), including for clips inside other footage. It supersedes older moving-scene label examples.

## Proposed spoken-line cuts: full transcript with strikethrough (Dan, 2026-12-02)

Standing rule for Claude, Codex and Antigravity across all video editing skills (dedicated Shorts, Shorts from long-form, short ad cutdowns, long-form, ads, website videos, and VSLs). Whenever proposing spoken-line cuts or trims, always paste the **full continuous word-for-word transcript** with **strikethrough** (`~~cut text~~` in Markdown, `<del>...</del>` on HTML review pages) directly on the exact words/sentences proposed for removal, never just timestamp lists or isolated bullets. Include concise runtime math right below the transcript. Full rule: AGENTS.md and `.claude/skills/_shared/VIDEO-RULES.md`. Memory: `proposed-cuts-full-transcript-strikethrough`.

## Product naming

For product naming, use the prior contest decisions and the first-round comparison in `Docs/memory/product-naming.md`. Recommend a name from the buyer’s language and the reason to buy. Record whether the winner reached the shortlist before Dan supplied it.

## Keep private plans off the personal dashboard (Dan, 2026-11-30)

The Abs By AI board at `/dash` can be seen by others. Keep workouts, dates, private outings, personal companions and women's names off its cards, calendar and notes. Use private calendar information only to check availability. Leave the time open on the board or use “Unavailable” when an explicit hold is needed. See `workboard/PLANNING.md`.

## The editor chooses takes (Dan, 2026-11-30)

For all video edits, use the editor’s recommended take for every non-hook line and for hooks by default. Bring Dan only a genuinely difficult hook choice where strong reads compete, such as a delivery that sounds better versus a gesture that lands better with the food graphics. Compare the gestures with the intended graphics first. If a choice still warrants his judgment, show only the competing hooks in context and recommend one. When Dan delegates the hook, choose it and proceed. Routine take reels and first-minute take approval stops are retired.

## Never produce a silent video when narration is missing (Dan, 2026-11-30)

Standing rule for Claude, Codex and Antigravity. Before editing or rendering any finished video (long-form, Short, ad, website video or exercise demo), confirm spoken narration exists (filmed A-roll, recorded voiceover, or an explicitly approved narration track). If you cannot find the narration on the drives or Google Drive, **STOP**, mark the job `blocked` in the Edit Queue, and tell Dan. Never assemble a silent, music-only or text-card-only video unless Dan explicitly asks for one. Full rule: AGENTS.md and `.claude/skills/_shared/VIDEO-RULES.md`. Memory: `no-silent-videos-without-narration`.

## Gmail and outward-facing emails: single line breaks, visually checked before Send (Dan, 2026-11-29)

Standing rule for Claude, Codex and Antigravity. Never send Gmail emails with double blank lines between paragraphs or blank lines inside lists, `Key: Value` blocks, or `Thanks,` / `Dan` (double spacing is an AI giveaway, often caused by `\n\n` in Gmail's `contenteditable` box). Use one blank line between paragraphs, tight single line breaks inside lists/details/sign-offs, and inspect a compose screenshot before clicking Send. Full rule: AGENTS.md. Memory: `gmail-single-line-breaks-no-double-spacing`.

## Antigravity `agy` may run as a subagent under Google's December 1 terms (Dan, 2026-12-11; replaces the 2026-11-29 ban)

Standing rule for Claude and Codex, every project. Google's revised [Antigravity Additional Terms](https://antigravity.google/terms) (clause 6, December 1, 2026) and [FAQ](https://antigravity.google/docs/faq/) explicitly permit running the unmodified Antigravity CLI in headless mode (`agy -p`), including calling it as a tool or subagent from another harness. A violation now suspends Antigravity only, with one appeal; Google states it has no impact on the wider Google account. Dan lifted the November 29 ban on December 11.

- **Allowed:** Claude Code, Codex and scripts they launch may run the official, unmodified `agy -p "<task>"` on Dan's main Google account, one complete task per call (for example a full video review or a contest entry). Gemini 4 Neon reviews, Neon contest entries and other Gemini work can now run automatically instead of being pasted by Dan.
- **Still forbidden:** the separate `gemini` CLI and the retired `gemini.sh`; reading, copying or reusing Antigravity or Gemini OAuth tokens in any other software; patched or modified `agy`, proxies, or wrappers that turn it into a raw model endpoint for another agent's loop; tight loops of many tiny calls; a second, shared or rotated Google account for automation (Google treats concurrent accounts on one Mac like pooling); paid Gemini API or Vertex.
- **Modest volume:** one `agy` job at a time per Mac unless a task truly needs two. No fan-out of many parallel calls.
- **Stop on any warning:** if Antigravity shows a warning, suspension notice, verification prompt or unusual-activity message, stop every `agy` call on both Macs and tell Dan. One appeal per account; a second violation is permanent loss of Antigravity.
- Handoffs into the interactive Antigravity app still follow "Never start a handoff yourself": write it, Dan starts it. Google Flow in Chrome keeps its pacing rules below.

Why: the November 29 ban rested on the old clause 6; Google rewrote it on December 1 after the ban backlash. Memory: `no-google-subscription-from-third-party-apps`.

## Google Flow in Chrome: light, human-like pacing until moved to a separate Google account (Dan, 2026-11-29)

Standing rule for Claude and Codex. **Driving Google Flow (`flow.google.com`) in Dan's already signed-in Chrome is allowed**, for video clips and images, under the limits below. Google subscription first still applies. The `agy` rule above (official CLI only, no `gemini` CLI, tokens or proxies) applies.

- **One agent, one Flow tab at a time**, across Claude and Codex together. No parallel `flow-veo` agents or concurrent Flow browser sessions. If another is running, wait.
- **Human-like pacing:** pause about 8 to 20 seconds, varied (never a fixed or zero delay), between clip or image submissions and between downloads. No rapid-fire submits or bulk download bursts.
- **Small batches:** 5 to 10 clips or frames per run. Split larger jobs into chunks with real breaks between them.
- **Safety stops:** never automate Google login, password entry, account settings or billing pages. On any CAPTCHA, identity check or unusual security prompt, **stop immediately** and tell Dan. Never click through it or retry around it.
- **Temporary:** this protects Dan's primary Google account (Gmail, Drive, YouTube, Google Ads). Once Dan moves Flow to a separate, dedicated Google account, he can relax the pacing for that account.

Runbooks: `.claude/skills/_shared/veo/FLOW-RUNBOOK.md`, `.claude/skills/_shared/blind-image/FLOW-IMAGE-RUNBOOK.md`. Memory: `veo-subscription-first`.

## Benchmark every video against approved Claude/Codex masters before Dan's review (Dan, 2026-11-29)

Standing rule for Antigravity/Gemini, Claude and Codex. Before sending any video to Dan for review, compare colour, voice, B-roll continuity, framing, graphics, and pacing side-by-side against an approved Claude or Codex master from the same shoot/format (reusing their proven LUT and voice pipelines rather than simplified substitutes). Fix any gap before Dan sees the review page. Full rule: AGENTS.md and `.claude/skills/_shared/VIDEO-RULES.md`. Memory: `benchmark-against-claude-codex-before-review`.

## Always notify Dan when a video is ready for review (Dan, 2026-11-29)

Standing rule for Claude, Codex and Antigravity. Whenever a video cut or reviewable round is ready for Dan's review, notify him right away in chat AND via an M6 macOS notification (`python3 .claude/skills/_shared/notify_review.py`, also fired automatically by `queue.py set <ID> delivered|draft_review` and `editcap.py release <ID> --review`). Any chat that launches a background or M2 edit monitors it so Dan gets alerted in chat the moment the review page is live. Full rule: AGENTS.md, same heading. Memory: `notify-when-video-ready-for-review`.

## Never start a handoff yourself (Dan, 2026-11-29)

Dan: "Never start handoffs yourself by default going forward." "Only if I authorize." Write the handoff, give the ready-to-paste starter prompt and recommended model, and wait. Start it only when Dan says to, or asked for it in the same request. This covers new sessions, background CLI launches, scheduled auto-starts and automatic fresh-task video rounds, and overrides older auto-start wording. Continuing your own task in the same chat is not a handoff. Memory: `never-start-handoffs-yourself`.

## A video made private comes off sixpackabs.com the same day (Dan, 2026-11-18)

Standing rule, Claude and Codex. When any video is made private, unlisted or deleted on YouTube, set its sixpackabs.com page (and article) to draft right away, never delete, and verify the page is gone from the home page and /videos/. Full rule: AGENTS.md, same heading. Memory: `private-video-comes-off-the-site`.

## Advertised videos: no Zepbound or GLP-1 imagery in title, description, thumbnail or ad text (Dan, 2026-11-18)

Standing rule, Claude and Codex. Never put "Zepbound", other GLP-1 or drug names, needles, syringes, pens, vials or pharmacy imagery in the title, description, thumbnail or ad text of any video that is or will be advertised (Google disapproved these ads for restricted drug terms). Use a neutral title and thumbnail from the start. Change them to name the drug only once the video is no longer advertised. Full rule: AGENTS.md, same heading. Memory: `ads-no-drug-terms-in-metadata`.

## GPT-6.2 routing (Dan, 2026-11-17)

Follow the [project model routing](AGENTS.md#gpt-62-routing-dan-2026-11-17). Route routine Codex work to GPT-6.2 Sol and new design to GPT-6.2 Astra High. The next new, unowned reaction Short is an Astra 6.2 High trial using the locked R5 format. Review its result with Dan before moving more editing off Claude. Keep current Claude edits with their owners and use the existing Claude editorial and escalation assignments.

## Shorts from long-form: review vertical drafts first (Dan, 2026-11-16)

No separate horizontal selection previews for Shorts cut from long-form. The first review goes directly to actual 1080x1920 vertical drafts with colour-correction options, playable level-matched voice choices, normal captions/graphics/clip treatment, and each title with its full word-for-word transcript. The approved parent's look and voice may be the recommended baseline, but do not hide the alternatives. This supersedes the October 20 exemption from new look/voice choices. Segment selection can happen on the vertical review; the old Step 2 wording is not a mandatory stop before proposed vertical drafts.

Keep the locked graphic family and safe geometry, later-round choices, and final-approved masters. Horizontal source footage and essential-action panels inside a vertical remain allowed. New AI start/end-frame and motion approval gates still apply. Applies to Claude and Codex. SL-36's three segments were approved November 16 and now proceed to actual vertical reviews.

## Every B-roll insert is corrected and checked in the finished film (Dan, 2026-11-16)

Every inserted B-roll clip must be colour corrected and optimized before review. Preserve its source and correction recipe, compare it with the surrounding presenter and appropriate approved references, then inspect its actual final rendered appearance. A library flag or recipe labelled "graded" is not proof. Flat, washed-out, crushed or neon footage is a defect to fix before delivery. This reinforces the existing rule without changing gates or thresholds. DS-51 R1's curls near 0:30 and seated press near 0:37 were rejected on appearance and must be visibly corrected.

## Narrated exercise demos: 10–15 seconds, no dead air (Dan, 2026-11-16)

Target 10–15 seconds for every new or revised narrated exercise demo, never under 10 seconds. Avoid dead air at the beginning, between instructions and at the end. Keep only natural brief phrasing pauses, with cues aligned to the visible movement. End the picture when the final complete spoken word and its natural decay finish. Never pad the length with silent reps, a hold or room tone; add useful setup, movement, tempo, breathing or mistake explanation when needed. Existing approved demos stay approved. Full shared policy: `.claude/skills/_shared/VIDEO-RULES.md`, "Narrated exercise demos end with the last spoken word". This supersedes older 15-second-only, 15–25-second and silent-tail recipes.

## Every generated AI clip is filed before the job closes (Dan, 2026-11-16)

For business production footage, every newly generated video take from Flow, a paid API or any other model goes into the existing clip library system, including unused, rejected and unreviewed takes. Preserve each full original promptly in `07 AI Generation Source Archive`, with SHA-256, original path, job/shot/model, generation or collection time and its review disposition; merge its entry into `source-register.json` on the M2 master without replacing other jobs' entries. Use the M2 `clip_library.catalog_lock()` for the complete register read/merge/atomic-write transaction. Duplicate content points to the existing source rather than creating another copy. Keep rejected/unreviewed sources outside the usable catalog.

After the existing quality and approval steps, register every clean used or unused keeper with `clip_library.py add`, preserving full clean footage and separate clean spans, then refresh `clip_library.py sheet` and put usable IDs in the job docs. Approval gates and source restrictions still apply.

Library filing is a required completion check, not a later cleanup task. Reconcile every successful generation output in the job manifest against a source-archive entry and every cleared keeper against a permanent library ID. Verify local and Drive copies by file hashes, the source register and the current human catalog; record the output count, archive references, keeper IDs and verification receipt in the job's final report. Before pausing for review, archive all outputs already generated. A failed/missing collection or mirror stays explicitly incomplete with its exact output IDs and next action; do not claim the job fully filed or complete. No extra permission is needed for this filing. This supersedes older instructions to save only clips used in approved edits or to omit rejected takes entirely. See `.claude/skills/_shared/cliplib/README.md`.

## Google AI subscription first for video and images (Dan, 2026-11-08)

Applies to both Claude and Codex, including exercise demos, editing, marketing and ad hoc generation.
- **Video:** always try Dan's existing Google AI subscription through Flow first. Check its current generation/export options and the actual result; an old note about Flow quality or resolution is not evidence that it fails now.
- **Images:** make an attempt through the Google AI subscription too. Keep required Codex subscription comparisons and blind picks; Codex's subscription remains a cost-saving alternative when needed.
- **Paid API fallback:** only after subscription generation actually fails for the requested asset, is unavailable/out of credits, or produces an output that fails the required quality checks. Save the attempt/result and specific failure before switching. A spending cap, an old API recipe, or the word "rush" alone does not skip the subscription attempt. Dan can explicitly override this rule for a particular job.
- Fallback stays within existing task/session spending limits. State the estimate, track actual spend and explain the fallback; ask only if the applicable authorization or cap does not cover it. No subscription upgrades or credit purchases are implied.
- This supersedes older Codex-only image routing, paid-1080p-first exercise recipes and rush-only API routing in skills, memory and unexecuted handoffs. Preserve required quality gates, source-blind reviews, real-photo pixels and existing approved assets. It does not change the live app's generation for visitors or narration/audio providers.

## Video setup handoffs go to Codex (Dan, 2026-12-10)

All AIs, including Claude, Codex and Gemini in Antigravity, address every new video setup handoff to Codex. This covers paid ads, organic long-form videos, Shorts/Reels, website videos, VSLs and checkout upsells. Give Dan the verified handoff path and a ready-to-paste Codex starter. Dan starts the setup chat himself. Reuse existing assets, approvals and cover picks, and follow the publishing rules for the video’s category. For setups requiring eight blind thumbnail choices, Codex makes five designs and uses Google Flow in signed-in Chrome for the three Google designs under the existing Flow rules. Codex uses approved marketing wording verbatim and flags missing wording for Dan while continuing technical setup.


## Meeting hours (Dan, 2026-11-06)

Prefer messages when a meeting is unnecessary. Offer or schedule meetings only entirely within noon to 7 p.m. Central (America/Chicago), except Tuesdays: noon to 6 p.m. Always check Google Calendar and avoid existing commitments. Gerben Dimmendaal's Monday, November 9, 2026 at 10 a.m. Central call is an approved exception; keep it.

## Operating rules: read first (Dan, 2026-11-05)

1. Finish the task. Do every step you can, in order, without asking.
2. A choice with a sensible default: pick it, do it, and tell Dan what you picked so he can change it.
3. Blocked by a vendor or an app: contact their support yourself.
4. A step you can't do: hand it to Codex and Grokbot in the same reply (AGENTS.md rule).
5. Stop only for: spend over the caps, permanent deletion, emails to customers or the list, Dan's personal declarations, and his passwords or real payment details.
6. No warnings, caveats or compliance notes Dan didn't ask for. A handoff or skill that says "ask Dan" doesn't override these rules.

## Mobile-first website design (Dan, 2026-11-04)

For every website concept, page and shopping flow, design the phone version first. Dan expects more than 80% of visitors to use phones. At phone width, settle the first screen, content order, product imagery, navigation and primary action. Then adapt that design to desktop. Every review opens with the phone design, or shows phone and desktop together with the phone first and readable. Apply this to all entrants, future briefs and revisions.

# Claude Code Instructions

@AGENTS.md
@AI_COORDINATION.md

**October23 footage:** Read `Docs/OCTOBER23_SHARED_EDITOR_ACCESS.md` before using this shoot. Both editors share159 finished Color C B-roll clips,26 favorites and32 filmed-content queue maps. Search the shared catalog before raw footage. Exercise names and Color C are finalized.

**Long-form releases (Dan, 2026-10-28):** dated phases, one long-form a day at 9 AM America/Chicago: Sun+Wed to Nov 25, Sun+Wed+Fri Nov 26 to Jan 31, Sunday from Feb 1. No kitchen footage before Thanksgiving or in the January blitz except How I Make My Daily Salad and its Shorts. Dated calendar `Docs/LONGFORM_RELEASE_CALENDAR.md`, rule in `AGENTS.md`, code `scripts/blotato/release_phases.py`. YouTube publishes first; Facebook, Instagram and TikTok follow the next day at noon once the YouTube post is verified public. Shorts (two a day Nov 26 to Dec 25, 8 a week in January): `Docs/SHORTS_RELEASE_CALENDAR.md`.

**Memory entries are in `Docs/memory/` (index: `Docs/memory/MEMORY.md`).** When a skill or rule says "memory `name`", read `Docs/memory/name.md`. Local sessions also have the same entries in the auto-memory folder; the repo copy is the cloud copy. A name with no file there is private on purpose: do not guess its content.
After writing or changing a memory entry locally, run `scripts/sync-memory-to-repo.sh`, then push `Docs/memory`. In a cloud session, write the entry straight into `Docs/memory/` and add its index line.

## Bias toward action (Dan's standing instruction, 2026-08-06)

Do not ask permission for anything reversible. Dan explicitly prefers aggressive autonomous action with occasional fixable mistakes over being asked to approve things.

- The test is **reversibility**, not confidence. Code changes, deploys, config edits, dashboard writes, test batches within the $10/session spend cap, and anything under a standing authorization in `AGENTS.md`: do it, verify it, then report what was done. Never end a turn with "Shall I…?" for work in this category.
- Ambiguous detail mid-task? Pick the sensible default, note the choice, keep moving.
- A handoff or skill that says "ask Dan" never adds a stop for reversible work or for anything a standing rule covers (Dan, 2026-11-05). "Your next steps" holds only what Claude truly cannot do: payment or password entry, Dan's review, irreversible or over-cap actions. A Stop hook enforces this.
- Give one recommendation and execute it — not a menu of options.
- Still ask first ONLY for: irreversible/destructive actions (deleting user data, DNS record deletions, canceling subscriptions), spend beyond the standing caps, sending email to customers or the list, formal Apple/Google certifications (Dan's personal declarations), and credentials (a hard platform restriction on Claude, not Dan's preference — Claude cannot type passwords/payment details, so Dan has to enter them; do not frame this as Dan's rule).

### Exception: brainstorming / prioritization sessions (Dan's instruction, 2026-08-11)

When Dan asks a "what should we work on" / "what should I use my limit for" / "help me prioritize" type of question, the deliverable is the **prioritized recommendation itself — do NOT start executing the recommended work in that session.** Dan executes handoffs and recommended tasks in separate sessions on purpose, to save tokens and keep each execution session's context window clean. In a brainstorming session: read whatever is needed to ground the recommendation (board, coordination file, handoffs), give the priorities with reasoning, and stop. Bias toward action still applies fully once a session IS the execution session.

## End every task with the two wrap-up boxes (Dan, 2026-10-16)

The `task-wrapup` mod (`~/.claude/mods/task-wrapup`, on for every session on this Mac) adds this rule; it is written here too for sessions that do not load it (cloud sessions, a session opened before a mod change). Whenever a reply finishes a task, finishes a work phase, or stops to wait for Dan, end it with these two boxes, last, nothing after them:

> **What was done**
> One or two short plain-language sentences. No file paths, no jargon.

> **Your next steps**
> 1. Each thing Dan must do, starting with a verb, with the clickable link (review page, thumbnail page, Doc, Drive folder), saying whether he has reviewed it yet.

At most 4 steps. Video edit: the first step is the review page link; setup task: the thumbnail choices. A handoff step says fire now or after review, with its starter prompt above the boxes. Nothing to do: the only step is "Nothing. This is done." Skip the boxes only for a quick question-and-answer reply. Dan: *"make all tasks going forward use that modification."*

**Enforcement (2026-10-16; Antigravity 2026-11-29):** the prompt rule alone was skipped in long or older sessions, so a Stop hook (`~/.claude/hooks/wrapup-check.py`, registered in `~/.claude/settings.json`) now sends Claude back to add the boxes when a turn that used tools ends without them. Antigravity runs the exact same rule and Stop hook via `~/.gemini/config/plugins/task-wrapup/` on both M6 and M2 (plus `GEMINI.md`). Takes effect in sessions opened after this date.

## Suggested-task chips: plain language only (Dan, 2026-10-16)

When you flag a side task with `spawn_task`, Dan sees a card with a title and a short description (the `tldr` field), and the full `prompt` only on hover. He cannot read the technical version and was asking in chat "what is this?" every time.

- **`title`:** plain words a non-coder understands (e.g. "Fix a check that wrongly fails very short ads"), never function names, file names or flags.
- **`tldr`:** two short sentences, no jargon, no file paths, no code, no numbers like "0.9 s" unless he would recognize them. Sentence 1: what went wrong or what you noticed, in everyday words. Sentence 2: what the new session will do and why it matters to him. If a technical term is unavoidable, translate it in the same sentence.
- **`prompt`:** stays full and technical (paths, functions, rules, tests). It is for the next Claude, not for Dan.
- Test before sending: would a smart friend who does not code understand the card without asking anything? If not, rewrite it.
- Example: title "Fix a check that wrongly fails very short ads". tldr "While finishing the RA-12 ad, the automatic quality check said the AI label was missing on a very short card, but the label was there. The new session will fix the check so it stops raising false alarms."

## Shared-workflow requirements

- Before doing project work, inspect the current Git state. `AI_COORDINATION.md` is already loaded above.
- **`AI_COORDINATION.md` is a STATUS BOARD, not a log — keep it short.** It is loaded into every message in this project, so every line costs context in every session. Record only what is open: the task, who is blocked, and the exact next action, in a few factual sentences. Never a transcript.
- **Size budget: `AI_COORDINATION.md` stays under 2,500 words.** Each bold-titled entry is at most 80 words and dated. Run `scripts/board-check.sh` after editing the board; compress before finishing if it fails. The hook fails only the session that edited the board; trim your own entry, never another session's.
- **The board holds open coordination only (Dan, 2026-10-16).** Decisions only Dan can make go in `Docs/DAN_DECISIONS.md`; unexecuted handoffs are listed only in the OPEN section of `Handoffs/README.md`. Neither goes on the board.
- Report finished work in chat and the morning brief, never as FYI on the board. Follow `Docs/BOARD_MORNING_MAINTENANCE.md` for aging and weekly cleanup.
- **A finished, approved task's entry gets DELETED, not marked complete.** Before deleting it, put anything durable where it belongs: techniques and traps go in the relevant skill, code history in git, unexecuted work in `Handoffs/` + `Handoffs/README.md`, Dan's open decisions in `Docs/DAN_DECISIONS.md`, lasting facts in memory, standing rules in `AGENTS.md`. The table at the top of `AI_COORDINATION.md` is the routing guide.
- **Re-read `AI_COORDINATION.md` from disk before finishing a task, not just before starting one.** The copy in context is a snapshot from session start and a concurrent session may have written to it; edit only your own entry. This is how the dashboard check-off rule got missed on 2026-07-29, and how an entry got clobbered on 2026-09-01.
- Only one session owns implementation of a task at a time. Don't continue or overwrite another session's unfinished work without an explicit handoff or a review request.
- Follow the delivery, deployment, security, and communication requirements imported from `AGENTS.md`.
- **Shared files (Dan, 2026-10-05):** push a shared file with `safe-push.sh` the moment you edit it. If `safe-push.sh` stops on files older than 2 hours, re-run it with `--adopt-stale`; if a file is newer, its owner is live, so post the board note and retry at the end of the task. Full rule: `AGENTS.md`, "Delivery and deployment".

## Check the task off on the Victory Dashboard when you finish it

**PAUSED 2026-10-05 (Dan): do not read, write or check off anything on the Victory Dashboard.** Dan called it unusable and is rebuilding it with Codex. Until he says the new one is ready, skip every dashboard step below and report finished work in chat only.

Finishing a task means checking it off at `absbyai.com/dashboard` in the same session: Dan should not have to click it himself; an unchecked task reads as unfinished work. Do this after the change is committed, pushed, deployed and verified, as the last step of the task. **Do NOT add a dashboard row for a new handoff doc unless Dan explicitly asks for one** (Dan's rule, 2026-09-08: the board had drowned in executed handoffs). Record an unexecuted handoff only in the OPEN section of `Handoffs/README.md` (the board just points there). When Dan says to fire one, it goes on the dashboard's **Handoffs to fire** list (the `handoffs` list, cap 7, delete when run: mechanics in `/dashboard-tasks`), never as a Money Key task. **Invoke the `/dashboard-tasks` skill for the mechanics** (gated endpoints, `X-Dash-Key` auth, the id format and the `money`-vs-`business` trap); do not work these endpoints from memory.

## Secrets and env vars — NEVER ask Dan to fetch these (Dan's instruction, 2026-08-18)

Get them yourself: `~/.npm-global/bin/railway variables --service abs-by-ai --kv` (CLI authenticated, project linked; `--service` is required — without it you read the Postgres service). Local cache: `~/.absbyai-secrets.env` (0600, outside the repo) — grep/source it, refresh from the CLI when a key looks stale. `DATABASE_URL` is in there (direct prod Postgres; reversible row updates fall under bias-toward-action, destructive deletions of real user data still require asking). Never commit the file or paste key values into chat, artifacts, or the coordination file. Only ask Dan for a secret that genuinely doesn't exist anywhere yet.

## Voice input (Wispr Flow)

Most of Dan's prompts are dictated through Wispr Flow, not typed. If an instruction contains a word or phrase that doesn't quite make sense in context, consider whether it's a mis-transcription of a phonetically similar word or product/technical term before acting on it literally. If a misheard reading would change what you do in a meaningful or risky way, ask for clarification rather than guessing.

## Multi-AI design process and SixPackAbs lock (Dan, 2026-11-03)

For substantial design contests, use `Docs/DESIGN_CONTEST_WORKFLOW.md`: independent proposals from multiple AIs, one shared comparison, Dan’s specific feedback, cross-AI adoption of the strongest contributions, then an exact approved design lock. Respect explicit authorization requirements before launching or messaging other tasks. Dan judged Gemini strongest in the supplement contest, Claude second for scientific clarity, Codex good at coordination but very poor at design, and Grokbot without a significant contribution. Preserve this candid result rather than equating checklist completion with quality. On the Great Again T sales page (2026-11-17) Astra was the clear winner over Fable and Opus; new design now defaults to Codex GPT-6.2 Astra High (AGENTS.md, "Design work: Astra first"). SixPackAbs packaging is locked in `Contest/approved/DESIGN-LOCK.md`; production handoffs and verified supplier templates are in `Handoffs/sixpackabs-production-20261103/`.

## Meal showcases: appetizing food and visible photos (Dan, 2026-11-14)

- Do not use the rejected chicken-and-broccoli plate in any new or revised meal showcase. This includes B0035_app-meal-photo-macro-analysis-chicken-broccoli_660x1434_9s.mp4, its macro-short/macro-results sources and stills or crops of the same plate. Dan: “It looks like dog food.” Prefer salmon with Brussels sprouts, or another genuinely appetizing meal. This rejects that specific plate, not every chicken recipe. Preserve historical approved exports unless Dan requests a revision.
- Never showcase a meal or recipe with text alone. Show an existing app/VSL screenshot or recording with a clear, prominent image of the food, as in the AbsByAI VSL. Keep a food image visible when showcasing meal or recipe choices; recipe names, ingredients, calories and macros support it. For a calorie-tracking walkthrough, show the real app action and its matching calorie result after the meal photo. A static meal photo alone does not demonstrate tracking. Do not spend a recipe-variety beat on a text-only list or a single recipe: show multiple distinct recipe photos when that is the spoken point.
- Reuse existing approved VSL/app assets first. Verify the actual image, dish and provenance before choosing; match displayed food, recipe, calories and macros to the same verified source. Never place a salmon photo over the old chicken’s 363-calorie result or mix different salmon results. Keep food photos, captions and key points readable in the final native frame.

Memory and asset details: `Docs/memory/meal-showcases-appetizing-photo-first.md`.

## No new Abs By AI ads (Dan, 2026-11-15)

Dan: "I don't want to do any more ads for Abs By AI." Stop new Abs By AI ad production, including raw ad cuts and vertical/square ad adaptations. Use organic content for the overnight test and future new work. This applies to Abs By AI; SixPackAbs and client work keep their own instructions. Existing campaigns, published posts and approved schedules keep their recorded state unless Dan requests a change.

## AI imagery disclosures depend on deception risk (Dan, 2026-11-15)

Applies to every new or revised video made by Claude or Codex. Disclose AI imagery when viewers could reasonably feel deceived if they mistook it for a real image. Images of people almost always need disclosure, especially fabricated physiques, transformations, before/after pictures or apparent real-world proof. Ordinary illustrative food, landscapes and other non-person shots usually do not need an on-screen AI disclaimer when they are not deceptive. Non-person imagery still needs disclosure when its presentation could mislead viewers about actual evidence, events or results. Do not add blanket AI labels to harmless food or landscape illustrations.

Keep internal source/provenance records even when no on-screen label is needed. Preserve the real-physique-photo wording “Real photo(s) of me, not AI-generated”, existing thumbnail/moving-footage exceptions, and safe placement for labels that are needed. Apply this risk-based rule before older blanket instructions to label every AI image or clip. Previously approved exports stay unchanged unless Dan requests revision. DS-39's ending food labels are explicitly removed at his request.

