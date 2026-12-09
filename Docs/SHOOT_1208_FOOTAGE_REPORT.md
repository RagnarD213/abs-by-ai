# 12/08 shoot: raw footage report (cards 1 and 2)

Offloaded and sorted 2026-12-08 by Antigravity (Gemini 4 Neon). Green screen, All American Greens shoot plus organic long-form A21: Dan in a black tank (C1989 to C1994), white tank (C1995 to C1997), and black tank (C1998 to C2001). Covers both Card 1 (C1989 to C1999) and Card 2 (C2000 to C2001).

## Where the files are

- **Extreme working folder:** `/Volumes/Extreme/12:08 dan rose fitness shoot - green screen/` (matches the `M:DD` date prefix so the nightly backup routine tracks it).
- **Seagate archive copy:** `/Volumes/Expansion/Abs By AI Raw Footage/12:08 dan rose fitness shoot - green screen/`.
- Every clip (`C1989.MP4` to `C2001.MP4`, 13 rolls total) and its Sony XML sidecar was read once from its card, written simultaneously to both Extreme and Seagate, and re-read from both drives to confirm an exact SHA-256 match against the card bytes (`SUMMARY {"ok": 13}`, manifest `.offload-manifest.json` saved in both folders). Zero strays on either card. Both cards left unformatted and safely ejected after verification.
- **Google Drive backup:** `gdrive_backup:Abs By AI Raw Footage/12:08 dan rose fitness shoot - green screen`. Upload started 2026-12-08 (`rclone copy` streaming C1989 and C1990 first, then chained automatically to `rclone_all.log` covering all 13 rolls `C*.MP4` and `C*M01.XML` plus `rclone check --one-way`). **Keep both Card 1 and Card 2 unformatted until the `rclone check` passes with 0 differences.**
- **Roll sidecars** (Whisper word-timed transcripts, mic pick, contact sheet): building in the background on the M2 through `roll_sidecar.py`. C1989 to C1993 are already complete and verified with `announcements.py`; C1994 to C2001 are queued and building automatically.

## Format

- **Camera and lens:** Sony ILME-FX30, E PZ 10-20mm F4 G.
- **Video:** 3840x2160, 29.97p (`30000/1001`), XAVC 4:2:2 10-bit (`h264`, `yuv422p10le`, AVC 140), S-Cinetone / Rec.709 (`bt709`). Grade as Rec.709, no log LUT.
- **Audio:** One stereo LPCM16 stream (`pcm_s16be`, 48 kHz, 2 channels, CH1+CH2). Run `pick_lav.py` (or read the `.roll.json` sidecar) before cutting.
- **Orientation:**
  - **C1989 to C1995 are portrait** (stored 3840x2160 with `rotation=-90`; decode to 2160x3840, add no transpose).
  - **C1996 to C2001 are landscape** (3840x2160).
- **Camera clock:** Metadata carries `-05:00` (Eastern offset, 1 hour ahead of Central; CreationDate runs `2026-12-08T11:13:39-05:00` through `16:45:41-05:00`, matching today's local shoot window).
- **Totals (Cards 1 and 2):** 13 rolls, 280.0 GB (260.7 GiB), 255m 01s (4h 15m 01s).

## Roll map

Times are minutes:seconds into each roll from an audio pass (Gemini 3.8 Flash on each roll's extracted audio, with full verbatim verification on C1999 and Whisper sidecar confirmation on C1989 to C1993). They are close but not frame-accurate; use each roll's `.roll.json` sidecar word timings for cuts.

| roll | card | orient. | outfit | length | size | content |
|---|---|---|---|---|---|---|
| C1989 | 1 | portrait | black tank | 61:04 | 66.98 GB | **All American Greens VSL** (`WV-08`), full sectioned read 0:03-60:58 with retakes, pickups, and airplane pauses |
| C1990 | 1 | portrait | black tank | 15:14 | 16.71 GB | **All American Greens Upsell 1: Pre-Paid Packs** (`WV-09`), 0:21-14:48 (slate 0:00-0:21; prompter glare pause ~10:30-11:13; wrap 14:48-15:14) |
| C1991 | 1 | portrait | black tank | 19:01 | 20.87 GB | **All American Greens Upsell 2: Eternal Burn AM/PM** (`WV-10`), 0:34-18:55 (setup 0:00-0:34; wrap 18:55-19:00) |
| C1992 | 1 | portrait | black tank | 12:50 | 14.09 GB | **All American Greens Upsell 3: ACV Detox Gummies** (`WV-11`), 0:11-12:45 (slate 0:00-0:10; brief taste chat ~05:53; wrap 12:45-12:50) |
| C1993 | 1 | portrait | black tank | 12:54 | 14.16 GB | **All American Greens Upsell 4: Abs By AI** (`WV-12`), 0:18-12:49 (slate 0:00-0:18; airplane pauses; wrap 12:49-12:54) |
| C1994 | 1 | portrait | black tank | 11:26 | 12.55 GB | **Short ads S01 to S04:** **S01** Yes or Nope: 3 Viral Detox Hacks (`RA-43`) 0:14-3:53; **S02** Are Vegans Healthier? (`RA-44`) 4:22-6:14; **S03** Can This Green Powder Fight Hunger? (`RA-45`) 6:46-8:54; **S04** Take The Detox Quiz (`RA-46`) 9:19-11:25 |
| C1995 | 1 | portrait | white tank | 31:04 | 34.09 GB | **Short ads S05 to S12:** **S05** Top 3 Superfoods (`RA-47`) 0:01-3:05; **S06** 3 Toxin-Containing Foods You Should Avoid (`RA-48`) 3:05-7:43; **S07** Stop Eating Broccoli! Eat This Instead (`RA-49`) 7:43-11:41; **S08** Why 90% Of Americans Must Detox (`RA-50`) 11:41-14:39; **S09** 3 "Healthy" Green Foods That Don't Actually Detox You (`RA-51`) 14:39-19:40; **S10** The Bitter Leaf You Throw Away That Beats Bloating (`RA-52`) 19:40-23:42; **S11** Need All That Coffee Just To Make It Through The Afternoon? (`RA-53`) 23:42-25:48; **S12** Top 3 Signs You Need To Detox (`RA-54`) 25:48-31:05 |
| C1996 | 1 | landscape | white tank | 22:06 | 24.29 GB | Framing setup 0:00-1:22; **Long ads L01 to L02:** **L01** Top 3 Superfoods That Detox Your Body (`RA-36`) 1:22-12:17 (editor note ~05:18 on eye line); **L02** 3 Toxin-Containing Foods You Should Avoid (`RA-37`) 12:17-22:02 |
| C1997 | 1 | landscape | white tank | 23:58 | 26.31 GB | **Long ads L03 to L05:** **L03** Are Vegans And Vegetarians Healthy? (`RA-38`) 0:01-9:05; **L04** Gummy Bears vs. Greens Powder (`RA-39`, Script 5 in Selected Ad Scripts) 9:06-17:23; **L05** Stop Eating Broccoli! Eat This Instead (`RA-40`, Script 6) 17:24-23:59 |
| C1998 | 1 | landscape | black tank | 10:14 | 11.27 GB | **Long ad L06** Stop Eating Artichoke Hearts! Eat This Instead (`RA-41`, Script 7) 0:00-4:54; **Long ad L07** Why 90% Of Americans Must Detox (`RA-42`, Script 8) first half 4:55-10:14 (hook through CDC stat and vegetable shortfall; continues in C1999) |
| C1999 | 1 | landscape | black tank | 3:50 | 4.23 GB | **Long ad L07** Why 90% Of Americans Must Detox (`RA-42`) second half 0:00-3:43 (picks up at "When you go week after week..." through full closing CTA "I'll see you in the next video" at 3:25-3:41); 3:43-3:50 slate only for Long Ad 8 before break to swap card |
| C2000 | 2 | landscape | black tank | 22:53 | 25.10 GB | **Long ads L08 to L10:** **L08** Does Your Soup Contain Toxins? (`RA-55`, Script 9) 0:06-7:48; **L09** Is Your Pan Poisoning You? (`RA-56`, Script 10) 8:14-13:43; **L10** How To Age Like A Classic Corvette (`RA-57`, Script 11) 13:58-22:40 |
| C2001 | 2 | landscape | black tank | 8:26 | 9.26 GB | **Organic long-form A21:** You Don't Need 200 Grams Of Protein. Here's The Real Number. (`RO-44`), 0:25-8:14 (complete across points 1 to 6 with clean outro; wrap 8:14-8:26) |

## By video

- **All American Greens Sales Videos (AD, Website VSLs, 5 complete, portrait 9:16):**
  - VSL (`WV-08`, C1989)
  - Upsell 1: Pre-Paid Packs (`WV-09`, C1990)
  - Upsell 2: Eternal Burn AM/PM (`WV-10`, C1991)
  - Upsell 3: ACV Detox Gummies (`WV-11`, C1992)
  - Upsell 4: Abs By AI (`WV-12`, C1993)
- **All American Greens Long-Form Ads (AD, landscape 16:9, all 10 complete):**
  - L01 Top 3 Superfoods That Detox Your Body (`RA-36`, C1996)
  - L02 3 Toxin-Containing Foods You Should Avoid (`RA-37`, C1996)
  - L03 Are Vegans And Vegetarians Healthy? (`RA-38`, C1997)
  - L04 Gummy Bears vs. Greens Powder (`RA-39`, C1997, Script 5 in Selected Ad Scripts)
  - L05 Stop Eating Broccoli! Eat This Instead (`RA-40`, C1997, Script 6 in Selected Ad Scripts)
  - L06 Stop Eating Artichoke Hearts! Eat This Instead (`RA-41`, C1998, Script 7 in Selected Ad Scripts)
  - L07 Why 90% Of Americans Must Detox (`RA-42`, C1998 + C1999, Script 8 in Selected Ad Scripts)
  - L08 Does Your Soup Contain Toxins? (`RA-55`, C2000, Script 9 in Selected Ad Scripts)
  - L09 Is Your Pan Poisoning You? (`RA-56`, C2000, Script 10 in Selected Ad Scripts)
  - L10 How To Age Like A Classic Corvette (`RA-57`, C2000, Script 11 in Selected Ad Scripts)
- **All American Greens Short-Form Ads (AD, portrait 9:16, all 12 complete):**
  - S01 Yes or Nope: 3 Viral Detox Hacks (`RA-43`, C1994)
  - S02 Are Vegans Healthier? (`RA-44`, C1994)
  - S03 Can This Green Powder Fight Hunger? (`RA-45`, C1994)
  - S04 Take The Detox Quiz (`RA-46`, C1994)
  - S05 Top 3 Superfoods (`RA-47`, C1995)
  - S06 3 Toxin-Containing Foods You Should Avoid (`RA-48`, C1995)
  - S07 Stop Eating Broccoli! Eat This Instead (`RA-49`, C1995)
  - S08 Why 90% Of Americans Must Detox (`RA-50`, C1995)
  - S09 3 "Healthy" Green Foods That Don't Actually Detox You (`RA-51`, C1995)
  - S10 The Bitter Leaf You Throw Away That Beats Bloating (`RA-52`, C1995)
  - S11 Need All That Coffee Just To Make It Through The Afternoon? (`RA-53`, C1995)
  - S12 Top 3 Signs You Need To Detox (`RA-54`, C1995, Script 4 from Selected Ad Scripts moved into short-form vertical block)
- **Organic Long-Form Content (CONTENT, landscape 16:9, 1 complete):**
  - A21 You Don't Need 200 Grams Of Protein. Here's The Real Number. (`RO-44`, C2001)
- **All American Greens completion:** 100% of planned All American Greens videos (VSL + 4 upsells + 10 long ads + 12 short ads = 27 videos) are filmed and complete.

## Orientation check

- The VSL (`C1989`), all four upsells (`C1990` to `C1993`), and all 12 short-form ads (`C1994` to `C1995`) were filmed portrait (native 9:16 phone format, matching the Great Again T VSL/upsell funnel model and vertical ad delivery).
- All 10 long-form ads (`C1996` to `C2000`) and the organic long-form (`C2001`) were filmed landscape (16:9 YouTube format). No orientation mismatches or reshoots needed.

## Card 2 (offloaded 2026-12-08)

- Two rolls, **C2000** (landscape, 22:53, 25.10 GB) and **C2001** (landscape, 8:26, 9.26 GB), 34.4 GB total. Both copied in one read to the Extreme shoot folder and the Seagate archive; both copies match the card SHA-256 (`C2000`: `54cdd24906b1...`, `C2001`: `1a973830797b...`). Card 2 left unformatted and safely ejected after verification.
- Content: C2000 finishes the final three All American Greens long ads (L08 Soup 0:06-7:48, L09 Pan 8:14-13:43, L10 Corvette 13:58-22:40); C2001 films organic long-form A21 "You Don't Need 200 Grams Of Protein. Here's The Real Number." (0:25-8:14).

## Edit Queue (added 2026-12-08)

All 28 filmed videos are registered on the Abs By AI Edit Queue in master-list section `1C6 · 12/08 shoot, green screen`, status `ready`, and live in `edit-queue-status.json` on Google Drive:
- `WV-08` to `WV-12`: All American Greens VSL and Upsells 1 to 4 (`Website VSLs`)
- `RA-36` to `RA-42`, `RA-55` to `RA-57`: All American Greens Long Ads L01 to L10 (`Short-form ads`)
- `RA-43` to `RA-54`: All American Greens Short Ads S01 to S12 (`Short-form ads`)
- `RO-44`: You Don't Need 200 Grams Of Protein. Here's The Real Number. (`Organic long-form`)

## Double-check (2026-12-08)

- **Local drives (Extreme + Seagate):** All 13 rolls (`C1989.MP4` to `C2001.MP4`, 280.0 GB) and all 13 XML sidecars are on both Extreme and Seagate with identical byte sizes; every MP4 passed SHA-256 verification on both drives against the card stream (`SUMMARY {"ok": 13}`):
  - `C1989.MP4`: 66,978,108,856 bytes (`9904c9f7baa8...`)
  - `C1990.MP4`: 16,710,684,784 bytes (`14271792f3ca...`)
  - `C1991.MP4`: 20,871,509,384 bytes (`ddf26f30cf68...`)
  - `C1992.MP4`: 14,093,391,280 bytes (`d67ce90dbc1c...`)
  - `C1993.MP4`: 14,160,501,304 bytes (`2419b85e097f...`)
  - `C1994.MP4`: 12,549,859,352 bytes (`1c4de896d2dc...`)
  - `C1995.MP4`: 34,092,195,628 bytes (`7a7226eea1eb...`)
  - `C1996.MP4`: 24,294,123,032 bytes (`1347e9b37627...`)
  - `C1997.MP4`: 26,307,426,136 bytes (`0c78eae51824...`)
  - `C1998.MP4`: 11,274,767,200 bytes (`f055af516766...`)
  - `C1999.MP4`: 4,228,203,634 bytes (`2c1e742f61e5...`)
  - `C2000.MP4`: 25,099,444,840 bytes (`54cdd24906b1...`)
  - `C2001.MP4`: 9,261,465,424 bytes (`1a973830797b...`)
- **Google Drive backup:** Upload is running in the background on M2 (`rclone_part1.log` for C1989 and C1990 at ~35%, chained automatically to `rclone_all.log` covering all 13 rolls `C1989` to `C2001` + `rclone check --one-way`). Both Card 1 and Card 2 are **not yet safe to format** until `rclone check` finishes with 0 differences.
- **Transcripts and sidecars:** Full Gemini 3.8 Flash audio map completed for all 13 rolls (`~/process-footage/1208/map.json`), plus full verbatim verification of C1999 confirming L07 finishes cleanly. Whisper roll sidecars (`roll_sidecar.py`) are complete for C1989 to C1993 (verified via `announcements.py`, 0 gaps or missed videos) and building in the background on M2 for C1994 to C2001.
- **Edit Queue Drive status check:** Verified `edit-queue-status.json` on Drive contains all 28 new rows (`WV-08` to `WV-12`, `RA-36` to `RA-57`, `RO-44`, 302 total jobs, 0 missing).
- **Scripts remaining unfilmed:** 0 All American Greens scripts left (100% filmed); 2 Great Again T long ads (L03, L18); 21 long-form content scripts (A21 removed after filming on C2001; A28, A29, A38, A47, A51, D04, D05, D07, D09, D10, D15, 5 from 10/23, 4 follow-alongs, plus outline-only RO-09); 26 short-form content scripts (6 Shorts + 8 reaction Shorts from 11/13, 7 reaction Shorts + 5 studio Shorts from 10/15).
- 2026-12-09 07:31 CST: Google Drive copy of the full 12/08 shoot folder (Cards 1 and 2, C1989 to C2001 + XMLs) checked with `rclone check --one-way`: 26 matching files, 0 differences. All 13 Whisper roll sidecars (`C1989.roll` to `C2001.roll`) finished overnight and passed `announcements.py --gaps` with 0 gaps and every spoken announcement matching its queue row. Both Card 1 and Card 2 are safely ejected and may be reused/formatted.
