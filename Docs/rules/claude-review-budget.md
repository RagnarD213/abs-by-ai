# Claude review and production policy

## Astra reviews paused until Dec 26 (Dan, 2026-12-22)

Dan: "Pause Astra reviews. Turn back Astra reviews in 4 days. We're very low on usage, and we can't do Astra reviews unless I specifically request it going forward." Then: "Resume them when my Codex limit resets."

- From Dec 22 until **Sat Dec 26, 3:59 PM Central** (the Codex weekly reset), no AI runs an Astra review on any video, on either Mac, including client work, reruns, comparisons, custom review scripts and direct `codex exec` calls. This overrides every "Astra/Neon" instruction and the standing Astra authorization.
- Only exception: Dan asks for that review himself. Then `xreview.py run ... --dan-asked-astra "<his words>"`.
- `xreview` leaves Astra out on its own and its receipts stay valid. Neon and Opus run as usual, with no substitute reviewer. A Neon-edited video has no other viewer, so its picture and sound check stays pending.
- It ends by itself (`.claude/skills/_shared/xreview/astra_pause.py`). Nothing to switch back on.

## Newest version of every reviewer (Dan, December 21, 2026)

Dan: "Use Opus 5.6. Let's automatically update these rules going forward for reviewers, so you use the newest version of each AI unless I specifically tell you not to."

- Always review with the newest released version of each assigned reviewer (Claude Opus, Astra, Neon). Any AI that learns of a newer version updates it without asking, unless Dan names a version to keep. Current: Opus 5.6 High, GPT-6.3 Astra High, Gemini 4 Neon High.
- To update: confirm the new version runs on the included subscription, change `MODELS` in `.claude/skills/_shared/xreview/xreview.py`, add the old id to `EARLIER`, run the xreview tests, then copy to the other Mac and update the versions above.
- This changes versions only. It does not change which reviewers are assigned, re-enable Fable or Duet, or allow paid usage. Finished reviews stay valid. Do not rerun them for a version change.

## Current: Opus High for every video category (December 21, 2026, 5:09 p.m. Central)

Use direct included Claude subscription Opus High for all substantive video reviews, across all editors and both Macs: VSLs, upsells, long and short ads, and organic content. This supersedes the December 20 Duet-only rule. Use the registered job ID, current round, and exact export. Keep independent audiovisual checks, narrower viewing-only restrictions, and completed reviews. Fable is not the default.

Check included Claude usage and require paid Usage Credits off at launch. If Opus is unavailable, leave that pass pending and continue independent review and productive editing; no Duet, Fable, Gemini Opus, paid credits, or API fallback. Do not restart existing reviews or start a new edit round solely to switch models. No foreground takeover.

## Previous: Duet only except the main Joint Vigor VSL (December 20, 2026, 3:58 p.m. Central)

Applies to Codex, Claude, Gemini and all video review workflows on both Macs. Pause every Claude subscription Opus and Fable review. Only the canonical main Joint Vigor VSL (SRM-JV-R5, not its upsell or ads) retains included Claude Opus authorization. All other video review slots use verified free, private Duet promotional credit only. A new explicit instruction from Dan is required for any other Opus or Fable review. Existing narrow privacy or viewing-only restrictions still apply.

Stop an unapproved subscription review without stopping its edit. No paid credits, Gemini Opus or subscription fallback if Duet is unavailable or exhausted. Leave that pass pending and keep independent audiovisual checks and productive editing moving. Preserve completed reviews and do not restart anything solely to switch reviewers. No foreground UI, mouse takeover, or new edit rounds.

Dan, December 13, 2026. Applies to both Macs and every editor, worker, agent, handoff and reviewer.

## Opus for sales videos; promo-only Duet for other videos, December 19, 2026

Dan's rule for all editors and both Macs: at the next substantive review of a VSL, upsell, or ad (long or short), use direct Claude subscription Opus. Other videos use private Duet with free promotional credits only. Once the Duet promo balance is verified exhausted, use direct subscription Opus for those videos too. This supersedes the Dec. 18 playback-only category defaults and older fallback preferences. Keep explicit job restrictions, all assigned Astra/Neon playback and full-cut/client checks, and retain completed exact-file reviews. Fable remains off unless Dan expressly requests it. Do not open tasks, repeat completed reviews, or use paid Usage Credits to apply the rule.

For Duet, check the signed-in account's promo balance and paid Usage Credits before upload and at completion. Run only the authorized private review, save the exact-export promo-only receipt described below, and resume the existing review to incorporate it. A login, upload error, unverified balance, or temporarily insufficient balance is not evidence that the promotion is exhausted. Leave Duet pending and keep other checks moving in those cases. Once the signed-in Duet account explicitly shows the promotion spent or expired, record the observation on M6 at `~/.absbyai-editroute/claude-budget/duet-promo-exhaustion.json` with `source: "signed-in-claude-duet"`, `promo_exhausted: true`, `paid_usage_credits: false`, and `checked_at` set to the actual timezone-aware ISO timestamp. M2 reads the shared M6 decision. Do not create the marker on an assumption or bypass the normal included Opus usage check. Duet is supplemental, not audiovisual clearance.

## No Fable review on any video unless Dan requests it, December 18, 2026 (WV-11 R8 prompt)

Dan said, "Going forward, I want to eliminate Fable review on all videos unless I specifically request Fable review because it uses too much usage."

- Confirms and makes permanent the 7:48 a.m. pause below for every video, every category, both Macs, Claude and Codex. Default reviewers: Opus, Astra, Neon and Duet as each job's rules assign. Fable only on Dan's own explicit request naming that video.

## Fable reviews paused, December 18, 2026, 7:48 a.m. Central

Dan said, “Okay pause on Fable reviews until I explicitly authorize them. No more Fable reviews unless I explicitly request them.”

- Both Macs. This revokes every standing Fable approval, including both main VSLs. No category, prior turn, round approval, retry, flag, queue setting or earlier handoff authorizes Fable. Only a new explicit request from Dan may authorize one exact review. Verify the owner, job, round and export before any future one-time permit. Keep the global block in place.
- Continue the assigned Astra and Neon viewing and listening checks without requesting or waiting for Fable. Keep existing Opus assignments and private viewing-only restrictions. Never replace a paused review with another Claude model, provider or paid review. Retain completed receipts and findings. Start no new edit or repeat pass to change reviewers. Leave the 24-hour budget timer unchanged.

## Earlier video reviewer by category, December 17, 2026, 5:55 p.m. Central

Dan said, "Also I just want to make sure that we're doing Fable reviews on all ads, VSLs, and upsells going forward, and Opus reviews on all content."

- For each new substantive checkpoint on either Mac use production xreview on Dan's direct Claude subscription. Assign **Fable 5.2 High** to **all ads (both long-form and short-form), all VSLs, and all upsells**. Assign **Opus 5.5 High** to **all content** (organic long-form content, Shorts from long-form, and dedicated Shorts). Keep Dan's explicit verified job decisions within their original scope. This updates the 5:34 p.m. rule below by moving short-form ads from Opus to Fable.
- Direct Claude subscription only (`authMethod: claude.ai`, `apiProvider: firstParty`, `subscriptionType: max`). Verify sign-in, available included weekly allowance (both account and Fable where applicable), and paid Usage Credits off at launch. No paid API, Google-hosted Opus, duplicate Claude pass or substitute provider. Keep required independent Astra and Neon viewing and listening checks.

## Earlier category rule, December 17, 2026, 5:34 p.m. Central

Dan said, “Okay I want to go back to doing Fable reviews on all VSLs, upsells, and long-form ads, except where I've explicitly requested something else. Keep short-form ads and all content on Opus”.

- For each new substantive checkpoint on either Mac use production xreview. Assign Fable 5.2 High to every VSL, upsell and long-form ad. Assign Opus 5.5 High to short-form ads and all content, including long-form content and Shorts. Keep Dan’s explicit verified job decisions within their original scope. This section supersedes all earlier reviewer defaults and permissions to select another model.
- Use the registered job and source category. Preserve the parent assignment for excerpts. Ignore duration, title, editor and generic ad grouping when assigning Claude. Leave ambiguous or unmapped work pending. Keep required independent Astra and Neon viewing and listening checks. Claude uses frame sheets and audio measurements.
- Direct Claude subscription only. Check sign-in, available included usage and paid Usage Credits off at launch. No paid API, Google-hosted Opus, duplicate Claude pass or substitute provider. Keep the daily M6 budget timer unchanged. Preserve ongoing edits, pauses, approvals and exact completed reports. Start no extra round or repeat review to switch models.

## Earlier included Fable permission, December 17, 2026, afternoon

Dan authorized Fable on his Claude subscription for **all video edits** on both Macs while included weekly usage remains. This covers ads, organic, client and website work, full films, upsells, cutdowns, revisions and private comparisons. No new permission or promotional balance is needed. Promotional credit applies only to Duet. This supersedes earlier title, round, fresh-prompt and promotional restrictions on Fable.

- Use production xreview. Fable 5.2 High can fill the Claude slot on any video. Keep Fable assigned to the two main films below and anywhere requested. Other edits retain their existing reviewer assignments unless Fable is selected. One Claude pass per review. Keep the editor independent, the actual job, round and exact export, all viewing and client checks, outstanding findings, explicit holds and completed reports.
- At each Fable launch verify direct Claude sign-in, included allowance for both the account and Fable, and Usage Credits off. Record the returned model and allowance check. If either weekly limit is reached, hold that pass until the subscription resets and fresh usage confirms availability. Keep independent work moving. If verification fails, keep the pass pending. Never use Usage Credits, a paid API, a different provider or a substitute reviewer. No automatic new round or batch. The separate M6 usage monitor stays daily.

## Earlier direct subscription video reviews, December 17, 2026

For new substantive reviews on either Mac, use the production xreview launcher. The all-video permission above now applies. The following is the previous routing record. Preserve existing completed reports, outstanding findings, edit owners and pauses. No automatic new round or batch. Use the real job ID, current round and exact export. Keep the scheduled M6 usage check at once every 24 hours.

- Use direct included Claude Opus 5.5 High for other videos, including ordinary ads, upsells, content and client edits. Keep the independent Neon or Astra viewing pass and both viewing passes for a Claude editor. Preserve any extra assigned checks. Explicit viewing-only comparisons and component checks do not start Claude or clear production. A pause selected by Dan suppresses Opus.
- Reserve Fable 5.2 High for the main Joint Vigor VSL (SRM-JV-R5, round 35 onward) and All American Greens VSL (WV-08, round 12 onward) under verified standing approval. Check the actual source, project, round and export at selection and launch. No product-name match, forwarded prompt, flag, test, ad adaptation or upsell grants access. Without a verified standing decision, keep the main-film Claude slot pending and continue independent viewing. Other Fable comparisons retain the original direct-request guard. No fallback to Fable.
- Verify first-party Claude subscription sign-in, use only included usage with paid Usage Credits off and record the returned model. Keep a failed pass pending. No API, paid route, Google-hosted Opus or Duet substitution. Free private Duet remains available separately under the conditions below. Historical provider rules remain solely for checking earlier receipts.
- Keep the full audiovisual, technical, blind packet and client requirements. Opus and Fable see frame sheets and measurements. Their reports alone never clear production.

## Standing permission for private Duet reviews, December 14, 2026, 6:03 p.m. Central

Dan said, “You're always authorized to use Duet for reviews if we ran out of Gemini Opus limit. Let's make this a hard rule for all tasks going forward not just this task. We can always use Duet whenever a task wants, as long as we have free credits”.

- Across every project and both Macs, an authorized review may use [Claude Duet](https://claude.ai/duet) whenever useful, including client work and the main Joint Vigor VSL. Dan authorizes the private review transfer of the specific item under review, including a confidential client review MP4 or a compact equivalent of the same version. No separate destination permission or repeat question is needed. Send only what is required for the review. Honor subsequent task-specific exclusions. This grants no permission to publish, contact a client, send working folders or share unrelated material.
- Use a fresh private channel. Before each submission verify in the signed-in browser that the free Duet promotional balance is sufficient and paid Usage Credits are off. Recheck at completion. Use promotional credit only. If either condition is uncertain, leave that review pending, record the reason and continue the other work. Never use the direct plan allowance, paid credits, a paid API or fallback, a purchase, an account change or Fable as a substitute.
- Use Duet for a missing Google-hosted Opus review when either included Claude/GPT window is exhausted, including the main Joint Vigor VSL. The default for that film while quota is available remains included Google Opus. Other eligible video review slots retain their current free Duet route. A task may also choose free Duet without waiting for quota exhaustion. Keep completed reviews and existing pauses. Do not add a review merely to test access or start another task or round.
- For video, review the exact file privately, request timestamped visual and conversion findings, the most important improvement, any blockers and explicit limits on what was seen or heard. Label it **Duet (promo-only)**. Sampled frames and visible captions never count as watching motion or hearing the soundtrack. Preserve Astra and Neon audiovisual requirements and all existing delivery checks.
- For a missing Opus slot, save the verified private receipt as described below and rerun the same production command. It can replace only the Opus slot. A requested standalone video comparison may use a separate `--only duet` review with the same receipt. Its Duet report is separate. The combined result still lacks a viewing pass and cannot clear production. This supersedes the earlier Joint Vigor exception, the wait-for-reset requirement and older repeat permission requests.

## Earlier reviewer defaults, December 14, 2026, 5:20 p.m. Central

Dan said, “Let's just use this for the Joint Vigor task though and we'll continue doing Duet reviews on everything except Joint Vigor”.

- Reserve Google-hosted Claude Opus 5.5 High for the already authorized Joint Vigor VSL ad review slots. Treat the separate upsell edits as other tasks. Use the standing free Duet rule above for missing passes or a task that chooses Duet.
- For other authorized reviews that would have used Opus, use one private Duet pass on promotional credit only. Retain all audiovisual checks, including any separately assigned Astra and Neon passes. This changes the provider for existing review slots on both Macs. The standing rule above covers private review transfers. Keep existing pauses and completed reviews. The earlier schedule below governs eligibility, with this change taking precedence over its provider and fallback instructions.

- In the signed-in browser, use [Claude Duet](https://claude.ai/duet) in a fresh private channel. Verify sufficient Duet promotional credit and that paid Usage Credits are off before submitting. No ordinary Claude allowance, paid credits, paid API, settings changes, or other fallback. If the promo route or approved access cannot be verified, record the missing pass and continue unrelated work.
- Attach the exact review MP4 or a compact copy of that same export. The standing permission above covers the private review copy, including confidential client work. Keep the review blind. Ask for timestamped findings from sampled frames and captions, emphasizing the highest-value change to hook, pacing, payoff, offer or CTA and any material blocker. Ask Duet to state which media it could actually inspect.
- Record Duet (promo-only), not Opus, and the specific export and findings. In the tested workflow Duet could sample frames and measure levels, not watch motion or hear audio. Keep independent Astra/Neon audiovisual review, delivery gates and previous review receipts. Do not duplicate work, restart paused projects, or auto-start a new round. Apply at the next already-authorized review checkpoint.


### Recording a Duet check

The editor records the actual private browser review in the job’s `roundN/xreview/duet-promo-<full export SHA256>.json`. Include the exact `sha256`, numeric `round`, `model` set to `Duet (promo-only)`, `provider` set to `duet-promo-only`, and `media_limits` describing what was actually inspected. Record the observed values of `destination_authorized`, `private_channel`, `promo_sufficient`, `promo_only`, `paid_usage_credits` and `paid_usd`. Use the existing review schema for method, complete, evidence, findings and verdict. Include timestamps and the highest-value fix in the evidence. Only the frames and measurements method is accepted. Never manufacture a receipt. Rerun the existing review command to incorporate this record. A missing or invalid receipt remains pending. The tool does not upload to Duet or start a chat.

## Earlier schedule and review eligibility

Applies to all video work on both Macs, including organic content, long and short videos, ads, VSLs, websites, upsells, client/SRM work, demos, trial runs, comparisons, component checks, revisions, retries and direct reviewer calls. Cover Claude agents, Codex, Gemini, queue workers, custom scripts, scheduled work and current handoffs. A rule change alone will miss calls.

- **Before Monday, December 14, 2026 at 1:56:52.280 p.m. Central** (2026-12-14T19:56:52.280Z, exactly 24 hours after Dan’s message), use the Claude-off column for all videos. No Claude reviewer through any provider. Use this fixed timestamp even if installation is later.
- **From that moment, VSLs and upsell tests only** resume Opus reviews through Dan’s included Google AI Ultra subscription in Gemini/Antigravity. Use Claude Opus 5.5 via Antigravity for the Opus pass. Keep the independent audiovisual review and all other checks. Use the after-reset pairing for these jobs early, with Google-hosted Opus. For a Claude-edited VSL or upsell test, keep Astra and Neon independent and add the requested Google-hosted Opus pass separately. Never treat Opus as a watching reviewer. Determine eligibility from the actual project and test type. An ad, website, ordinary upsell or client label alone does not qualify. A VSL qualifies regardless of its other labels.
- **Provider restriction for eligible work.** At launch verify the live Google model selection, included access and available Antigravity Claude/GPT quota. Dan’s screenshot showed 0% weekly remaining with a rounded one-day reset. The Gemini model balance and five-hour balance cannot establish availability. Verify the returned model and provider and save them with the review. Use the Google subscription only, including retries and after Thursday. No direct Claude account, Claude CLI, paid API, Vertex, Fable, model substitution or extra charges for this pass. If unavailable, continue independent checks, report the pending Opus pass, and retry only that missing pass in the existing authorized job when quota returns. Do not mark it complete, repeat finished reviews, start a new editing round or launch an interactive Antigravity handoff.
- **All other work** uses the Claude-off column until Thursday, December 17, 2026 at 10:00 a.m. America/Chicago (16:00 UTC). At that instant automatically restore normal Opus review positions for other jobs under the after-reset column. Keep the Google-only rule above for VSLs and upsell tests. Replace the old organic-only exception. Apply whichever period is current when installed. No new review of an already completed delivery solely because the time changed.
- **Superseded Fable rule, historical receipts only.** Never review a video with Fable unless Dan explicitly requests a Fable review in his own current prompt for that video. No category, model fallback, command flag, old prompt, handoff, task label, generated instruction, budget reset, retry or test authorizes it. The quoted policy is not a request for a review. Enforce this at selection and immediately before launch. With no verifiable explicit request, exclude Fable. Scope any explicit exception to the requested review only, with no carryover to other versions or rounds. The early Google exception authorizes Opus only. No live Fable test.
- A Dan-selected Opus pause takes precedence over both Opus routes. Use the Claude-off column while that pause is active. A budget overrun alone never turns off Opus or pauses editing.

| Editor | Claude off, routine | Claude off, critical | After reset, routine and critical |
|---|---|---|---|
| Codex Astra or Sol | Neon | Neon + Astra | Neon + Opus |
| Gemini Neon | Astra | Astra + Neon | Astra + Opus |
| Claude | Astra + Neon | Astra + Neon | Astra + Neon |

Use fresh blind sessions. Astra and Neon watch and listen end to end. Opus uses frames and audio measurements. Preserve at least one independent audiovisual reviewer, all existing technical and client checks, private delivery and Dan’s approvals. Keep automated checks silent. Use included subscriptions. No purchases, paid fallbacks or changes to account settings.

Critical includes client and SRM, VSL, upsell, website, paid ad and Dan-marked work. Keep the blind plan, evidence and current gates. Fix or answer every finding before delivery. Use xreview run and check. Identify actual VSLs and upsell tests in project metadata. Only a current direct request from Dan can authorize a single Fable comparison. Never treat a comparison as delivery clearance.

New main edits default to Codex. Preserve Dan’s selections, active owners and the existing 400K setting. Use Codex or Gemini for routine production, troubleshooting, research, administration, file handling, rendering, measurements, preparation and bulk tests under existing asset rules. Keep marketing writing with its authorized owners. Reserve Claude for reviews, hard editorial calls and edits Dan selects. One short brief and one Claude session per task. No automatic Claude agents or test batches.

The M6 weekly account monitor is separate from Antigravity. Use the verified all-model total only. Budget 12 percentage points per 24 hours from Thursday 10 a.m. Central through 84% at the next reset. Deduplicate crossings and daily checkpoints. Only Dan can disable or re-enable eligible Opus reviews. Preserve a pause through missing data until a verified reset. Keep editing.
