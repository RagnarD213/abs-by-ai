CONTENT (LFC). Task name: `Why Bulking Is a LFC R1`.

# RO-42: Why Bulking Is a Scam

**Filmed source ready for editing.** Registered 2026-11-14 from the 11/13 shoot. Not edited, rendered, approved, uploaded or scheduled.

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: script A17 in Next Shoot Filming Scripts, Google Doc `1y9hR6wV0Sj7PEVZbfL6bsV_WTD48W8N8RjUfW6bwcI4`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1915` | 16:31-25:05 | false starts on the hook, then a clean full run |

Orientation: **landscape 3840x2160**. Sony FX30, 29.97p, S-Cinetone / Rec.709 (grade as Rec.709, no log LUT). One stereo LPCM audio stream.

## Build

- Green screen: key with the approved house key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to these rolls.
- Pick the best take of every line across all takes listed above. Watch the whole range; hook restarts and retakes are common on these rolls.
- Graphics follow the Soft Blue Light HyperFrames standard. AI clip frames, if any, go to Dan as START and END pairs first.
- First review before any full render, per `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.

## Deliver

One 16:9 long-form. Shorts are cut from it later (List 2), nothing else. Covers and upload/setup are separate tasks after Dan approves the film (Codex owns setup).

## Pre-made AI clips (Dan selected 2026-11-15, Flow-credits batch 4: existing library clips)

- **A0239**: plays under "Then when it was time to cut, I procrastinated far too long". A man by the fridge with his DIET STARTS MONDAY note, donut in hand, sulky and guilty (3.75 s, 16:9). `clip_library.py show A0239`. Label it AI-generated on the picture.

## Pre-made AI clips (Dan approved 2026-11-15, Flow-credits batch 4: new clips)

- **A0280** (Second Plate): plays under "The bulk is the easy part. Anybody can eat more. Anybody can go back for a second plate.". Back for more at the buffet with a plate that's already full. (7.8 s, 16:9, silent; full usable length, trim in context). `clip_library.py show A0280`. Label it AI-generated on the picture.
- **A0281** (I Bench 315): plays under "Nobody walking past you at the beach knows how much you bench. They don't see your numbers. They see your shape.". His shirt says I BENCH 315. Nobody at the beach can tell. (5.3 s, 16:9, silent; full usable length, trim in context). `clip_library.py show A0281`. Label it AI-generated on the picture.
- **A0282** (Won't Button): plays under "For most guys, it doesn't turn into muscle. It just turns into belly fat.". After the bulk his jeans won't button. (7.8 s, 16:9, silent; full usable length, trim in context). `clip_library.py show A0282`. Label it AI-generated on the picture.

## Starter prompts

**Claude: Opus 5.5, high effort.**
> CONTENT (LFC). Name this chat "Why Bulking Is a LFC R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RO-42-why-bulking-is-a-scam.md`: cut "Why Bulking Is a Scam" from the 11/13 green-screen shoot, rolls C1915. Use /longform-edit (long-form green-screen standard: `.claude/skills/longform-edit/reference/longform-greenscreen-standard/README.md`). Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> CONTENT (LFC). Name this chat "Why Bulking Is a LFC R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RO-42-why-bulking-is-a-scam.md`: cut "Why Bulking Is a Scam" from the 11/13 green-screen shoot, rolls C1915. Use `$long-form-content-edit` with the long-form green-screen standard (`.claude/skills/longform-edit/reference/longform-greenscreen-standard/README.md`). Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

## Round 3 delivered for review

December 5. [Watch the revised 6:35 film](http://127.0.0.1:10902/). The M6 cut rebuilds the backgrounds around the narration throughout: the opening meal frames, the 193/171 comparison, the real poolside shoulder press, the cleaned 2:35 pickup, the bulk/cut story, the approved torso examples, the knee-load sequence, and the enlarged closing TV. Exact picture and audio checks passed. The car beat uses the disclosed generated still with a camera move after Flow halted. Owner approval is pending.

## Round 4 revision brief

December 5. Dan reviewed [R3](http://127.0.0.1:10902/) and requested the following changes. December 6. Dan authorized finishing R4 on M6 while Joint Vigor waits for Eric. R4 uses the R3 C1915 cut, the approved warm key and subscription-only assets.

- **0:05 and 0:08.** Use two different pairs of comparison photos, each with a regular flat, undefined stomach at left and a sharply defined six-pack at right. Use four distinct sources. These can show other men.
- **0:24 and 0:43.** Put the dirty-bulk opening still on the left at the first beat and keep the extra-weight picture on the right. At the second beat, play the opening clip in the left-side studio TV with Dan still in shot.
- **1:10, 1:42 and 1:49.** Choose a fresh image for the forced-eating story at 1:10. Play Dan making salads inside the TV at 1:42. Show an extremely lean, ripped man other than Dan on the TV at 1:49.
- **1:53, 2:17, 3:01, 3:07 and 6:24.** Use five different genuine after-photo originals. Choose the strongest abdominal definition and visible shorts, with no Speedo photos. Keep the 193 lb / 171 lb comparison labels and the paired layout exception where Dan called for it. Use a different original again if an additional after-photo beat is added.
- **2:13.** Replace the barbell plate with a still of the “I Bench 315” man from the immediately preceding clip. Label the left comparison for strength and the right for leanness.
- **2:32 and 2:35.** Use a different lifting clip and avoid the same subject on the graphic immediately before it. Check the original and exact R3 audio for both starts of “And this isn’t.” Remove the false start while keeping the clean line or use a complete seamless reading. A shorter pause alone already failed Dan’s review.
- **3:25 and 3:41.** At 3:25 show a shirtless, much smaller and softer version of Dan to illustrate the size he lost in the cut. At 3:41 replace the clothed mirror clip with shirtless motion of the same character. Base Dan’s identity on the raw pool photo and use subscription generation only. Flow work remains stopped after the shared-account warning until cleared. If motion is still unavailable, document the missing motion and the available contextual preview separately.
- **3:56.** Replace the repetitive pair with a studio display that helps explain the just-shown study result, using a fresh subject or graphic.
- **4:03, 4:32, 4:47 and 5:52.** Put the teaching graphics inside the TV. At 4:03 use “KEY POINT” above “You can gain 0.5 lb to 1 lb of muscle per month.” At 4:32 use “KEY POINT” above “Only eat 10% more calories for 1 to 3 weeks.” At 4:47 illustrate the cost to joints and organs. At 5:52 show the lean-while-lifting alternative.
- **Full-film rules.** Put studio artwork in the actual TV or video wall, and vary sources and layouts across the film. Disclose generated people with one gray line at the bottom center of the finished video. Use “Dramatization - AI-generated animation” for generated motion and the applicable still or mixed-presenter wording from the shared scene disclosure standard. Use “Dramatization - real presenter, AI-generated images” with live Dan and generated stills. Keep genuine photo provenance and first-person attribution. An empty generated set does not need an AI disclosure.

## Round 4 delivered for review

December 6. [Watch the 6:32 R4 review on M6](http://127.0.0.1:10914/). The revised film puts studio graphics and clips inside the TV, uses six distinct genuine photoshoot originals in athletic shorts, and uses one centered disclosure wherever required. The narration now goes directly from “He just looks soft” to the 2025 study at 2:34. At 3:38, two shirtless dramatization stills with camera movement cover the post-cut comparison because Flow remains unavailable. Both fallback frames, the 540p copy and the SRT are included on the local review page. No paid API was used. The exact picture, audio and delivery checks passed. Dan’s review is pending.

## Round 5 motion insert queued

December 10. Dan approved the reviewed post-cut start and end frames. His instruction was “Okay the start and end frames look good. Go ahead and generate that clip then show me the full film”.

Use the two exact review JPEGs in `/Volumes/SSK SSD/_edit_work/RO-42/r4/review/backup/` as the approved start and end. Generate one shirtless post-cut motion take through signed-in Google Flow using included subscription credits and the single-clip Veo 3.1 Fast workflow. Verify live price and balance first. No paid API. The December 9 shared Flow records show successful generations after the earlier warning. Stop on any fresh security or credit blocker.

Replace the two stills in the rendered R4 review master at 3:37.684–3:42.689 with the checked motion and the centered “Dramatization - AI-generated animation” disclosure. Keep the spoken audio, captions, and other picture sections from the delivered M6 export. Deliver the checked full film in this chat and update the tracker. M6 accepted the edit first in line.

December 11. The M6 queue granted R5 a slot overnight, then released it after 90 minutes without an editor starting. Re-registered from the requesting Codex chat `01a241c7-b55f-77e3-99bd-6a04db9c7ca5`, second in line at the time of registration. The exact approved frames are intact. R5 still needs the clip generated in signed-in Chrome on M6 before the full review cut can be delivered in that chat.

December 11 evening. Stayed with the queue, claimed the M6 slot, reverified both approved JPEGs and submitted one six-second, 16:9 silent generation in [the R5 Flow project](https://flow.google.com/project/ffcbddae-01ca-46c7-931d-71ed9d62aa9a). The Frames composer offered Veo 3.1 Lite at five included credits with 5,964 visible before submission. Flow declined the job, displaying “This generation might violate our policies” and saying it would refund the credits. Stopped on the warning and released the slot. Zero completed takes, no R5 render and no paid API use. R4 remains the available full film with the approved stills at 3:38. The two frames, prompt, review findings and provider log are saved in `/Volumes/SSK SSD/_edit_work/RO-42/r5/`.

December 12. Dan explicitly asked to retry the same clip in Flow and to take more time between browser actions. This is the same Round 5 edit in the original Codex chat. Requeued on M6 and attached the original chat while waiting. Submit one exact-frame retry, using included credits only and a deliberate pace. Stop on a fresh warning. No new generation was submitted while waiting for the slot.

December 12 evening. Claimed the M6 slot and waited between actions in [the dedicated retry project](https://flow.google.com/project/ebe70151-6a3b-493c-aca7-6e255d4c9ec1). Rechecked the two approved JPEG hashes and independent pass, verified 5,997 included credits and the live five-credit price, and submitted the same six-second landscape take once. The tile reached 13% before Flow again displayed “This generation might violate our policies” and said it would refund the credits. Stopped and released the slot. Zero completed takes, no paid API and no R5 render. R4 still has both approved backup stills at 3:38.

## Round 5 fitted T-shirt frames for approval

December 13. Dan asked: “Okay, make a new start and end frame for the scene at 3:38. Keep the same idea of me looking skinny and weak after the cut, but put me in a fitted T-shirt. Show me the frames first. Subscriptions only.”

[Review both new frames on M6](http://127.0.0.1:10916/). The native pair is in `/Volumes/SSK SSD/_edit_work/RO-42/r5/shirt-preview/frames/` as `start.png` and `end.png`. Both passed the frame gate and fresh independent review. The preview serves the same bytes. The stills used the included ChatGPT image tool. Dan’s current direction supersedes the earlier shirtless motion instruction. Await his decision on this pair before generating any motion. The [R4 full film](http://127.0.0.1:10914/?at=217.7) remains available.

## Round 5 approved motion work, December 15

CONTENT (LFC). Dan started [the December 15 handoff](../handoff-20261215-ro42-bulking-r5-flow.md) on M6 in Codex chat 01a27c33-3aa5-7ab1-9f26-997eaa1b946d. First in the local queue at registration. He approved the fitted slate-blue T-shirt pair. Generate this first, then one separate shirtless attempt using matched references with a slightly older face and grayer hair. Included Flow credits only, deliberate pace. The approved pair, the R4 master, narration and subtitle file were verified before production. Deliver the entire film in this chat with the change at 3:37.684 to 3:42.689.

## Round 5 full film, December 16

CONTENT (LFC). [Why Bulking Is a Scam, full film from 3:34](http://127.0.0.1:10917/?at=214.5) · [From the beginning](http://127.0.0.1:10917/). Awaiting Dan's review of 3:34 to 3:45. The M6 notification went out and the edit slot was released. No approval, upload or scheduling.

The [fitted T-shirt generation](https://flow.google.com/project/3a0f9436-6f11-4426-94dd-5d1b5c814735) used the approved PNGs. One silent Veo 3.1 Lite take, 6 seconds, 144 frames at 24 fps, 5 included credits (4,444 to 4,439), $0. Downloaded Man_studies_forearm_in_bedroom_d9baffa0.mp4 from Flow and stored as r5/veo/shirt.mp4. Verified M2 and Drive source archive G-ff0f5891f6c0004c. [Separate older, grayer shirtless attempt](https://flow.google.com/project/9930fa4d-6a65-4962-a230-53b812112979) declined on the first matched still for possible sexual content, no charge. No alternate pair or video. No retry.

The fitted shirt action covers output frames 6524 to 6673, 3:37.684 to 3:42.689. Full gesture including checking the upper arm and opening the palm, with headroom adjustment and current bottom-center gray line. Preserve the remaining 11,611 video packets, all 18,396 AAC packets, timestamps and SRT per R4, checked by hash. Native master on M6 at `/Volumes/SSK SSD/_edit_work/RO-42/r5/review/Why Bulking Is a Scam - R5.mp4`, SHA-256 e34121a26ed1ea4d68947c5dcd8681e8f66445dbecec4c0f89c985f75ba85a6c.

Motion and fresh review passed. Independent watch judge reviewed 176 images and 82 boundaries with no open defects. All 39 delivery checks passed. Neon consumer review watched and listened to all 392.425 seconds, verified the insert and returned SHIP. Existing lifting illustration near 2:30 and slight speech catch at 4:22 retained per R4 lock. Receipts in round5/xreview and r5/qa. Both versions, subtitles, seeking and paused player handoff verified on M6.

## Round 6, December 19, 2026

CONTENT (LFC). [Why Bulking Is a Scam from 3:34](http://127.0.0.1:10918/?at=214) · [From the beginning](http://127.0.0.1:10918/). Awaiting Dan’s review of 3:34 to 3:45. M6 notified, edit slot released.

Dan requested the fitted T-shirt end around 3:40. Its original 69 frames and gray line end at 3:39.986. Restored 81 frames of C1915 from 38059 through 38139 inclusive with the continuous studio scale shot. Checked all other 11,680 picture packets, every AAC packet, timing and SRT against Round 5. No generation or spend. Master at /Volumes/SSK SSD/_edit_work/RO-42/r6/review/Why Bulking Is a Scam - R6.mp4, SHA-256 5df0170f8b192eb3bc8c850389cd23d960c05483b10e0eb39b5047530b35ccd7.

All export checks passed. Full Neon picture and audio review, Duet and fresh watch inspection complete. Neon reported a jump at 3:42.689. Native camera comparison disproved it (median head, torso and hand motion within 0.12 px of original, matched mouth sequence). Raw repeated identical Neon report preserved. See r6/qa, round6/xreview/answers.json and reviewed.log under r6/qa. All findings reconciled and exact-file check passed. Both player sizes, 125 cues, seeking, downloaded files and paused sound-ready state checked. No setup or approval.


## December 19, 2026. Round 6 unapproved, Round 7 requested

Dan withdrew approval before finalization. No setup. [Round 7 handoff](../handoff-20261219-ro42-bulking-r7-disclosures.md) for Dan to start on M6. Preserve the 193 lb reconstruction in all four comparisons. Remove every mixed-shot disclosure, including 2:17 and the studio TV at 3:24. Only qualifying fully generated full-screen people get the small gray Joint Vigor line, including 0:56. Preserve every other edit and the 3:39.986 cut. [Round 6 reference](http://127.0.0.1:10918/?at=137).
