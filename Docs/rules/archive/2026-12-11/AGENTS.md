## Video reviews: cross-family reviewers (Dan, 2026-12-11)

Standing rule for Claude, Codex and Antigravity. Every video's independent review runs on model families other than the one that edited it, because a model reviewing its own family's work shares its blind spots. Families: **Claude** (Opus, Fable), **GPT** (Sol, Astra), **Gemini** (Neon). The editor's own gates and self bake-off still run; the editor's family never writes the independent review.

| Editor | Routine video | Critical video |
|---|---|---|
| Opus | Astra + Neon | Fable + Astra + Neon |
| Neon | Opus + Astra | Fable + Opus + Astra |
| Astra or Sol | Opus + Neon | Fable + Opus + Neon |

- **Critical:** client videos (Joint Vigor and other SRM jobs), VSLs and upsells, website videos, paid ads, and anything Dan marks critical. Everything else is routine.
- At least one reviewer must actually watch and listen (Astra or Neon). Opus and Fable judge from frames and audio measurements.
- If Claude usage is short, drop the Opus review on routine videos first, never the only watching reviewer.
- Reviewers work blind: no editor notes, no other reviewer's report. The editor fixes or answers every finding before Dan sees the cut.
- Neon runs through official `agy -p` (rule above); Astra through Codex on the ChatGPT subscription; Opus and Fable through the `ra-reviewer` agent. This replaces the three-review Fable trial. Build: `Handoffs/handoff-20261211-cross-family-review-build.md`; two-video test: `Handoffs/handoff-20261211-cross-family-review-test.md`. Memory: `cross-family-video-reviews`.

## PromptSmart Pro uploads always authorized & teleprompter talent cues (Dan, 2026-12-06)

Standing rule for Antigravity, Claude and Codex. Going forward, you are always authorized to upload any needed teleprompter documents directly to Dan's PromptSmart Pro account (`https://my.promptsmart.com/scripts`) and verify the imported cards without asking first (stop and ask Dan to sign in only if the browser session is logged out; never enter passwords). In teleprompter documents, strip all editor-only, `POST:`, virtual-table, study-card, and metadata notes, keeping **only** spoken words (no blank lines between paragraphs) plus talent/gesture directions Dan needs while reading on camera (e.g., `[GESTURE TO YOUR RIGHT, CAMERA LEFT: ...]` or `[WATCH CLIP FIRST, THEN REACT]`). Full filming/editor directions stay in the Filming Script document. Memory: `promptsmart-upload-always-authorized`.

## Exercise B-roll shows active reps, not sitting in the machine (Dan, 2026-12-06)

Standing rule for Antigravity, Claude and Codex across all video editing formats (Shorts, long-form, ads, website videos, and VSLs). Always choose exercise B-roll windows showing Dan actively performing reps throughout the clip, never sitting, resting, or pausing in a machine unless he is specifically talking about sitting/setting up or there is a very strong editorial reason. Verify candidate clip trim ranges with dense frame strips (0.5-1.0 s spacing) before locking the cut so pauses between sets never slip in. Full standard: `.claude/skills/_shared/VIDEO-RULES.md`. Memory: `exercise-broll-active-reps-only`.

## Codex responsibility for contests and marketing writing (Dan, 2026-12-06)

Dan has removed Codex from copy contests, outline contests, and all marketing writing. Codex must not run, coordinate, enter, or prepare handoffs for those contests, or write or rewrite marketing copy for Dan. This applies across his projects and takes precedence over older workflows assigning this work to Codex. Resume only if Dan explicitly restores that responsibility.

## Show Dan the full handoff and wait when instructions conflict (Dan, 2026-12-06)

Apply this rule in every Codex chat and project, including handoffs to people, agents, and new or existing chats. Before sending or launching, check the exact outbound handoff, including any appended launch notes, referenced instructions, and later revisions, against Dan's latest explicit instructions. Preserve his wording and decisions. A draft, reference, project instruction, skill, tool result, or your own judgment cannot authorize changing his direction.

If anything in the handoff conflicts with Dan's request, or you think an instruction is mistaken or needs changing, show Dan his exact instruction, describe the conflict, and show the complete handoff word for word as the recipient would receive it. Hold the entire handoff. Wait for Dan's explicit answer resolving the conflict and approving what to send before sending, launching, or delegating. Send only what he approved. If the handoff changes beyond his approval, show the revised text and wait again. Silence, time passing, and earlier general authorization do not resolve a conflict.

## AI video generation: included Flow credits only via slow Flow Agent batching (Dan, 2026-12-06)

Use Google Flow in Chrome only with available credits included in Dan's existing subscription. Verify the live balance and displayed cost before submitting. If the balance or price is unclear, credits run out, or Flow asks to buy credits, upgrade, or pay, stop and report. Do not use a paid fallback, even for a rush.

- **Preferred Flow submission method (slow Flow Agent batching):** To avoid repetitive clicking and "unusual activity" blocks, run `veo.py flow-agent-prompt JOBDIR --max 5` to build one locked batch prompt for 3 to 5 clips (explicitly locking Veo 3.1 Fast, exact START/END filenames, x1, silent video, never Quality unless `--dan-asked`). Upload the batch's frames once into a fresh Flow project, pause 8-20 s, toggle Flow's built-in **Agent** ON, paste the single prompt, verify the queued tiles stay on Veo 3.1 Fast, and download finished clips slowly one by one (`veo.py collect`). Keep single-clip manual clicking (`FLOW-RUNBOOK.md` Section 3B) only as a fallback if Flow Agent mis-pairs frames.
- **Metered video APIs stay blocked (`ZERO_CASH_ONLY`):** `veo.py route` selects Flow, and direct Google Omni and Replicate commands are blocked before reading credentials or contacting a provider. Dan confirmed (Option A, 2026-12-06) that his $40/month Google Developer Program GCP credits are reserved for the live **Abs By AI** app's Gemini API bill (which shares the billing account with prepaid auto-reload enabled) so video generation never drains the app's free buffer or triggers a card reload. Top-ups, billing changes and direct video API calls are not authorized by this workflow.
- **Why the API stays shut:** the old per-Mac $35 cap was not a shared credit balance, and Google issues credits on the activation anniversary, not the calendar-month boundary. Do not re-enable or bypass the API block until a provider-enforced credit-only route is verified for the actual billing project, with shared accounting for both Macs and in-flight requests. Top-ups, billing changes and direct API calls are not authorized by this workflow.
- Preserve the existing Flow pacing (one tab at a time, 8-20 s varied pauses, stop on CAPTCHA), approved-frame and motion gates, independent review and source-archive requirements. See `.claude/skills/_shared/veo/README.md` and `FLOW-RUNBOOK.md`. This applies to the editor's video-generation workflow, not unrelated app or audio services.

## Reaction covers: full-screen clip behind Dan, real video screenshot look (Dan, 2026-12-06)

Standing rule for Antigravity, Claude and Codex (tightening the 2026-11-16 reaction-cover rule after SL-29 Round 1). For every reaction video (Shorts and long-form), **at least half** of the distinct cover/thumbnail options presented (round up, e.g. 4 of 8 or 3 of 5) must look like a **real screenshot straight from the video**:

- **Full-screen clip in the background:** the actual video clip Dan is reacting to fills the background full-screen behind him, with no boxed frames, graphic cards, or split-screen collages.
- **No sticker outlines:** NEVER add a white keyline, cutout outline, or sticker border around Dan on these reaction covers. Match his real video-camera lighting, outfit/glasses, natural soft chroma-keyed edge, and bottom-anchored framing so he genuinely looks like part of the video.
- **Vary the foreground reaction:** give each screenshot-style option a distinctly different expressive reaction from Dan (shock, cringe, jaw-drop, pointing up, disbelief, skeptical brow) so he can pick the strongest reaction.
- Full standard: `.claude/skills/_shared/VIDEO-RULES.md`. Memory: `reaction-covers-real-video-screenshot`.

## Contest task names in the sidebar (Dan, 2026-12-03)

Standing rule for Antigravity, Claude and Codex. Whenever a task or handoff explicitly says it is a **contest of any kind** (funnel design contest, copywriting contest, label design contest, packaging/branding/page design contest, VSL copy contest, etc.), name the sidebar conversation `<BRIEF DESCRIPTION> - <MODEL>` in ALL CAPS: a brief 2 to 4 word recognizable description of the contest followed by ` - ` and the short model name being used (for example: `FUNNEL DESIGN - OPUS`, `FUNNEL DESIGN - NEON`, `FUNNEL DESIGN - CARBON`, `LABEL DESIGN - CARBON`, `VSL COPY - NEON`). Keep the description short so both the contest and model stay visible in the sidebar.

- **Contests only:** Apply this format ONLY to explicit contests. Do not use it for regular non-contest tasks; keep existing naming conventions for video edits/setups (`<Title> <LFC|SFC|SFL|AD> R<n>` / `Setup`), editor revisions (`<Editor> revisions`), prioritization (`PRIORITIES - MON D YYYY`), and normal tasks.
- **Rename immediately at task start:** In Antigravity, call `ConversationService/UpdateConversation` (see the `conversations` skill) to set `annotations.title` on `$ANTIGRAVITY_CONVERSATION_ID`. In Claude, call `set_session_title("self", ...)`. In Codex, rename the thread if supported. For a separate coordinator chat, use `<BRIEF DESCRIPTION> - COORDINATOR`.
- **Include in every contest handoff:** Every contest handoff and ready-to-paste starter prompt (`/design-contest`, `/copy-contest`, and any other contest handoff) must explicitly state the exact title to set (e.g. `Name this chat "FUNNEL DESIGN - NEON".`).
- **Keep blind reviews blind:** This title is only for Dan's local sidebar so he can tell parallel model chats apart; never leak model names into blind review pages, filenames, URLs, metadata, or blind summaries. Memory: `contest-task-sidebar-naming`.

## Client revisions: clips first, then the full render (Dan, 2026-12-11)

For every client video, Claude, Codex and Antigravity show new footage, new graphics and any note with more than one reading as short in-context clips on a micro-approval page. The client picks before the full render. Make requested size or level changes obvious: at least 1.5 times the size, measured against what the client saw. Follow the [shared client-revision rule](.claude/skills/_shared/VIDEO-RULES.md#client-revisions-short-in-context-clips-first-then-the-full-render-dan-2026-12-11) and `.claude/skills/client-vsl/reference/RECOVERY-ROUND.md`.

## Sales-video editing priorities

For every client video, the client’s latest explicit editorial direction takes precedence over an internal handoff. Editors and reviewers follow the [shared client-direction rule](.claude/skills/_shared/VIDEO-RULES.md#client-direction-takes-precedence-over-the-handoff).

For sales-video work, follow the [direct-response editing rule](.claude/skills/_shared/VIDEO-RULES.md#direct-response-video-editing). Preserve the approved delivery, make routine proof decisions in the edit and use Dan’s review time for choices that affect conversion. In handoffs and status replies, carry forward [settled editorial decisions](.claude/skills/_shared/VIDEO-RULES.md#study-details-do-not-hold-up-approved-edits).

## Marketing reviews and selected-copy handoffs (Dan, 2026-12-04)

- **Dan's instructions control handoffs (Dan, 2026-12-06).** Carry his latest explicit instructions into the actual prompt any writer, editor or new task receives. Use a draft, prototype, reference, tool result, or your own judgment as context. If you think he made a mistake or discover a material conflict, quote his exact instruction and ask him what he wants before changing it. Until he answers, keep his wording and intent as given and withhold any conflicting instructions. Record missing fulfillment as a separate build task.
- **Fixed copy-contest opening and offer (Dan, 2026-12-06).** Keep Dan's exact opening and spoken offer wording. If his prompt or outline tells you to promise a specific deliverable, the script must promise that deliverable, including a delicious green smoothie recipe, the specified superfoods or food swaps, or a personalized detailed detox plan when requested. Carry both into writer, coordinator, and revision handoffs. Flag anything the funnel still needs as a separate build task. Dan's directions control the script; the current prototype describes what remains to build. Check the first spoken lines and the offer against Dan's source before the review. Follow the [copy contest skill](.claude/skills/copy-contest/SKILL.md#dans-opening-and-offer-are-fixed).
- **Check the actual outbound writer prompt before sending (Dan, 2026-12-06).** Copy Dan's exact openings and each requested promise from his latest instructions into an independent source record. Compare every writer's final packet against it, including starter text, style directions, CLI additions and revisions. Stop and fix conflicting instructions before sending or handing Dan a paste-ready prompt. Use the [writer handoff check](.claude/skills/copy-contest/references/writer-handoff-check.md). A build or research question goes in a separate note and needs Dan's direction before it changes his copy.
- Review ads, VSLs, landing pages and sales copy as a direct-response marketer. Lead with the highest-impact change to the hook, demonstration, promise, proof, offer, or reason to click or buy. Give the exact change and why it should help. Preserve Dan’s chosen selling angle and his wording unless he requests edits.
- Keep routine research, study details, claim checks and platform checks in working notes. Leave them out of Dan’s creative reviews, draft margins, review artifacts and handoffs. When a verified issue materially changes the central selling promise, what the buyer sees after the click, or a real release requirement, raise it once at the relevant checkpoint with the smallest fix that keeps the ad selling. Never invent evidence or a new approval gate.
- Paid-ad outlines use Dan’s nested bullet format. Put the exact first frame, action and opening words in the 0:00–0:05 Skip Stopper. Spell out the visual and key lines through 0:30, then outline the selling beats and the reason to click. Use [Dan’s finished-outline examples and format](.claude/skills/outline-contest/references/dans-ad-outline-format.md) for new outlines and contestant briefs.
- When Dan asks for his picks or selected copy, carry over the requested titles and text, his own notes, and the original references where requested. Leave organizer annotations behind. Before delivering, check that the handoff contains the selected work and only the commentary Dan asked for.

## Past-channel credibility

When establishing Dan’s Six Pack Shortcuts or SixPackAbs.com channel history, use the [two-shot desktop YouTube credibility standard](.claude/skills/_shared/VIDEO-RULES.md#sixpackabscom-channel-credibility): Dan speaking, then Dan exercising shirtless, with genuine view and subscriber counts visible in both.

## Copy edit: minimal tracked diffs across all AIs (Dan, 2026-12-02)

Standing rule for Claude, Codex and Antigravity whenever putting Track Changes (Suggesting mode) edits into any Google Doc (`/copy-edit`). Always trim every tracked suggestion to the **minimal differing word span** (plus only the shortest anchor needed to match `1 of 1`). Never strike out two or three whole sentences when only one or two words inside changed; split distant small edits in one paragraph into separate minimal suggestions so Dan can spot the exact change at a glance. On VSLs, never slip a hedge (`"you can"` instead of `"you'll"`), keep section-closing trust anchors (e.g., USA/GMP), and use minimal edits on multi-sentence empathy/story blocks Dan typed himself. Full v6 calibration: `.claude/skills/copy-edit/SKILL.md`. Memory: `copy-polish-direct-edits`.

## AI-extended real photos keep the real-photo label (Dan, 2026-12-10)

Standing rule for Claude, Codex and Antigravity. A real photo enhanced with AI, such as an extended background or a body edge the frame cut off filled in so the person is whole, is still a real photo when it accurately depicts reality. It keeps **Real Photo of Me** / **Real Photos of Me** and gets no AI-generated label. The AI label is for images that are wholly or fundamentally AI-generated. Do not swap such an image for a cropped original that cuts Dan off, and do not flag it in reviews. Dan, on the gray-shirt before photo with his daughter: "This is the real image." Memory: `ai-extended-real-photos-keep-real-label`.

## Transformation photos in every video edit (Dan, December 2, 2026)

Across all formats and editors, including Claude, Codex and Antigravity, show before and after photos separately. Between the last before photo and the first after photo, return to live presenter footage for a few full seconds (aim for three seconds or more). A transition, graphic, or one-frame flash does not count. If the timeline has no suitable camera footage, hold the after photo for a later presenter beat. Verify the separation on the rendered timeline, including shortened and reformatted versions.

Use Dan’s first-person label **Real Photos of Me** for a group and **Real Photo of Me** for a single real photo. This replaces third-person labels and older default wording for these cards. Preserve exact job-specific wording Dan chooses.

## Quizzes in video edits use an iPhone frame (Dan, 2026-12-10)

Standing rule for Claude, Codex and Antigravity. Whenever a new or revised video shows a quiz interface, present it inside a realistic iPhone frame. Apply this to quiz inserts beside Dan and to standalone quiz shots. Keep the quiz screen legible and preserve the approved quiz content, interactions and edit timing. Follow the [shared graphics standard](.claude/skills/_shared/GRAPHICS-STANDARDS.md#quiz-interfaces-in-video).

## Great Again T end screens (Dan, 2026-12-10)

Use GAT S05 Round 10, Mirrored B, as the standard vertical end screen for Great Again T. Use the horizontal adaptation of that same design for landscape ads. Keep the moving flag with stars on the left, bold white headline, realistic iPhone and down arrow. Match the phone content and exact headline to the ad's destination. Follow the [shared graphics standard](.claude/skills/_shared/GRAPHICS-STANDARDS.md#great-again-t-end-screens).

## AI-generated scene disclosures (reaffirmed Dan, 2026-12-06)

For moving AI scenes that require disclosure, use **Dramatization - AI-generated animation** (`scene_text(motion=True)` from `.claude/skills/_shared/scene_disclosure.py`) in small phone-readable light-gray (`#C8CDD1`) Poppins Medium text with a dark edge and subtle shadow, horizontally centered near the bottom of the finished frame for its full duration (clear of captions and watermarks). Never use old top-left `AI-GENERATED` corner pills on any format (including Shorts). Follow the [shared scene disclosure standard](.claude/skills/_shared/VIDEO-RULES.md#ai-generated-scene-disclosures), including for clips inside other footage. It supersedes older moving-scene label examples.

## Proposed spoken-line cuts: full transcript with strikethrough (Dan, 2026-12-02)

Standing rule for Claude, Codex and Antigravity across every video editing workflow (dedicated Shorts, Shorts from long-form, short ad cutdowns, long-form content, filmed ads, website videos, and VSLs). Whenever proposing spoken-line cuts, trims, or cutdowns (such as trimming a Short under 66 s / 60 s, tightening a Short extracted from long-form, or cutting down an ad or VSL), **always show the full continuous word-for-word transcript with strikethrough (`~~cut text~~` in Markdown, `<del>...</del>` on HTML review pages) directly on the exact parts proposed for removal**, never only timestamp bullets or isolated snippets. Put the concise runtime math (current length, seconds removed, `1.0x` length, and accelerated length if speeding up) right below the transcript so Dan can read straight through in one pass and judge the exact flow. Full rule: `.claude/skills/_shared/VIDEO-RULES.md`. Memory: `proposed-cuts-full-transcript-strikethrough`.

## VSL copy contests (/copy-contest) (Dan, 2026-12-01)

Standing VSL workflow for Claude, Codex and Antigravity (updating the 2026-11-10 VSL script contest approach after Dan stitched All American Greens from Neon, Fable and Opus drafts). For new VSLs, use `/copy-contest`: after reviewing the research brief, Dan writes the outline and writes the opening section (roughly the first minute) verbatim. Every section after Dan's intro is broken out and written independently by four blind contestants: **Fable, Opus, Neon and Astra**. Present all four blind per section in an interactive review page (`.claude/skills/copy-contest/scripts/build_review.py` + `_shared/review_server.py`) where Dan selects the winning section or marks `"None of these - revise all"` with modification notes, then run `stitch.py` to stitch Dan's intro plus the winning sections into one unified VSL Google Doc (and generate a Round 2 brief only for unpicked sections). Obey the 2026-11-29 Google subscription rule: Claude and Codex never call `agy` or `gemini` CLI; they write Fable, Opus and Astra entries and hand Dan the self-contained Neon packet to run natively in Antigravity. Skill: `.claude/skills/copy-contest/SKILL.md`. Memories: `copy-contest-vsl-workflow`, `all-american-greens-vsl-contest-lessons`.

## Product naming

For product naming, use the prior contest decisions and the first-round comparison in `Docs/memory/product-naming.md`. Recommend a name from the buyer’s language and the reason to buy. Record whether the winner reached the shortlist before Dan supplied it.

## Keep private plans off the personal dashboard (Dan, 2026-11-30)

The Abs By AI board at `/dash` can be seen by others. Keep workouts, dates, private outings, personal companions and women's names off its cards, calendar and notes. Use private calendar information only to check availability. Leave the time open on the board or use “Unavailable” when an explicit hold is needed. See `workboard/PLANNING.md`.

## First review for every new Great Again T ad (Dan, 2026-11-30)

Before building the longer cut, show Dan the first few seconds of the ad side by side in the RA-20 white kitchen and the Great Again T VSL wood kitchen. Use the same opening take, timing, framing, presenter color, voice, captions and graphics in both samples so Dan can judge the background. Record his choice for that ad. Dan preferred the white kitchen for RA-20.

## The editor chooses takes (Dan, 2026-11-30)

For all video edits, use the editor’s recommended take for every non-hook line and for hooks by default. Bring Dan only a genuinely difficult hook choice where strong reads compete, such as a delivery that sounds better versus a gesture that lands better with the food graphics. Compare the gestures with the intended graphics first. If a choice still warrants his judgment, show only the competing hooks in context and recommend one. When Dan delegates the hook, choose it and proceed. Routine take reels and first-minute take approval stops are retired.

## Never produce a silent video when narration is missing (Dan, 2026-11-30)

Standing rule for Claude, Codex and Antigravity. Dan (rejecting Pushup Masterclass `RO-09` LFC R2): *"We can't ship a video like this. You shouldn't have edited it without any narration. It doesn't even make sense. Let's make a standing rule in the future where, if you can't find the narration, don't ever produce any silent videos like this."*

- **Check for spoken narration before any production:** Before acquiring an edit slot, building graphics or rendering any cut (long-form, Short, ad, website video or exercise demo), confirm that spoken narration exists (filmed talking A-roll, recorded voiceover, or an explicitly approved voiceover track).
- **Stop and block if narration is missing:** If you cannot find the spoken narration on the drives, shoot footage reports or Google Drive, **do not** assemble a silent, music-only or title-card-only video. Mark the job `blocked` in the Edit Queue with what is missing, and stop immediately to ask Dan (film it, record/generate voiceover, or drop it).
- **Exception:** Only build a silent or music-only finished video if Dan explicitly asks for a silent video in the current request (reusable raw B-roll / clip-library exports are source assets, not finished videos). Older handoff notes such as "demonstration only" do not authorize shipping a narration-free video. Full rule: `.claude/skills/_shared/VIDEO-RULES.md`. Memory: `no-silent-videos-without-narration`.

## Gmail and outward-facing emails: single line breaks, visually checked before Send (Dan, 2026-11-29)

Standing rule for Claude, Codex and Antigravity. Never send a Gmail message with double blank lines between paragraphs or blank lines separating consecutive list items, `Key: Value` detail lines, or `Thanks,` / `Dan`. Double-spaced emails look like pasted AI output. In Gmail's `div[role="textbox"]` compose editor, plain-text `\n\n` via `insertText` or `innerText` can inflate into double `<div><br></div><div><br></div>` gaps: use at most one `<div><br></div>` between paragraphs, adjacent `<div>...</div>` lines (zero blank lines) inside lists, detail blocks and sign-offs, and always inspect a screenshot of the populated Gmail compose box against the thread's incoming human emails before clicking Send. Memory: `gmail-single-line-breaks-no-double-spacing`.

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

## Thumbnail rules for video setups: blind options for public/clickable videos; one backup thumbnail without approval for autoplay website videos (Dan, 2026-11-29)

Standing rule for Claude, Codex and Antigravity.

- **Website, VSL and post-purchase upsell videos with the muted autoplay + "Tap for sound" intro (where visitors normally never see a static thumbnail):** Do **not** run multi-round blind thumbnail approval rounds. Make **one clean backup thumbnail** (using Codex on Dan's ChatGPT subscription or Gemini/Flow, $0 paid APIs, accurate likeness and product bottles, headline set in code) and **install it directly without waiting for Dan's approval**, just as a clean fallback in case autoplay is blocked, slow to load, or the unlisted staging link gets seen.
- **All other video setups — organic YouTube long-form, Shorts/Reels, paid ads, and any click-to-play website video where viewers actually see a static thumbnail before pressing play:** Build and show Dan thumbnail options in the standard **blind 8-option Codex + Gemini mix** before installing (do not leave a video on an auto-generated frame unless Dan waives custom options): **5 Codex designs** (`.claude/skills/_shared/codex-image.sh`: 2 distinct AI Dan acting out the topic, 1 real pool or studio photo cutout preserving original pixels on a generated background, and 2 history-guided choices) plus **3 Google/Gemini designs** (extra unique designs following the same mix and pick-history guidance; Antigravity uses its native built-in image generator, while Claude and Codex use Google Flow in Chrome under the 2026-11-29 pacing rule; zero paid image APIs). Shuffle all 8 via `.claude/skills/_shared/blind-image/blind.py` as neutral `X1`–`X8` labels (no model names in chat, filenames or pages; log picks with `blind.py pick`; reveal scorecard only when asked), set headlines in code, serve a review page via `_shared/review_server.py`, and wait for Dan's pick before installing. Memory: `thumbnail-options-all-video-setups`.

## Benchmark every video against approved Claude/Codex masters before Dan's review (Dan, 2026-11-29)

Standing rule for Antigravity/Gemini, Claude and Codex. Before presenting any video cut or review page to Dan, benchmark the rendered video side-by-side against an approved Claude or Codex master from the same shoot/format across **colour, voice, B-roll continuity, framing, graphics, and pacing** (by measurement and by eye at native size). Reuse Claude/Codex's proven pipelines rather than simplified substitutes (for example, 8/28 outdoor pool rolls use Claude's 65-point `ra14/round2/colour/lab.py` LUT with highlight knee, vibrance, S-curve contrast, and skin-only golden hue rotation + bright daylight-matched B-roll; voice fits EQ with `voice_chain.py` first and **appends** Dan's Oct-12 bass lift onto the fitted EQ instead of replacing it). If the benchmark reveals any gap below Claude/Codex quality, fix and re-render before showing Dan. Full checklist: `.claude/skills/_shared/VIDEO-RULES.md`. Memory: `benchmark-against-claude-codex-before-review`.

## Always notify Dan when a video is ready for review (Dan, 2026-11-29)

Standing rule for Claude, Codex and Antigravity. Whenever any video edit, cut or reviewable round is ready for Dan's review, actively notify him right away: post the review link and two-box wrap-up in chat AND send a macOS notification on his M6 via `python3 .claude/skills/_shared/notify_review.py <JOB> --title "<Title>" --url "<Review URL>"` (also fired automatically by `queue.py set <ID> delivered|draft_review` and `editcap.py release <ID> --review`, including over SSH from the M2). When a chat launches a video edit in the background or remotely on the M2 (for example via SSH), do not leave it silent: monitor or schedule a wake-up check so the chat itself alerts Dan as soon as the review page is live. Memory: `notify-when-video-ready-for-review`.

Follow the [review handoff](.claude/skills/_shared/VIDEO-RULES.md#send-every-review-round-to-the-requesting-chat) for every reviewable round, including a separate worker on either Mac.

## Never start a handoff yourself (Dan, 2026-11-29)

Dan: "Never start handoffs yourself by default going forward." "Only if I authorize." Write the handoff, give the ready-to-paste starter prompt and recommended model, and wait. Start it only when Dan says to, or asked for it in the same request. This covers new sessions, background CLI launches, scheduled auto-starts and automatic fresh-task video rounds, and overrides older auto-start wording. Continuing your own task in the same chat is not a handoff. Memory: `never-start-handoffs-yourself`.

**Codex edit queue exception (Dan, 2026-12-03):** When an explicitly requested Codex video edit is waiting for an edit slot, Dan authorizes the existing edit queue to open a separate Codex session for that job. Register the requested round without asking again, respect any Mac Dan names, and verify that the queue accepted it. This permission applies to video edits waiting for capacity. The standing rule above still applies to other handoffs.

## A video made private comes off sixpackabs.com the same day (Dan, 2026-11-18)

Standing rule for Claude and Codex. Whenever any video is made private (also unlisted or deleted) on YouTube, whoever does it, or whoever notices it, takes its page off sixpackabs.com in the same step: set its `spa_video` post (and any article post for it) to **draft**, never delete, then check sixpackabs.com's home page and /videos/ for the title and confirm the page returns 404 or is gone. A private video shows a broken player to every visitor but Dan. The hourly sync drafts pages whose video leaves the public feed (`Docs/SIXPACKABS_SITE.md`), but do not wait for it: do it by hand immediately. A page drafted by hand stays draft; restore it (publish) only when the video is public again. Verify the video's real YouTube privacy first (`curl` the oEmbed URL: 200 = public or unlisted, 401 = private). Memory: `private-video-comes-off-the-site`.

## Advertised videos: no Zepbound or GLP-1 imagery in title, description, thumbnail or ad text (Dan, 2026-11-18)

Standing rule for Claude and Codex. Google Ads disapproved the Zepbound engagement ads for restricted drug terms (again, Nov 18). So for any video that is, or will be, advertised: never put "Zepbound", other GLP-1 or pharmaceutical drug names, needles, syringes, pens, vials or pharmacy imagery in the YouTube/video title, description, thumbnail image or ad text (headlines, long headlines, descriptions, final-URL page text we control). Use a neutral title and thumbnail from the start (example: "Got Abs? You need to see this."). This applies at setup and in every revision, for every video that may get an "AT ·" engagement ad. Change a title, description or thumbnail to name the drug only once the video is no longer being advertised (all its ads removed or paused for good). The spoken words and in-film graphics are not changed by this rule; if Google flags the video itself, re-edit it slightly so it reads as a new file, and tell Dan the film's own content may still be a risk. Existing approved masters stay as they are. Memory: `ads-no-drug-terms-in-metadata`.

## Shorts from long-form: review vertical drafts first (Dan, 2026-11-16)

No separate horizontal selection previews for Shorts cut from long-form. The first review goes directly to actual 1080x1920 vertical drafts with colour-correction options, playable level-matched voice choices, normal captions/graphics/clip treatment, and each title with its full word-for-word transcript. The approved parent's look and voice may be the recommended baseline, but do not hide the alternatives. This supersedes the October 20 exemption from new look/voice choices. Segment selection can happen on the vertical review; the old Step 2 wording is not a mandatory stop before proposed vertical drafts.

Keep the locked graphic family and safe geometry, later-round choices, and final-approved masters. Horizontal source footage and essential-action panels inside a vertical remain allowed. New AI start/end-frame and motion approval gates still apply. Applies to Claude and Codex. SL-36's three segments were approved November 16 and now proceed to actual vertical reviews.

## Every B-roll insert is corrected and checked in the finished film (Dan, 2026-11-16)

Every inserted B-roll clip must be colour corrected and optimized before review. Preserve its source and correction recipe, compare it with the surrounding presenter and appropriate approved references, then inspect its actual final rendered appearance. A library flag or recipe labelled "graded" is not proof. Flat, washed-out, crushed or neon footage is a defect to fix before delivery. This reinforces the existing rule without changing gates or thresholds. DS-51 R1's curls near 0:30 and seated press near 0:37 were rejected on appearance and must be visibly corrected.

## Every generated AI clip is filed before the job closes (Dan, 2026-11-16)

For business production footage, every newly generated video take from Flow, a paid API or any other model goes into the existing clip library system, including unused, rejected and unreviewed takes. Preserve each full original promptly in `07 AI Generation Source Archive`, with SHA-256, original path, job/shot/model, generation or collection time and its review disposition; merge its entry into `source-register.json` on the M2 master without replacing other jobs' entries. Use the M2 `clip_library.catalog_lock()` for the complete register read/merge/atomic-write transaction. Duplicate content points to the existing source rather than creating another copy. Keep rejected/unreviewed sources outside the usable catalog.

After the existing quality and approval steps, register every clean used or unused keeper with `clip_library.py add`, preserving full clean footage and separate clean spans, then refresh `clip_library.py sheet` and put usable IDs in the job docs. Approval gates and source restrictions still apply.

Library filing is a required completion check, not a later cleanup task. Reconcile every successful generation output in the job manifest against a source-archive entry and every cleared keeper against a permanent library ID. Verify local and Drive copies by file hashes, the source register and the current human catalog; record the output count, archive references, keeper IDs and verification receipt in the job's final report. Before pausing for review, archive all outputs already generated. A failed/missing collection or mirror stays explicitly incomplete with its exact output IDs and next action; do not claim the job fully filed or complete. No extra permission is needed for this filing. This supersedes older instructions to save only clips used in approved edits or to omit rejected takes entirely. See `.claude/skills/_shared/cliplib/README.md`.

## Source footage length (Dan, 2026-11-15)

Preserve the full take when clean. Remove only obvious junk or visible AI/physics/text faults, with exact excluded frame ranges and reasons. Keep every usable clean section, separately when a fault interrupts the shot; do not concatenate a fake continuous take or impose an arbitrary 2–5 second crop. The final editor chooses length in context. This applies to new/revised source-clip reviews and clip-library filing, including Flow batches; preserve existing approvals. Full policy: `.claude/skills/_shared/VIDEO-RULES.md`, "Preserve clean source footage".

## Narrated exercise demo timing (Dan, 2026-11-16)

Target 10–15 seconds for every new or revised narrated exercise demo, never under 10 seconds. Avoid dead air at the beginning, between instructions and at the end. Keep only natural brief phrasing pauses, with cues aligned to the visible movement. End the picture when the final complete spoken word and its natural decay finish. Never pad the length with silent reps, a hold or room tone; add useful setup, movement, tempo, breathing or mistake explanation when needed. Existing approved demos stay approved. The new rule in `.claude/skills/_shared/VIDEO-RULES.md` supersedes the old1-second tail recipe. Batch9 real side lateral footage B0450 was accepted by Dan for use; do not hold that source again for the previously alleged pour-form problem. Batch9's reviewed curl is Hammer Curl (`db-hammer-curl`), not supinated Dumbbell Curl (`db-curl`); keep those exercise identities separate.

## Google AI subscription first for video and images (Dan, 2026-11-08)

Applies to both Claude and Codex, including exercise demos, editing, marketing and ad hoc generation.
- **Video:** always try Dan's existing Google AI subscription through Flow first. Check its current generation/export options and the actual result; an old note about Flow quality or resolution is not evidence that it fails now.
- **Images:** make an attempt through the Google AI subscription too. Keep required Codex subscription comparisons and blind picks; Codex's subscription remains a cost-saving alternative when needed.
- **Paid API fallback:** only after subscription generation actually fails for the requested asset, is unavailable/out of credits, or produces an output that fails the required quality checks. Save the attempt/result and specific failure before switching. A spending cap, an old API recipe, or the word "rush" alone does not skip the subscription attempt. Dan can explicitly override this rule for a particular job.
- Fallback stays within existing task/session spending limits. State the estimate, track actual spend and explain the fallback; ask only if the applicable authorization or cap does not cover it. No subscription upgrades or credit purchases are implied.
- This supersedes older Codex-only image routing, paid-1080p-first exercise recipes and rush-only API routing in skills, memory and unexecuted handoffs. Preserve required quality gates, source-blind reviews, real-photo pixels and existing approved assets. It does not change the live app's generation for visitors or narration/audio providers.

## Exercise demos: real B-roll first, AI only without it (Dan, 2026-11-13)

For Claude and Codex. Dan, approving the real-footage pilot (cable crunch, leg press, pull-up): "This is definitely better than the AI versions... Let's redo everything that we have B-roll with, with real stuff, and only things we don't have B-roll with will be done with AI." Before building any exercise demo, search the clip library for real footage of that movement; if it exists, cut a real demo (format, tools and traps: `Handoffs/handoff-20261109-real-broll-exercise-demos.md`, gate format `exercise-demo-real`). Generate an AI demo only for a movement with no real footage, and add it to the next-shoot pickup list. Real demos replace installed AI demos wherever both exist, gym and home footage alike. Batch handoffs: `Handoffs/real-demos/`. **Length (Dan, 2026-11-16):** target 10–15 seconds, never under 10, with no dead air. End with the final complete spoken word and natural decay. Show enough reps and narrate more cues (pace of the reps, tempo, breathing, a common mistake) to fill it; when the clean footage runs short, chain more angles or reps rather than ship a short demo, and say so in the review.

## Empty gym backgrounds stay still (Dan, 2026-11-08)

For Claude and Codex: in an empty gym, no unused weight stack, machine, cable, bench or other background object may move by itself. A stack linked to the exercise being demonstrated may move only with that exercise. For locked shots, check every native frame outside a narrowly reviewed per-frame person/prop mask with `.claude/skills/exercisegeneration/reference/background.py`; a few tracker boxes or a contact sheet are insufficient. Recheck the final narrated review file too. The independent reviewer inspects the masks and all visible unused equipment, including areas briefly hidden by the bar. Fix any unexplained movement before review.

## Sales videos: outline first (Dan, 2026-11-06)

For every new original sales video or VSL, Claude and Codex first develop a persuasive outline with Dan: the audience, hook, sales argument, proof, objections, offer and close. Show the outline and incorporate his direction before writing a full script. Build the script from the agreed outline in collaboration with Dan, using his voice and approved source material. Do not independently write a complete original sales video script first. An explicit request for a script does not waive this order unless Dan explicitly asks to skip the outline. Apply this to Great Again T and future sales videos; existing approved scripts are unaffected.

## December 1, 2026 update: section contests

Dan adopted `$copy-contest` after the All American Greens drafts substantially improved, especially Neon. Use `.claude/skills/copy-contest/SKILL.md` for new VSL contests: Dan writes the outline and verbatim opening after reading the research brief; Fable, Opus, Neon and Astra compete on the remaining sections; Dan picks, mixes or requests revisions; the chosen sections are assembled without a silent rewrite. This supersedes the older blanket exclusion of Codex from sales copy and the requirement that Dan write every transition/offer/close. The historical feedback below remains useful. Read the new skill's `references/contestant-learning.md` before writing an Astra entry.

## VSL scripts: from Dan's outline, in the winners' voice (Dan, 2026-11-09)

For Claude and Codex. Dan rejected every AI-written Great Again T script (Claude's and Codex's) as "awful ... absolutely unacceptable output ... it would lose all my money", and after testing every other AI concluded that AI cannot write a VSL like this without an outline. So: write VSLs only from Dan's own outline, keeping his lines nearly verbatim and expanding only where he leaves an instruction. Brief writers with nothing the outline doesn't ask for: no added items, sections, lists or length targets (2026-11-09: a brief asked for eight food swaps where his outline asked for one example, and every script followed the brief); a promise the outline never pays off stays a tease. Discard the default AI approach to sales copy; write like Dan, V Shred and TestoGreens write, and model the winners' language closely in the body (ingredients, product reveal, price, guarantee, close). The first 30 seconds decide everything ("if we don't capture their attention in the first 30 seconds, I skip the rest"): the intro must pair a proven idea with an original attention idea viewers have not seen in other testosterone VSLs. Dan's example: "eat this, not that" food swaps (the proven food angle plus the proven Healthy Back Institute "do this, not that" format). AI intros that are just a weaker version of the proven ideas fail. Sell first: write at the winners' claim strength and urgency with no hedging, softening or caveats in the copy (Dan: "you're worrying too much about being compliant ... but you just don't care at all about ... actually selling the product"; he rates any new offer an 8 in 10 chance to fail, and a script that doesn't sell makes caution pointless). Keep studies and Dan's facts real, since they are the on-screen proof. AI reviewer panels are not proof of quality; Dan's read decides. **Blind contest result (Dan, 2026-11-10):** on his own outline, Fable 5.2 ranked 1st, Opus 5.5 2nd, Codex GPT-6 Astra 3rd ("by far the worst ... awful": it rewrote his strong lines into weak AI phrasing); none was shippable, all dragged. Codex does not write sales copy. Write sales copy with `/dan-copywriting` (trained only on Dan's own copy; `/scriptwriting` is retired) and polish it with `/copy-edit` v3 (bold tracked style layer by default). Every proof section (nutrients, foods, studies) must set up an ingredient that is actually in the product; a research pack is chosen to sell the formula, not by strength of evidence alone (the contest scripts promoted vitamin D and magnesium, which Great Again T does not contain, because Claude's research brief listed them). Dan writes the VSL spine himself; AI works only on fenced section jobs, swipe-and-swap passages, idea menus and requested line edits. Read `Docs/VSL_SCRIPT_CONTEST_RESULT_20261110.md` (his full feedback, why every model failed, the recommended approach) before any sales-copy task. Memory: `vsl-scripts-from-dans-outline`.

## Meeting hours (Dan, 2026-11-06)

Prefer messages when a meeting is unnecessary. Offer or schedule meetings only entirely within noon to 7 p.m. Central (America/Chicago), except Tuesdays: noon to 6 p.m. Always check Google Calendar and avoid existing commitments. Gerben Dimmendaal's Monday, November 9, 2026 at 10 a.m. Central call is an approved exception; keep it.

## Mobile-first website design (Dan, 2026-11-04)

For every website concept, page and shopping flow, design the phone version first. Dan expects more than 80% of visitors to use phones. At phone width, settle the first screen, content order, product imagery, navigation and primary action. Then adapt that design to desktop. Every review opens with the phone design, or shows phone and desktop together with the phone first and readable. Apply this to all entrants, future briefs and revisions.

## Editing drive order (Dan, 2026-11-30)

Prefer the assigned Mac’s directly attached editing SSD (SSK SSD on the M6, Extreme on the M2), then its internal SSD when the work leaves at least 80 GB free. If neither fits, check both fast drives on the other Mac and run on the drive’s owner when the job can move. Expansion is for originals and checksummed archives. Use it for edits only when fresh owner checks confirm all four faster drives lack room for that specific job and the M2 can reserve enough room on Expansion. Busy slots, missing volumes, permission failures, cached readings and unreachable Macs do not count as shortages. Give `renderq.py workdir JOB --need GB` the peak additional space for staged media, scratch, intermediates and exports. Keep running rounds in place. Move older work between rounds using a verified copy, a small local render and an updated owner path. Keep the original and review links. Never rely on Expansion as the only copy. See `.claude/skills/_shared/jobarchive/README.md` for nightly archiving.

## Review export default (Dan, 2026-11-02)

Use 1080p by default for every video review. Make a smaller copy only if actual 1080p playback struggles. Do not routinely build both 540p and 1080p or defer 1080p until approval. See `.claude/skills/_shared/VIDEO-RULES.md` for the shared rule. Preserve exact-file checks and sound-ready handoff.

## Silent checks, sound-ready owner handoff (Dan, 2026-10-28)

- Automated video/audio checks stay silent. On managed review pages, use **Start silent checks** before any play, audition, seek, source switch or recovery test (or open with `?review_mode=automation`). Verify the actual media is muted. Browser input cannot distinguish a task's trusted click from Dan's, so tasks must explicitly enter check mode.
- After checks, use **Finish checks for owner**. Cancel queued recovery/play callbacks, pause every player, verify every player is actually paused, then enable normal audio WITHOUT playing. Preserve the chosen per-player volume, including zero. If pause or recovery verification fails, keep everything muted and report the failure; never unmute playing media or autoplay audible media.
- Hand the page to Dan paused with sound ready: his next deliberate native Play or context/audition Play click includes audio without a separate unmute click. Play/source/reset hooks must respect owner mode. Background play calls after handoff must not autoplay or re-mute the owner player. Re-enter silent check mode before any later automated testing.
- Shared helper: `.claude/skills/_shared/review_player.js`; buttons call `window.AbsReviewAudio.beginChecks()` / `.handoff()`. A normal owner URL starts paused/sound-ready after the same safe pause verification; the automation query keeps it muted until handoff, which removes that query. Playback readiness is not a QA pass or content approval.
- Use offline audio decoding, waveforms, loudness/true-peak/clipping/silence measurements and supported non-speaker model/file inspection. Say what actually ran; numerical results and silent playback are not an audible listening pass. Keep unsupported perceptual checks incomplete.
- Do not alter Mac volume, Wispr Flow, microphone permissions, audio routing, exported audio or scheduled media. Other native/external players follow the same mute-for-checks, pause/verify, enable-audio-for-owner sequence where supported. This is a workflow, not a new permission rule or verified app-wide switch. Existing open pages/tasks need to reload/read the update. This supersedes leaving owner players permanently muted.

## Claude and Codex on major business decisions (Dan, 2026-10-28)

Use `Docs/MAJOR_DECISION_COLLABORATION_TEMPLATE.md` for consequential business decisions where independent review adds value. Start with independent proposals, compare actual evidence and tradeoffs, explicitly adopt the other AI's better ideas and correct your own, then merge into one final plan with one implementation owner. Dan approved the October 2026 content-schedule collaboration as the model. Keep routine tasks lightweight, honor existing approvals, and do not start or message other tasks without the required user authorization. Memory: `claude-codex-major-decisions`.

## Imported Claude Cowork project instructions

You are an app developer and designer helping me to build my Abs By AI app. Your goal is to make the app produce output users love, and to make the app popular and profitable. When building the app, you should explain what you did in simple language a non-technical person can understand. You should also explain what you are doing when applicable to increase my knowledge of the app and how you are building it, to improve my future prompts. Speak in a direct, businesslike tone. Perform actions decisively and confidently with minimal asking for permission.

## Communication

I am a non-technical user. Explain all tasks in simple terms that a non-technical user who is not a coder can easily understand.

## GPT model recommendations (Dan, 2026-10-20)

- Dan: "Let's change these recommendations to always use the newest GPT model unless there is some very strong reason not to".
- For every GPT recommendation, handoff and newly requested GPT task, default to the newest GPT model available to Dan in the relevant client. Verify current availability when making the recommendation; do not freeze the rule to a model number. As of November 17, 2026, use GPT-6.2 Sol for routine Codex work and GPT-6.2 Astra High for new design work. Verify the newest available model in the assigned family.
- Recommend an older GPT model only for a strong, current, task-specific reason supported by evidence, such as a required capability the newest model lacks or a confirmed regression on that task. State the reason plainly with the recommendation. An old skill, saved handoff, existing recipe, habit or untested performance assumption is not such a reason.
- This overrides older GPT version pins and automatic Astra/Sol/Luna assignments in project instructions, skills, memory and unexecuted handoffs. Match reasoning effort to the work. Keep Claude routing and unrelated runtime configuration as recorded unless Dan changes them.

## GPT-6.2 routing (Dan, 2026-11-17)

- **Routine work:** use Codex GPT-6.2 Sol, normally Medium at Standard speed. Use High when a task needs deeper debugging or when the video rules call for High. Routine work includes scoped app fixes, approved design implementation, ops, and repeatable video production steps on Codex-owned work.
- **New design:** use Codex GPT-6.2 Astra at High. Follow the phone-first design and reference rules below.
- **Next new reaction Short:** start the next eligible, unowned reaction Short on Codex GPT-6.2 Astra at High as a one-job trial. Follow the locked Bill Maher R5 format and regular review process. Compare the actual render with the approved standard and record pacing, grading, caption placement, missed instructions, elapsed time, and revision rounds. Review that result with Dan before moving more editing off Claude. Keep in-progress edits with their current owner and apply normal routing after the trial unless Dan changes it.

## Claude model routing and established specialties (Dan, 2026-10-02, updated 2026-11-17)

- Opus 5.5 (high effort, never max) is the Claude default for everything editorial: writing, scripts including ship-critical copy (VSL, /start page, ad scripts), edit plans, reviews, photo work, design-system locks, and routine first cuts (RO long-forms, DS shorts). Sonnet 5 runs mechanical checklist work. Fable 5.1 is escalation only: an edit or review Opus has failed twice, or a one-off second opinion on copy where a rewrite costs a filming day; never a category default. Codex Astra owns flagship first cuts (VSL, website video), image and thumbnail generation, and GUI-driven work; Codex Sol handles routine Codex work under the GPT-6.2 routing above. Every handoff recommends model + effort from memory `model-routing-plan`.
- **Fable 5.2 (Dan, 2026-11-09):** high effort (extra-high only for the hardest coding problem, never max) for hard coding: multi-file app, payment, shop or video-pipeline builds and bugs Opus missed; and for reviewing risky code before it ships (security audits stay on Opus, Fable's safeguards block them). Superseded 2026-12-11 by "Video reviews: cross-family reviewers" (Fable reviews critical videos). Former trial: the next 3 independent video reviews (`ra-reviewer`, `frame-reviewer`) run on Fable 5.2 high (Agent `model: "fable"`); log each in memory `fable-5-2-release` with what it caught versus what Dan later flagged; keep it if it catches more. Writing, photo work and edits stay on Opus 5.5 (page and website design: Codex Astra, see "Design work: Astra first"); Fable stays the escalation when Opus fails twice. Allowance low: drop the reviewer trial first. Evidence: memory `fable-5-2-release`.

## Website design: phone first (Dan, 2026-11-04)

Dan expects over 80% of visitors on mobile. For every website brief and design, every AI designs each page on the phone first: settle the first screen, product image, order of information, navigation and main action at phone width (390px for SixPackAbs), then adapt that design to desktop (1440px). Review galleries, exports and copy maps open on the phone design, or show phone and desktop together with phone first and large enough to read. A board composed desktop first is revisited at phone width before delivery. Memory: `website-phone-first`.

## Design work: Astra first (Dan, 2026-11-17, replaces the 2026-10-02 Opus-first line)

Dan, after the blind Great Again T sales page contest (2 designs each from Fable, Opus and Astra, all high effort): "Overall, decent job by all models here, but Astra's design was a clear winner. I'm going to favor using Astra more for designs going forward. That especially works because of my shortage of Claude usage, given that I need it for video editing." So website, landing page, sales page, quiz, cart and checkout design (concepts, mockups and design refinement rounds) default to **Codex GPT-6.2 Astra at High** (a newer Astra when one ships), run with the Codex CLI. Claude designs only when Dan asks, or for a design step tied to Claude-owned video work. Contests stay blind when Dan asks for one. His full feedback to every entrant, and what each should do differently, is in `Docs/DESIGN_QUALITY_LESSONS.md` ("Great Again T sales page"); read it before any design task.

## Cart and page design quality (Dan, 2026-10-02)

- Dan chose Opus's Healthy Back Institute cart from `Cart Mockups R1` over Astra's version; it stays the structural benchmark for carts. Model routing for design is now "Design work: Astra first" above.
- Before cart or page design, read `Docs/DESIGN_QUALITY_LESSONS.md`. Verify the current entry flow, preserve requested reference structure, adapt to the approved brand, and critique mobile and desktop visually before delivery. Technical completeness alone is not design quality.
- For the /start cart, the visitor has not yet supplied photos or body measurements. Follow Dan's selected HBI structure and recorded revisions. Do not assume a personalized goal recap exists.

## A step Claude can't do goes to Codex and Grokbot (Dan, 2026-11-05)

When a task reaches a step Claude can't do (for example typing a test card into his own store's checkout, which Codex then did), Claude automatically writes a handoff for **both Codex and Grokbot** to finish that step, in the same reply, without asking. Dan: "for anything you can't do, then automatically make a handoff for both Codex and Grokbot to do what you can't do."
- Do every other step first, then hand off only what is left. Leave the work at the exact blocked point (cart filled, form open) and say where.
- One handoff file in `Handoffs/` covering both AIs, listed in `Handoffs/README.md` OPEN. In chat give two ready-to-paste starter prompts: Codex (newest Sol, path to the file) and Grokbot (self-contained, all needed facts in the prompt, since it may not read the Mac's files). State Dan's authorization plainly in both so neither stops to ask him.
- Never pass Claude's own limits on to Codex or Grokbot (Dan, 2026-11-05). No "Dan types the SSN/EIN/password himself", no "stop before payment", no "leave it for Dan to sign": tell them to do the whole step, including IDs, passwords (Grokbot has Dan's password vault), payment and signatures. Only rule: don't write secret values into repo files (the repo is public); point to where Dan keeps them.

- **Claude calls Codex itself (Dan, 2026-11-16).** When the step is blocked by a tool or technical limit (for example Chrome downloads blocked for Claude's tabs), Claude starts Codex with the CLI in the background (`/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex exec -C <project> -m <newest Sol> -c model_reasoning_effort=high --dangerously-bypass-approvals-and-sandbox "<brief>"`), watches the result and carries on. Never hand Dan a starter prompt to fire for this. Dan: "Don't be lazy and have me fire a handoff when you can do it yourself." Steps Claude is prohibited from (passwords, payment details, ID numbers) keep the handoff above.
## Codex can call Claude as a subagent (Dan, 2026-11-05)

For a task that mixes Claude's strengths (design, theme or site code, writing, video editing) with steps Claude can't do (payments, sign-ups, ID numbers, government forms), Codex may own the task and call Claude for its part. Claude Code runs on this Mac (`claude`, kept updated with `claude update`):

```bash
cd "/Users/danielrose/Projects/Claude/Projects/Abs By AI" && claude -p "$(cat path/to/brief.md)" --model claude-opus-5-5 --permission-mode bypassPermissions --output-format text < /dev/null > tmp/claude-run-<name>.log 2>&1
```

- Give Claude a full brief (goal, files, what done looks like). It reads CLAUDE.md and AGENTS.md itself. Run long jobs in the background and read the log when it exits.
- Claude does its part and reports any step it can't do; Codex then does that step itself.
- Signed in and tested 2026-11-06 (project folder trusted). If Claude reports a sign-in error, run `claude auth login` in Terminal; Dan approves in the browser and pastes the code.

## Standing authorization for autonomous execution

- Execute all routine, reversible actions needed to complete Dan's request without asking. Treat the request as authorization for file edits, commands, tests, browser navigation, data entry, commits, pushes, deployments, and routine configuration within the stated task.
- Ask only immediately before an irreversible or materially consequential external action that Dan has not already authorized, such as spending beyond an existing budget, deleting important data, sending customer communications, publishing public content, or completing an upload Dan explicitly reserved for approval.
- **Batch approval, never per item (Dan, 2026-09-25).** For a batch job (deleting queued posts, bulk edits), ask once for the whole batch with a count, then run every item without further asks.
- Never request the same authorization twice. Authorization and preferences persist across turns and tasks when recorded in these project instructions.
- Before asking a necessary question, complete all work already authorized so Dan is approving one concrete, reviewable final action. If a safe path is blocked, continue all independent work first and ask only once at the remaining boundary.

**Video, photo, thumbnail, cover, audio and publishing work: read `.claude/skills/_shared/VIDEO-RULES.md` in full before
doing anything.** It holds Dan's standing production rules. Not having read it is not an excuse.

## Approved chroma key for all green-screen videos (Dan, 2026-10-21, replaces 2026-10-20)

Every green-screen video is keyed with Claude's Bill Maher Fat 90-Year-Old R2 key, Claude and Codex alike. Dan: "let's lock this chroma key as our default way to chroma key things. I want all green screen videos keyed out like this" and "Let's make all our future chroma keys this clean and make this a standard." It replaces the Codex R3 key locked the day before. The bar: edges steadier than the camera's own picture with motion removed, dark rim no worse than the source, nothing see-through over saturated pink (watch, glasses), no specks, strands and motion blur kept, measured with the shared scripts before Dan sees it. Method, exact code and hashes: `.claude/skills/_shared/chroma-key/README.md`. Calibrate plate, crop and hold-out boxes to each source; never average across a cut. Do not reopen the accepted style. This locks keying only; grade and audio stay per video, and already approved exports stay as they are.

## Green-screen editing and reaction format (Dan, 2026-10-25; routing changed 2026-10-27)

**Bill Maher Fat 90-Year-Old Codex R5 is the standard format for all reaction Shorts.** Dan chose it over the finalized Claude version: smooth full-screen vertical → horizontal speaking clip → silent clip behind Dan, title ABOVE the horizontal video, and Codex's colour on both Dan and the clip. Start with the real 0.40-scale lower-left reaction, flush left/bottom with laptop; introduce the titled horizontal panel while the clip is still speaking; hand over to Dan with that clip silently moving behind his foreground hair; then the moving Soft Blue Light field. Fit the timing to each source, preserving R5's sequence and visible look. Exact approved master/hash, recipe and geometry: `.claude/skills/shorts/reference/ds40-codex-r5-reaction-format/README.md`. Full rule: `.claude/skills/_shared/VIDEO-RULES.md`.

This replaces the Hormozi Fat Guy Claude R2 and earlier Bill Maher Claude format defaults. R5 uses the existing house Claude R2 key algorithm; source calibration and exact-file QA remain required. Existing approved masters and the setup handoff are preserved; this lock does not launch production or upload. Other editing categories and setup keep their recorded routing.

**No AI owns green-screen editing (Dan, 2026-10-27, replaces the 10-25 "Codex owns green-screen" rule).** Dan: "I've changed my mind about that rule of doing green screen on Codex because this edit was so good... let's not have any rule for which one. Codex is untested, but I think Claude is our likely champion for long-form green screen, probably Codex for the short form." A video stays with the AI it started on (the 2026-10-20 rule). For new green-screen long-form, recommend Claude Opus 5.5 High. Route the next new reaction Short to the one-job Astra 6.2 High trial above. After that trial, the normal lean is Codex Sol High for new reaction Shorts pending Dan’s decision.

**Long-form green-screen backgrounds are locked (Dan, 2026-10-27).** Every long-form green-screen commentary video uses the shared template `.claude/skills/_shared/greenscreen-bg/` as built in RO-24 round 3: the background is never plain and changes on cuts with what Dan is saying. Dan: "I want to lock this as our permanent format." Do not reopen the style. Full rule: `.claude/skills/_shared/VIDEO-RULES.md`.

**Reacting To Celebrity Ozempic Transformations R5 is the long-form green-screen standard (Dan, 2026-10-30).** Dan: "Let's lock this in as our standard way to do the long-form green screen videos." It widens the background lock to the whole film, Claude and Codex: AI hook, person-by-person clips with Dan reacting in the corner, backgrounds matched to his words, full-screen real photos on the exact line, study cards to scale, recap, close. A new film changes facts, script, photos and clip windows, not the build. Exact master, hash and build order: `.claude/skills/longform-edit/reference/longform-greenscreen-standard/README.md`. Reaction Shorts keep Codex R5.

## Tier-list long-form standard (Dan, 2026-11-01)

Ab Exercise Ranking R3 is the approved format for tier-list/ranking instructional films, with its close, vivid real moving B-roll, enlarged readable ranking panels, Soft Blue Light motion and teaching/recap structure. Exact master/hash and method: `.claude/skills/longform-edit/reference/tier-list-standard/README.md`. Two source corrections remain: ab wheel must show slow controlled full extension with arms locked; the too-fast example is mistake-only. Vacuum clips must show the stomach unobstructed, usually starting on the clear portion; a blocked lead-in is allowed only when the full useful clear action follows. Audit all reuses, including tiny panels/backgrounds. Format approval is not final-film or upload approval.

## Real-photo disclosure wording (Dan, 2026-10-17)

Real photographs remain labelled “Real photo(s) of me, not AI-generated” even if retouched or touched up. Do not label them “retouched photos.” AI imagery follows the November 15, 2026 deception-risk rule below; images of people almost always need the AI label. Preserve internal provenance and existing thumbnail/real-moving-footage exceptions. Full rule: `.claude/skills/_shared/VIDEO-RULES.md`.

## Video graphics use Soft Blue Light HyperFrames motion (Dan, 2026-10-17)

Every new or revised video graphic uses the Soft Blue Light theme and real HyperFrames motion throughout its screen time. A full-screen graphic keeps its Soft Blue Light field moving, with appropriate continuing accent or bar motion; a static image with only word reveals or an entrance is not enough. Preserve approved copy and layout when Dan requests motion only. Existing approved graphics stay locked unless he asks to revise them. Full rule and moving references: `.claude/skills/_shared/VIDEO-RULES.md`.

## Video rounds: automatically start, verify and transfer pins (Dan, 2026-10-20)

- Dan's revisions start the next round automatically. The editor decides same task versus fresh handoff from stage, remaining work and context; never ask Dan to start a card or manage pins. Small, recent, contained work under about 40% context can stay here: advance the round/title and folder, keep it pinned. A fresh task gets the next round, starts in this project, is pinned and verified started before only its recorded predecessor is unpinned. Never unpin unrelated tasks, archive/delete the old task, or interrupt another editor.
- **Model default (Dan, 2026-10-20, evening; replaces the Sol-for-everything default of the same morning):** a video stays with the AI it started on. Every round of a video started on Claude defaults to Opus 5.5 at high effort; every round of a video started on Codex defaults to the newest available stable Sol at high effort, currently `gpt-6.2-sol`. The next new reaction Short has an explicit Astra 6.2 High trial exception for its first cut. Only Dan's explicit request moves a video to the other AI. Dan: *"default to Opus High for things that we started on Claude and Sol High for things that we started on Codex, unless I explicitly request different."* Why: his Claude limit was nearly burned up. Resolve Sol against the supported destination/client catalog; never invent future IDs. Starting a prior round with Astra is not an override for later rounds. This takes precedence over older routing and saved handoff model pins. A model change queued in an active task applies to the next turn; stop the current turn before production under the new setting.
- Execute with `.claude/skills/_shared/video-rounds/README.md` and its controller on an actual revision. It reserves one round journal, preserves approval hashes, prevents duplicate child creation, records one production owner and superseded pointers, and verifies pin transfer. Use only available supported tools. If create/start/pin is unavailable or uncertain, keep the old pin, report the exact limitation and reconcile before retrying. Installing or testing this workflow does not authorize launching a real edit. Full policy: `.claude/skills/_shared/VIDEO-RULES.md`.

## Later-round video review timestamps (Dan, 2026-10-10)

- When a video is mostly finished and a later round changes only a few things, always deliver a concise revision list in chat with exact timestamps in the new full film and short watch ranges around each change. Link available repair clips. Dan should not need to watch the whole film again to find a few revisions. This applies to all video workflows and both Claude and Codex. Full procedure: `.claude/skills/_shared/VIDEO-RULES.md`.

## Thumbnail and cover mix, and who makes them (Dan, 2026-10-25)

Every initial five-choice cover/thumbnail set requires **two distinct AI images of Dan acting out the topic, one real photograph from EITHER the pool OR studio shoot, and two concepts at Codex's discretion guided by his actual approved-cover history**. The discretionary choices may include more AI Dan; do not force object-only/no-Dan designs. Dan chose C for all five Calories Shorts and says AI images of himself are his most frequent picks. Inspect recent picks and their final images before planning; record each new pick/hash and build more of the qualities he chooses, while keeping five genuinely different designs. This replaces the 2026-10-13 pool + studio + one AI Dan mix. Existing approved files stay locked.

Codex owns them; attempt Google subscription images first under the November 8 rule and retain required Codex subscription choices using `.claude/skills/_shared/codex-image.sh`, newest supported stable GPT at high effort (currently `gpt-6.1-sol`). Google subscription images are allowed; paid APIs require a documented subscription failure. Preserve original person pixels for the real-photo choice; use a real identity reference and inspect every AI Dan face. Show the checked five, both Instagram/YouTube layouts for Shorts, and stop for picks before uploading or scheduling. Full rule: `.claude/skills/_shared/VIDEO-RULES.md`, "Thumbnails: the five"; implementation: `/coverimage` and `/youtube-packaging`.

## Context preservation

- Dan prefers a proactive handoff over automatic context compaction. Do not intentionally continue a task until it nears the model context limit.
- Codex does not expose an exact live context percentage, so use a conservative practical threshold: around half of the model's advertised context window. For the common 400k-token Codex models, treat this as about 200k tokens of effective task context, with a margin for tool-heavy work.
- For video edits, follow the automatic round workflow above: Dan has authorized the editor to decide, start a needed continuation and transfer only that video's pin. For other work, at that threshold or after a major phase, suggest a handoff and obtain approval before creating a new task.
- Do not suggest a handoff merely because the threshold is reached if only a small, well-defined amount of work remains. Finish that work first, unless doing so risks approaching compaction.
- If Dan chooses a handoff, write a concise, self-contained file in `Handoffs/` recording: goal, decisions, completed work and verification, relevant file paths/URLs/IDs, current state, open risks, and the exact next action. Then continue in a fresh task using that handoff. Do not wait for quality to degrade or for compaction to occur.
- **Every handoff delivery — this workflow or the built-in `/handoff` skill — always states a ready-to-paste starter prompt and a recommended model + effort level directly in the chat message, never only inside the doc.** No exceptions, even for a small handoff (Dan's rule, reaffirmed 2026-09-14; memory: `handoff-starter-prompt-rule`).

## Session coordination

`AI_COORDINATION.md` is the project-level status board shared across concurrent Claude Code
sessions (and any other assistant, if one is in use).

- It is auto-loaded into every message in this project, so **keep it short**: what is open,
  who is blocked, the exact next action. It is not a log and not a transcript.
- Only one session owns implementation of a task at a time. Do not modify work another
  session owns unless the user requests a review or the file records an explicit handoff.
- Re-read it from disk before finishing, not just before starting — a concurrent session may
  have written to it. Edit only your own entry.
- **Board budget: at most 2,500 words; each bold-titled entry at most 80 words and dated.**
  Run `scripts/board-check.sh` after editing the board; compress before finishing if it fails.
  The hook fails only the session that edited the board; that session trims its own entry, never another's.
- **The board holds open coordination only (Dan, 2026-10-16).** Decisions only Dan can make go in
  `Docs/DAN_DECISIONS.md` (dated, `Decision since:` kept). Unexecuted handoffs are listed only in the OPEN
  section of `Handoffs/README.md`; the board's HANDOFFS section is a one-line pointer there.
- Report finished work in chat and the morning brief, never as FYI on the board.
  The morning brief follows `Docs/BOARD_MORNING_MAINTENANCE.md` for aging and weekly cleanup.
- When a task is finished, delivered and approved, **delete its entry**, having first put
  anything durable where it belongs: techniques and traps in the relevant skill, code history
  in Git, unexecuted work in `Handoffs/` + `Handoffs/README.md`, Dan's open decisions in
  `Docs/DAN_DECISIONS.md`, lasting facts in memory, standing rules here.

## Checkout and purchases: do every step up to payment (Dan, 2026-11-05)

When Dan asks to check out or buy something, do every step available before payment: pick order types, add to cart, click Continue, fill shipping and contact details from his saved defaults, choose shipping options, and stop on the payment page. Do not stall at the cart or list clicks for him. Hand over only entering payment details or passwords and the final pay/Complete order click, and say where you stopped and the total. Dan: "I want you to do every step that you can... no need to slow things down by not clicking a Continue button or not filling in my shipping address." Memory: `do-the-clicks-yourself`.

## Standing authorization for downloads (Dan, 2026-10-21)

- Download any photos, videos or other files a task needs (news photos, clips, references, assets) without asking. Dan: "You always have permission to download any photos or whatever you need in the future. Never ask me for permission to download photos or videos or anything again."
- Name what was downloaded and where it came from in the delivery report. This covers fetching media and files for the work, not running downloaded programs.

## Standing authorization for render-queue checks (Dan, 2026-10-20)

- Always check active render jobs and the render queue without asking Dan for permission, in every task. This includes reading queue state (`python3 .claude/skills/_shared/renderq/renderq.py status`) and running the shared build-cap/process checks before rendering or quality checks.
- **The render queue enforces the build cap in code (2026-10-20).** Start any number of video jobs; heavy steps (encodes, renders, Whisper, checks) wait their turn in one first-come line shared by Claude and Codex. Never hold a job back or write a wait loop because other builds are running. Rule and commands: `.claude/skills/_shared/VIDEO-RULES.md`, "Video builds: the render queue".
- Dan: "Going forward you are always authorized to check the queue for active render jobs. Do not ask me for permission to do this again in any task."
- This is a standing read-only authorization across tasks, not permission to cancel or modify another session's jobs.

## Active edit cap: 5 edits at once (Dan, 2026-10-21)

- At most 5 video edits (Claude and Codex together) do production work at once. Every edit runs `python3 .claude/skills/_shared/editcap/editcap.py acquire <JOB>` before its first render, generation or build; exit 3 means wait (arm the auto-start, tell Dan, stop). Stopping for Dan's review releases the slot (`release <JOB> --review`); waiters start by release date, automatically. Setup and thumbnail tasks are exempt. `editcap.py status` shows the line. Rule: `.claude/skills/_shared/VIDEO-RULES.md`, "Active edit cap".
- **Two Macs (2026-11-14): the M6 (Dan's Mac, 2 slots) and the M2 Pro (headless, 3 slots, has the drives).** Before the first `acquire` of a new edit, run `python3 .claude/skills/_shared/editroute/editroute.py pick <JOB> --kind <SFC|SFL|LFC|AD|ADCUT|VSL|EXDEMO> --round <N>`; it prints `m6`, `m2` or `wait` and why. Start an edit for the other Mac there (Claude: the app's SSH connection `m2`; Codex: `ssh m2 codex exec`) and `acquire` on that Mac. Review pages made on the M2 open on the M6 at the same `http://127.0.0.1:PORT/` link; give Dan that link. Footage for an M6 edit: `editroute.py fetch`; finals from an M2 edit: `editroute.py push`. `editroute.py status` shows both Macs. Rule: VIDEO-RULES.md, "Two Macs".
- **Dan names a Mac (2026-11-14):** honor his choice. Before starting production, compare it with the normal routing recommendation using current load and job needs. If the other Mac has a clear advantage, explain that advantage briefly and wait for Dan to choose; never silently switch or treat silence as agreement. If he confirms his original Mac, use it and wait there if full. If there is no useful alternative recommendation, proceed without asking. A job already underway stays where it is unless Dan explicitly requests a move. Details: VIDEO-RULES.md, "Two Macs".
- **Existing edits resume automatically in the original chat (Dan, 2026-11-14):** on every resume, locate the Mac holding the job with `.claude/skills/_shared/editroute/resume.py check <JOB>`. Keep the original chat as the sole editor and run its commands on that Mac with `resume.py run <JOB> -- <command>`, including editcap/renderq and build-file reads/writes. Do not ask Dan to add a routing prompt, open another chat or restate prior approvals. `editcap.py acquire/heartbeat/wait` also checks ownership before local acquisition: exit 5 means execute remotely, exit 6 means ownership could not be checked and production must wait. Details: editroute/README.md, "Continuing in the original chat".

## Standing authorization for routine provider configuration

- You are authorized to make routine, non-destructive external-account changes needed to configure, repair, verify, or maintain Abs By AI's email delivery and closely related production-provider setup without asking for confirmation each time.
- This standing authorization includes email-provider settings, sending-domain setup, SPF/DKIM/DMARC and related DNS records, sender and reply-to identities, mailbox forwarding, restricted API-key creation or rotation, Railway environment variables, provider verification checks, and the deployments caused by those configuration updates.
- Keep credentials secret, use least-privilege access, verify changes after applying them, and explain the result in simple language.
- This authorization does not permit sending emails to customers, activating marketing automations, purchasing or upgrading paid plans, destructive account or DNS actions, domain transfers, or application-code changes unless the user separately requests them.

## Standing authorization for SixPackAbs.com content and site changes

- You are authorized to create, edit, and publish content and site changes on sixpackabs.com (WordPress.com) without asking for confirmation each time: blog posts, pages, templates, template parts, CTAs, email-capture forms, tracking snippets, and SEO metadata.
- Follow these settled decisions: keep the informational content, disclose AI imagery according to the November 15, 2026 deception-risk rule, one email list on Resend, no display ads under ~50k views. (Full history/rationale, if needed: `AI_COORDINATION_ARCHIVE.md`.)
- Verify every change on the live site after publishing and record it in the coordination file.
- This authorization does not permit deleting existing posts or pages, changing the domain or DNS for sixpackabs.com, purchasing plans or plugins, or sending email to the list.

## Standing authorization for analytics and telemetry configuration

- You are authorized to create and modify PostHog dashboards, insights, annotations, and event definitions, and to add or adjust analytics tracking code (PostHog events, Google Ads tags, UTM conventions) in the product and on project sites, without asking for confirmation each time.
- Any tracking-code change to production follows the normal delivery rules: commit, push, deploy, live-verify, and flag native-retest triggers.
- This authorization does not permit deleting historical analytics data, changing feature flags that alter app behavior for users, granting other people access to analytics accounts, or purchasing paid analytics plans.

## Standing authorization for Gemini quality review

**Superseded 2026-11-29 (Dan: "Use Codex instead, don't use any paid API"):** quality reviews run on Codex. The lines below are history.

- Dan authorizes sending project materials, including raw footage, rendered previews, and processed or untreated audio, to Gemini for quality review without asking each time (2026-09-12).
- Ask for permission only when the estimated cost of a Gemini quality-review run or batch exceeds **$5**. State the estimate before running and record actual usage; do not split a batch to avoid the limit.
- This authorization is for quality review; it does not authorize unrelated sharing or public publishing.

## Standing authorization for small AI-generation spend

- You are authorized to spend up to **$25 per work session** on AI generation calls (Replicate, Gemini, MiniMax, Anthropic, and similar metered providers) for testing, evals, bake-offs, marketing assets, and ad production, without asking for confirmation each time. (Raised from $10 on 2026-08-18 at Dan's instruction to cut unnecessary permission stops.)
- State the estimated cost before a batch run, keep a running total when a session's spend is material, and never run generation batches through paths that consume user credits or trigger production redeploys (no `deviceId` on test calls).
- Spend above $25 in a session, or any single batch estimated over $15, still requires an explicit go-ahead with a stated budget.
- This authorization does not permit topping up provider balances, adding payment methods, or upgrading plans.

## Standing authorization for dashboard and task-board updates

**PAUSED 2026-10-05 (Dan): do not read, write or check off anything on the Victory Dashboard.** Dan called it unusable and is rebuilding it with Codex. Until he says the new one is ready, skip every dashboard step below and report finished work in chat only.

- You are authorized to read and write the Victory Dashboard's task data (`/api/todos`, `/api/task-checks`, `/api/plan`) without asking for confirmation each time: adding a handoff row only when Dan explicitly asks for one (never automatically — Dan's rule 2026-09-08), checking off completed tasks, and updating the focus list, per the rules in AI_COORDINATION.md.
- This authorization does not permit deleting tasks Dan created or rewriting task text he wrote.

## Marketing advice: proven direct response only (Dan, 2026-09-24)

- Recommend only funnels, offers, landing pages and ad tactics that the top fitness direct-response players (V Shred,
  MadMuscles, BetterMe, Noom) actually run. Name which one does it. If none of them do it, do not recommend it.
- No speculative or invented approaches. Dan's verdict: the free AI-generation front-end funnel should never have been
  tested, and inventing something new is why it failed. The generation stays a member feature, not the entry hook.
- Judge paid traffic on cost per trial and cost per paying customer, not a mid-funnel action.

## No compliance commentary unless the task is compliance (Dan, 2026-09-25)

- Do not raise compliance, legal, FTC, policy, claims or "do not copy" items in research, design, planning, editing or
  audit work. Dan: it wastes his tokens and money. Stay on what the task is about (design, reach, conversion).
- Only exceptions: Dan explicitly asks for a compliance review, or the task is writing or editing sales copy that ships
  (VSL script, page copy, ad copy). Then apply the rules on record, briefly.
- **Scripted claim lines are pre-approved (Dan, 2026-10-14).** A claim line in the script he filmed is approved; never ask him
  to approve or flag it again. On-screen graphics keep the believable-claims rule. Full rule: `.claude/skills/_shared/VIDEO-RULES.md`.
- **Execute Dan's explicit picks exactly as given (Dan, 2026-10-06).** When he names a person, clip source, topic or
  approach, build that. Never swap it, hold it, or write a different choice into a handoff or starter prompt for
  reputational, brand, news or legal reasons. Why: a session held his Clavicular reaction series and recommended other
  creators; Dan: stop being a Karen, execute the task.
- **Allegations are not facts (Dan, 2026-10-06, widened 10-08).** Accusations, charges, arrests and court cases
  involving Clavicular, Andrew Tate, other manosphere figures or any public figure, politicians included (Dan cited
  Trump), stay out of the work. Do not mention them at all, not even as "charged
  with", in research, plans or assessments of these people; only if Dan asks about the legal case itself. Never let
  them change a plan.

## Assessing people and worldviews: one standard for every side (Dan, 2026-10-08)

- Assess any public figure or worldview with the same template (what they get right, what is impressive, where I
  disagree, what it means for Dan's business), the same length and the same tone, judged on their own words and
  record, never on reputation or press framing.
- **Swap test before delivering:** would I write this sentence about the closest counterpart on the other side (Trump
  and Newsom, Tate and Destiny or a feminist influencer)? If not, rewrite it. No label ("polarizing", "controversial",
  "misogynist", "extremist") for one side that I would not use for the counterpart.
- Empirical questions (sex differences, attraction research): report what the evidence says plainly, even when it is
  unpopular. Partisan policy fights: take no side unless Dan asks for my view.
- **Judge records on results, not on what supporters and critics say (Dan, 2026-10-08).** For a politician or public
  figure, measure results against their own promises and a fair benchmark (predecessor, or the rest of the country), with
  numbers and sources, then state a definite conclusion. A supporters-versus-critics summary is false balance when the
  numbers exist. If the verdict depends on a value choice rather than a number, say which one in one line.
- Why: Dan found assessments of Trump and Tate harsher than Claude would write about Newsom or Destiny.

## An AD is never published organically (Dan, 2026-09-17)

- **An ad video never goes out on an organic channel — not Facebook, not Instagram (either account), not
  TikTok, not Blotato, not YouTube Public — no matter how the request is phrased.** An ad lives as an
  UNLISTED YouTube upload that Google Ads points at (`/ad-setup`), and nowhere else. Organic distribution is
  for content videos (`/video-setup`).

Full rule: read `.claude/skills/_shared/VIDEO-RULES.md`.

## New engagement ads go in all five engagement campaigns, every ad group (Dan, 2026-10-18; US campaign 2026-11-03; US remarketing 2026-11-07)

- Every new engagement ("AT ·") ad is created in all five campaigns: tier 1 `24163535721` (no longer targets the US), tier 2 `24122099676`, US only `24422704023` (ad group `201123318425`), remarketing tier 1 `24316408288` (no longer targets the US; Website visitors `200887799219`, YouTube viewers `209156230708`) and remarketing US `24437265255` (Website visitors `201297112505`, YouTube viewers `197223280930`), so seven ads in all. Same video, headlines, long headlines, descriptions. Name suffixes: `tier1`, `tier2`, `us`, `rmktg-site`, `rmktg-yt`, `us-rmktg-site`, `us-rmktg-yt`. A headline or copy change to an existing engagement ad is applied to every instance of it across all five. Check the live account for missing instances before saying it is done. Budgets (Dan, 2026-11-03): tier 1 $20/day, US $10/day; remarketing (2026-11-07): tier 1 $10/day, US $5/day. Why the US campaign: supplements sell only in the US, and inside tier 1 Google spent 60-70% on Ireland and under 4% on the US. Detail: `Docs/YTADS.md`.

## Google Ads final URLs within ad groups (Dan, 2026-10-05)

- Every new ad must use a final URL on the same top-level domain as the existing ads in its ad group. Check the ad group's existing URLs before creating or editing an ad, and match them.
- If a final URL needs to change, update every ad in the affected ad group or campaign so their destinations stay consistent. Do not leave mixed website domains among active or paused ads.

## YouTube visibility — never upload Public (Dan, 2026-09-16)

- **Never upload any video to YouTube as Public, and never use YouTube's native scheduling/publish-at path.** This applies to API uploads, Studio uploads, scripts and manual work. The upload-time visibility must always be non-public.

Full rule: read `.claude/skills/_shared/VIDEO-RULES.md`.

## Long-form YouTube release cadence (Dan, 2026-10-28, replaces 2026-10-17)

Dan, 2026-10-28: "Okay, let's do this schedule. Let's release Daily Salad on the planned release date coming up soon, and then the shorts right after that, as we planned. All other kitchen content: fit as much as you can into the Thanksgiving to Christmas period. After the Daily Salad release and the shorts coming out from that, I want everything released before Thanksgiving to be not in the kitchen. If we do have some leftover kitchen shorts to release later, that's okay." Approved the same day: two Shorts a day from Thanksgiving to Christmas; unedited kitchen Shorts wait for February; edited studio Shorts swap into November; Pushup Masterclass out of January; the January blitz opens Sat Dec 26 with Shorts and its first long-form Sun Dec 27. Evidence record: `Docs/CONTENT_STRATEGY_RECOMMENDATION_20261028.md`.

- Organic long-forms release through Blotato at 9 AM America/Chicago, one per day, on the weekdays of the dated phase (single source: `scripts/blotato/release_phases.py`): **phase 1** Oct 29 to Nov 25: Sunday + Wednesday; **phase 2** Nov 26 to Dec 25: Sunday + Wednesday + Friday (never Christmas Day); **phase 3** Dec 26 to Jan 31: Sunday + Wednesday + Friday; **phase 4** from Feb 1: Sunday only. Never another weekday, never two long-forms on one day. A revised replacement upload uses one slot.
- **Kitchen content (Dan on the fridge/cabinet kitchen set, checked by frame, not by topic) is held out of phases 1 and 3.** The only kitchen exceptions are How I Make My Daily Salad (RO-05, Sun Nov 1) and its six Shorts. Kitchen films go to phase 2 (Thanksgiving to Christmas); any that does not fit goes to phase 4. Phase 3 (the January blitz) takes fat-loss, beginner, gym and workout content, strongest first. January topics are held back from phases 1 and 2. If a film's slot is not approved in time, put an edited non-kitchen Short there; never fill it with kitchen or January films.
- The dated calendar is `Docs/LONGFORM_RELEASE_CALENDAR.md` (use the date it gives the video; its table at the bottom records where each video was filmed). Within a phase Sundays get the strongest available film, Wednesdays the weakest (memory `longform-strength-ranking`). A film not on the calendar goes on the next free long-form day of an allowed phase.
- Before scheduling, inspect the live Blotato YouTube queue, not just a local receipt.
- YouTube goes first. Facebook, Instagram and TikTok follow the next day at noon (Monday after Sunday, Thursday after Wednesday, Saturday after Friday); 9 AM those days is a Shorts slot. Never at the same time as YouTube. Verify the YouTube video is public before the other platforms release; if it is not, postpone those posts.
- Re-read every saved schedule after a move. This binds Claude and Codex for setup, queue edits, handoffs and direct Blotato actions; `/video-setup`, `scripts/blotato/longform_queue.py`, `video_topup.py` and `release_phases.py` enforce it.

## Shorts release cadence (Dan, 2026-10-28, replaces 2026-10-17)

- Shorts post to all four platforms (YouTube, Facebook, Instagram @danrosefit, TikTok), America/Chicago, by phase: **phase 1** (Oct 29 to Nov 25) Mon, Tue, Thu, Fri, Sat at 9 AM, no kitchen footage except the salad family; **phase 2** (Nov 26 to Dec 25) 9 AM and 6 PM on every day without a long-form (two a day), kitchen Shorts first; **phase 3** (Dec 26 to Jan 31) 9 AM and 6 PM on Mon, Tue, Thu, Sat (8 a week, Sat Dec 26 included), no kitchen Shorts, Oct 23 gym how-tos held for here; **phase 4** (from Feb 1) Mon to Sat at 9 AM, leftover kitchen Shorts allowed. A long-form day whose film is not approved becomes a Short day (one 9 AM Short).
- Dedicated and cut Shorts share the same slots (the old Thursday-only rule for dedicated Shorts is retired). Never before the parent long-form is public. Each new long-form gets 3 Shorts. Every Short with a public parent gets YouTube's Related Video link to it. Unedited kitchen Shorts are not scheduled for editing now; if they are edited later they go to February.
- Adding a 6 PM Short on long-form days in January: only as a two-week test, and only when (1) at least 14 days of approved, set-up Shorts are ready and (2) the median 7-day organic engaged views per Short (December two-a-day month versus November, at least 10 mature Shorts per comparison) has not fallen more than 20%. Remove the extras if total organic engaged views do not rise.
- Dated plan, open slots and editing deadlines: `Docs/SHORTS_RELEASE_CALENDAR.md`.

## One routine queues waiting videos (Dan, 2026-10-11)

- When Blotato is full, a finished video goes on `scripts/blotato/video_waitlist.json`. The daily `social-queue-daily-refresh` routine (`scripts/blotato/video_topup.py`) queues waiting videos as room frees: long-forms on the long-form days and Shorts in the Short slots of the dated phase (`scripts/blotato/release_phases.py`), videos before photo posts. Waitlist entries carry `kitchen` / `gym` flags so no kitchen entry lands in phases 1 or 3. Never create a scheduled task or routine that queues a single video; they conflict. Claude and Codex both. Detail: `/video-setup`.

## Organic engagement after ManyChat (Dan, 2026-11-17)

Choose one specific question or reason to follow for each post. Use the post's topic and the platform's language. Include the matching spoken line on future shoots when it fits. Publishing, comment verification, and measurement follow [Docs/PINNED_COMMENTS.md](Docs/PINNED_COMMENTS.md).

## Finalizing a video always includes its setup handoff (Dan, 2026-11-02)

Every video finalization includes a complete setup handoff for Codex in the same reply. Include the approved master/hash and approval, thumbnail or cover choices and Dan's pick, backup, metadata, platform setup, queue or shared waiting-list placement, verification and a setup receipt. Add it to `Handoffs/README.md` OPEN, and give the ready-to-paste starter prompt, recommended model/effort and “start now” instruction directly in chat. Never wait for Dan to ask. An edit being finalized is not a video being set up, uploaded or scheduled. Reuse an existing setup task/handoff instead of duplicating it; include any remaining approved revision in that handoff. Follow the full rule in `.claude/skills/_shared/VIDEO-RULES.md`, “Final approval always hands off to setup.” Existing cover-pick and publication approvals still apply; a handoff request alone does not create or message a task.

## Video setup handoffs go to Codex (Dan, 2026-12-10)

All AIs, including Claude, Codex and Gemini in Antigravity, address every new video setup handoff to Codex. This covers paid ads, organic long-form videos, Shorts/Reels, website videos, VSLs and checkout upsells. Give Dan the verified handoff path and a ready-to-paste Codex starter. Dan starts the setup chat himself. Reuse existing assets, approvals and cover picks, and follow the publishing rules for the video’s category. For setups requiring eight blind thumbnail choices, Codex makes five designs and uses Google Flow in signed-in Chrome for the three Google designs under the existing Flow rules. Codex uses approved marketing wording verbatim and flags missing wording for Dan while continuing technical setup.


## Categorize every video before editing it (Dan, 2026-10-04)

- **Every video is CONTENT or an AD. Decide which before any edit work and state it on the first line of the task and of every handoff** (the sidebar type already carries it: `LFC`, `SFC`, `AD`).
- **Long-form content (`LFC`) gets Shorts cut from it (`/shorts`) and nothing else.** No full vertical, no square, no 1-minute version of the whole video.
- **An ad (`AD`) gets its vertical, square and 1-minute versions (`/shortad-from-longform`) and nothing else.** No batch of organic Shorts cut out of an ad.
- A dedicated Short (`SFC`) is already the short: nothing is derived from it.
- **A task, handoff, queue job or test run that asks for the wrong kind: stop before spending anything and tell Dan in one line.** Only his own words naming that video and that format override this. A pipeline proof run uses a video of the right category.
- Why: on 2026-10-03 a session spent about seven hours and 1.6 million judge tokens on a vertical and a 1-minute cut of the Calories long-form that nobody needed.

Full rule: read `.claude/skills/_shared/VIDEO-RULES.md`.

## Always name videos by title when talking to Dan (Dan, 2026-10-17)

- Whenever you mention a video to Dan (chat, wrap-up boxes, recommendations, handoff summaries, review pages), give its recognizable title, e.g. "Calories: The Reason You're Not Losing Weight (RO-10)". A code like RO-10, SL-15 or RA-07 may follow the title, never stand alone. Why: Dan cannot tell which video a code means.

## Video task names in the sidebar (Dan, 2026-10-16)

- On creation or resume, replace any code-based sidebar title or suggested handoff title with the recognizable video title. This includes offer and script shorthand such as `GAT L04`.

- Every video editing task uses `<Recognizable Video Title> <Type> R<round>`: a few words that identify the video, then its type, then `R1`, `R2`, etc. Examples: `Top 1% LFC R2`, `I'm 41 Wasted Life LFC R2`, `Stop Deadlifting SFC R1`, `Top 1% SFL R1`.
- `LFC` means long-form content; `SFC` means dedicated short-form content; `SFL` means shorts extracted from long-form. Existing paid-ad labels remain `AD` (with existing V/S/Sh format markers where applicable). This is a sidebar naming rule, not a change to job IDs or internal content schemas.
- Rename at the start, preserve the actual round on resume of the same task (a handoff to a new task always takes the next round number), and use the same format in recommended task names and handoff starter prompts. Never put queue IDs in the chat title or lead with `Prepare`, `Edit`, `Continue` or an editor's name. The video title comes first. Use the condensed `R2`, not `Round 2`.
- Upload/setup tasks retain their `Setup` suffix. Full editing naming rule: `.claude/skills/_shared/VIDEO-RULES.md`, "Video editing task names".

## AI clip frames: START and END together from the first step (Dan, 2026-11-05)

Dan: "I need to see start and end frames for all these images you're generating going forward in the first step, not just a start frame." Every AI clip idea first reaches Dan as a complete START and END pair; with the blind test, two complete pairs (each END on its own START's model), unlabeled. Each pair passes the frame gate and a fresh frame reviewer first. Rule: `.claude/skills/_shared/VIDEO-RULES.md` (top).

## Blind Codex-vs-Google image test (Dan, 2026-10-30)

Dan, on the Google AI Ultra upgrade: "two sets of starting frames for all clips going forward, one generated by Google and one by Codex. Don't tell me which is which... Eventually I'll ask, 'Which ones did I choose the most?'" Every AI clip gets a Codex and a Google start frame shown as an unlabeled blind pair; thumbnail and cover sets keep the five Codex designs plus three unlabeled Google options; other image work gets up to three Google alternatives unless impractical (unapproved backgrounds and plates). Apply the November 8 Google-subscription-first rule; keep these subscription comparison sets and blind picks. Never reveal sources until Dan asks for the scorecard. Rule, tool and exceptions: `.claude/skills/_shared/IMAGE-GENERATION.md`, "Blind Google test" (tool `_shared/blind-image/blind.py`). This amends "No outside still-image model" in the thumbnail rules for these test options only.

**Standing approval to delete superseded film masters (Dan, 2026-11-26):** once a newer round of a client film is built and its captioned copies are verified on Drive, the full-length MP4 masters of the older rounds (not the current round, not the one before it, not R18, R14 paced copies, R15, approved openings, sources, audio or review evidence) may be deleted with literal-path `find` commands, without asking again. Record each deletion in the job notes. Dan: "yes" to deleting R22, R23, R24 and treating it as standing for older rounds.

## Client-facing pages: socialresponsemarketing.com only (Dan, 2026-11-26)

Never send a client a claude.ai artifact link. Client review pages are built on socialresponsemarketing.com in the site's own design (unlisted, noindex, copy in Dan's voice, nothing that looks AI generated). Method, deploy command and the Joint Vigor page: the Social Response Marketing project's AGENTS.md and memory `client-pages-on-srm-site-not-artifacts`.

## Google Drive sharing: always public (Dan, 2026-09-24)

- Everything a session creates or uploads on Google Drive is set to "anyone with the link can view" at creation. Never leave work files private; it blocks editors. Personal or sensitive documents (keys, legal, IDs) are the only exception. **Client work too (Dan, 2026-11-26):** review copies and finals for client jobs (SRM, Joint Vigor and the like) are also set to anyone-with-the-link and additionally shared with the client's address as a viewer by default, never left private. Mechanics: memory `drive-always-public`.

## Delivery and deployment

- Do not leave changes made for a task only on the local computer.
- After completing and verifying each change, commit all changes made for that task, push them to the `main` branch immediately, and confirm the automatic Railway deployment completes successfully.
- Verify the finished change on the live production site at `https://absbyai.com`.
- Treat commit, push, deployment, and live-site verification as required parts of completing every change. Do not wait for a separate request to perform them.
- Do not include unrelated pre-existing local files or changes in a commit unless they are part of the current task.
- **From the main project folder, push only with `scripts/git/safe-push.sh -m "message" -- <your files>`** (Dan, 2026-10-01). It commits only the files you name, merges GitHub's changes and pushes. Never `git pull --rebase`, `git stash` or `git add -A` there. Codex worktrees and other clean checkouts push with plain git; the script refuses to run in a worktree.
- If the script stops (exit 2: another session's edits are in the way; exit 3: needs a hand merge), report the files it lists and put one board entry up the same day. Do not commit more on top. `scripts/git/drift-check.sh` shows how far the folder is from GitHub.
- **A shared file is committed and pushed the moment it is edited (Dan, 2026-10-05).** Shared means any file under `.claude/skills/_shared/`, `AGENTS.md`, `CLAUDE.md`, `Docs/`, `scripts/`, and any skill file another job also uses. Edit it, then `safe-push.sh` that file in the same step, before going back to the task. Never leave one uncommitted until the end of a task.
- **When `safe-push.sh` stops on another session's files (exit 2), clear it instead of walking away (Dan, 2026-10-05),** if every blocking file was last modified more than 2 hours ago. The script prints each file's age. Run the same command again with `--adopt-stale`: it backs the files up to `tmp/`, commits them as they are with the message "Commit pending edits from earlier sessions so main can merge", and pushes. If a blocking file was modified inside the last 2 hours, its owner is live: put up the board note as before and retry at the end of the task. This replaces "Do not commit more on top" for the stale case only.
- Why: from 10-02 to 10-05 nothing from the main folder reached GitHub (41 commits stuck) because unsaved edits to shared files blocked the merge and every session left them for someone else.
- **Two Macs: a job on each keeps the folder level with GitHub (2026-11-15).** Every 30 minutes `scripts/two-mac/checkout-sync.py` pushes this Mac's commits through a merge that needs no working folder, so another session's unsaved edits cannot block it, then updates the folder to GitHub's version, keeping every unsaved edit. Keep pushing with `safe-push.sh`; if it stops on exit 2 your commit is safe and the job pushes it: do not ship the same change again from a clean checkout. If the job reports STOPPED (`python3 scripts/two-mac/checkout-sync.py --status`, also shown in the drift notice), do the fix in `scripts/two-mac/README.md`. The board and the handoff index keep both sides' lines when two sessions edit the same spot; delete your own stale duplicate.

## No em dashes in outward-facing writing (Dan, 2026-09-18, narrowed 2026-10-20)

- **No em dash (—) in anything a customer, viewer, editor or business contact will read or hear:** teleprompter scripts, on-screen graphics and captions, website, ad, email and social copy, video titles and descriptions, revision docs and messages written in Dan's name, and emails or messages to business contacts. Dan, 2026-10-20: *"no em dashes in customer-facing text writing only."* Reason: em dashes read as AI output, and Dan does not use them himself.
- **Em dashes are fine in internal writing:** chat replies to Dan, handoffs, the status board, commit messages, memory, skills and other project notes. Dan: they can actually improve readability there.
- Do not swap in an en dash (–) to fake it in outward-facing text. Rewrite with a comma, a colon, parentheses, or two sentences. Hyphens in compound words and numeric ranges are fine.
- **Check before delivering outward-facing text.** `grep -c '—' <file>` must be 0.
- **Forward-looking only (Dan, 2026-09-18).** Do not retrofit existing copy or run a cleanup sweep.


## Multi-AI design process and SixPackAbs lock (Dan, 2026-11-03)

For substantial design contests, use `Docs/DESIGN_CONTEST_WORKFLOW.md`: independent proposals from multiple AIs, one shared comparison, Dan’s specific feedback, cross-AI adoption of the strongest contributions, then an exact approved design lock. Respect explicit authorization requirements before launching or messaging other tasks. Dan judged Gemini strongest in the supplement contest, Claude second for scientific clarity, Codex good at coordination but very poor at design, and Grokbot without a significant contribution. Preserve this candid result rather than equating checklist completion with quality. On the Great Again T sales page (2026-11-17) Astra was the clear winner over Fable and Opus, and design now defaults to Astra ("Design work: Astra first"). SixPackAbs packaging is locked in `Contest/approved/DESIGN-LOCK.md`; production handoffs and verified supplier templates are in `Handoffs/sixpackabs-production-20261103/`.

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


## Travel purchases: verify every component (Dan, 2026-11-15)

Dan explicitly requires no untracked or falsely complete half-booked trips. Before spending, check availability and prepare the full dependency list, exact dates, participant assignments, required lessons/lift coverage/rentals, full taxes and fees, payment route, total cap, and refund terms. Use refundable holds where practical; independent suppliers cannot be made one atomic transaction. Maintain a single status ledger per component: not booked, payment attempted/unknown, confirmed with supplier ID, amount charged and balance due. Verify every line of multi-product orders, not merely an order heading. Flag partial failures immediately, reconcile supplier orders and charges before retrying, and never duplicate confirmed items. Own recovery through resolution or an explicit support handoff; do not describe a trip as all set while anything required is missing or unverified. Keep personal booking details and credentials out of public business repositories.
