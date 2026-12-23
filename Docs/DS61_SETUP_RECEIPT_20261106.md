# DS-61 Bodyweight Squats setup receipt: 2026-11-06

**Status: approved cover installed and media uploaded; on the shared waitlist, not scheduled.**

Dan approved the revised single-image green-outline cover: “Looks good. Go ahead and install this.” Both exact reviewed cover files were copied to approved-ds61 and their SHA-256 hashes match the review manifest.

- Approved R2 master SHA-256: `29db177a2a910dd324fe65f9d79d9ec2c1b7b772c52731bc9a071e58397a8250`. Project and Extreme copies matched; Google Drive backup verified: https://drive.google.com/open?id=1FaaU4IW_fhZqx-l6i-XQ8y3Xnm_0-_pB.
- Instagram cover SHA-256: `49879aefe97e8d98215b4e577a9dfe56f191e595153733b6a4eab1efb5964f49`; YouTube cover SHA-256: `436678fc727a3d91ad9441e58894ee5adbcfc420e1f2f1836acd81431e736dd7`. Extreme and Drive cover backups checked.
- TikTok cover-first copy SHA-256: `201fe8569cd10b23374e5758591c9a5d546d0f5caf73174f454422387cb9dc4d`. One extra frame, no decode errors, 50.07 dB frame-zero match; original and derivative AAC payloads identical. Frame zero visually inspected. No audible listening pass was performed.
- Four Blotato media uploads were downloaded fully and matched to their local SHA-256 values:
  - master: https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/ab7a0161-e2c3-4e74-a242-c3936c0d2f05.mp4 (`29db177a2a910dd324fe65f9d79d9ec2c1b7b772c52731bc9a071e58397a8250`)
  - tiktok: https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/07b5414a-ca03-415d-92e6-c20d9d91a3d0.mp4 (`201fe8569cd10b23374e5758591c9a5d546d0f5caf73174f454422387cb9dc4d`)
  - instagram: https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/96d0d5cc-6c79-4afa-af99-ebfb067bc03b.jpg (`49879aefe97e8d98215b4e577a9dfe56f191e595153733b6a4eab1efb5964f49`)
  - youtube: https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/c1853f02-cf05-448e-a08f-9cc826444871.jpg (`436678fc727a3d91ad9441e58894ee5adbcfc420e1f2f1836acd81431e736dd7`)
- Metadata config: `scripts/blotato/configs/ds61-bodyweight-squats.json`. Title: How To Do Bodyweight Squats. YouTube synthetic-media and TikTok AI flags: true. Captions already burned in.
- Pinned question: “Do you do bodyweight squats in your workouts?” (to be posted after release by the existing routine).
- Facebook cover registered in both repository and local installer using the exact first caption line. Public covers must be checked after release.
- Live Blotato queue 198/200; four new posts require four places. Organic guard clean and cover audit zero issues. Queue helper correctly refused to exceed capacity; zero DS-61 posts were created.
- Shared waitlist contains one DS-61 entry. Planned slot: Tuesday January 5, 2027, 6:00 p.m. America/Chicago (2027-01-06 00:00 UTC), selected after checking live queue, calendar and available waiting configs. This is a plan, not a scheduled release.
- **Blocker:** `scripts/blotato/video_topup.py --assume-free 30` fails before reaching this video because an earlier RO-23 entry references missing `scripts/blotato/configs/ro23-ab-exercise-ranking.json`. The shared routine cannot presently be relied on to schedule DS-61. Restore/reconcile RO-23 with its owner and verify the shared routine before claiming automatic queueing.
- DS-61 remains finalized; do not mark uploaded until all four schedules exist and are read back. No per-video automation or direct YouTube upload. Article and public-tile checks follow existing post-release routines.

## Descriptions

The bodyweight squat is the first leg exercise you should learn, and you don't need any equipment to do it.

Stand with your feet shoulder-width apart. Sit back like there's a chair behind you, keep your chest up, and go down until your thighs are parallel with the floor. Then stand back up. If you're a beginner and can't do one yet, squat down to a real chair and then stand back up. Do your squats slowly on a timer: 30 seconds on and 30 seconds off. Once they get easy, hold a kettlebell at your chest to make them more challenging.

Subscribe to my channel and go to SixPackAbs.com for all my newest videos.

https://sixpackabs.com/?utm_source=youtube&utm_medium=short&utm_campaign=bodyweight-squats&utm_content=ds61-bodyweight-squats

#BodyweightSquats #Squats #LegWorkout #HomeWorkout #Shorts

## Source copy

The bodyweight squat is the first leg exercise you should learn, and you don't need any equipment to do it.

Stand with your feet shoulder-width apart. Sit back like there's a chair behind you, keep your chest up, and go down until your thighs are parallel with the floor. Then stand back up. If you're a beginner and can't do one yet, squat down to a real chair and then stand back up. Do your squats slowly on a timer: 30 seconds on and 30 seconds off. Once they get easy, hold a kettlebell at your chest to make them more challenging.

Subscribe to my channel and go to SixPackAbs.com for all my newest videos.

## Shared queue repair, November 6

The two missing RO-23 and DS-52 setup files were restored byte-for-byte from their saved Git history (e81f166 and 240972d). A dry run with room assumed for 400 posts reached all 63 waiting videos, including DS-61 on January 5 at 6 PM Central, without an error. This simulated capacity only and did not schedule or publish anything. A second dry run against the live queue found 198/200 posts and correctly waited because only two places are free and each video needs four. The daily routine file exists; its future run itself has not been observed.
