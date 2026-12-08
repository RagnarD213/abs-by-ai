# 12/08 shoot: raw footage report (card 1)

Offloaded and sorted 2026-12-08 by Antigravity (Gemini 4 Neon). Green screen, All American Greens shoot: Dan in a black tank (C1989 to C1994), white tank (C1995 to C1997), and black tank (C1998 to C1999). This covers Card 1 (the shoot so far); Card 2 can be added as its own dated section below when ready.

## Where the files are

- **Extreme working folder:** `/Volumes/Extreme/12:08 dan rose fitness shoot - green screen/` (matches the `M:DD` date prefix so the nightly backup routine tracks it).
- **Seagate archive copy:** `/Volumes/Expansion/Abs By AI Raw Footage/12:08 dan rose fitness shoot - green screen/`.
- Every clip (`C1989.MP4` to `C1999.MP4`) and its Sony XML sidecar was read once from the card, written simultaneously to both Extreme and Seagate, and re-read from both drives to confirm an exact SHA-256 match against the card bytes (`SUMMARY {"ok": 11}`, manifest `.offload-manifest.json` saved in both folders). Zero strays on this card. Card left unformatted.
- **Google Drive backup:** `gdrive_backup:Abs By AI Raw Footage/12:08 dan rose fitness shoot - green screen`. Upload started 2026-12-08 (`rclone copy` streaming from Extreme at ~5.4 MiB/s, with `rclone check --one-way` chained automatically after upload finishes). **Keep Card 1 unformatted until the `rclone check` passes with 0 differences.**
- **Roll sidecars** (Whisper word-timed transcripts, mic pick, contact sheet): building in the background on the M2 through `roll_sidecar.py` (`C1989` to `C1991` first, then `C1992` to `C1999`).

## Format

- **Camera and lens:** Sony ILME-FX30, E PZ 10-20mm F4 G.
- **Video:** 3840x2160, 29.97p (`30000/1001`), XAVC 4:2:2 10-bit (`h264`, `yuv422p10le`, AVC 140), S-Cinetone / Rec.709 (`bt709`). Grade as Rec.709, no log LUT.
- **Audio:** One stereo LPCM16 stream (`pcm_s16be`, 48 kHz, 2 channels, CH1+CH2). Run `pick_lav.py` (or read the `.roll.json` sidecar) before cutting.
- **Orientation:**
  - **C1989 to C1995 are portrait** (stored 3840x2160 with `rotation=-90`; decode to 2160x3840, add no transpose).
  - **C1996 to C1999 are landscape** (3840x2160).
- **Camera clock:** Metadata carries `-05:00` (Eastern offset, 1 hour ahead of Central; CreationDate runs `2026-12-08T11:13:39-05:00` through `16:13:27-05:00`, matching today's local shoot window).
- **Totals (Card 1):** 11 rolls, 245.6 GB (229 GiB), 223m 42s (3h 43m 42s).

## Roll map

Times are minutes:seconds into each roll from an audio pass (Gemini 3.8 Flash on each roll's extracted audio, with full line-by-line verification on C1999). They are close but not frame-accurate; use each roll's `.roll.json` sidecar word timings for cuts.

| roll | orient. | outfit | length | size | content |
|---|---|---|---|---|---|
| C1989 | portrait | black tank | 61:04 | 66.98 GB | **All American Greens VSL** (`WV-08`), full sectioned read 0:03-60:58 with retakes, pickups, and airplane pauses |
| C1990 | portrait | black tank | 15:14 | 16.71 GB | **All American Greens Upsell 1: Pre-Paid Packs** (`WV-09`), 0:21-14:48 (slate 0:00-0:21; prompter glare pause ~10:30-11:13; wrap 14:48-15:14) |
| C1991 | portrait | black tank | 19:01 | 20.87 GB | **All American Greens Upsell 2: Eternal Burn AM/PM** (`WV-10`), 0:34-18:55 (setup 0:00-0:34; wrap 18:55-19:00) |
| C1992 | portrait | black tank | 12:50 | 14.09 GB | **All American Greens Upsell 3: ACV Detox Gummies** (`WV-11`), 0:11-12:45 (slate 0:00-0:10; brief taste chat ~05:53; wrap 12:45-12:50) |
| C1993 | portrait | black tank | 12:54 | 14.16 GB | **All American Greens Upsell 4: Abs By AI** (`WV-12`), 0:18-12:49 (slate 0:00-0:18; airplane pauses; wrap 12:49-12:54) |
| C1994 | portrait | black tank | 11:26 | 12.55 GB | **Short ads S01 to S04:** **S01** Yes or Nope: 3 Viral Detox Hacks (`RA-43`) 0:14-3:53; **S02** Are Vegans Healthier? (`RA-44`) 4:22-6:14; **S03** Can This Green Powder Fight Hunger? (`RA-45`) 6:46-8:54; **S04** Take The Detox Quiz (`RA-46`) 9:19-11:25 |
| C1995 | portrait | white tank | 31:04 | 34.09 GB | **Short ads S05 to S12:** **S05** Top 3 Superfoods (`RA-47`) 0:01-3:05; **S06** 3 Toxin-Containing Foods You Should Avoid (`RA-48`) 3:05-7:43; **S07** Stop Eating Broccoli! Eat This Instead (`RA-49`) 7:43-11:41; **S08** Why 90% Of Americans Must Detox (`RA-50`) 11:41-14:39; **S09** 3 "Healthy" Green Foods That Don't Actually Detox You (`RA-51`) 14:39-19:40; **S10** The Bitter Leaf You Throw Away That Beats Bloating (`RA-52`) 19:40-23:42; **S11** Need All That Coffee Just To Make It Through The Afternoon? (`RA-53`) 23:42-25:48; **S12** Top 3 Signs You Need To Detox (`RA-54`) 25:48-31:05 |
| C1996 | landscape | white tank | 22:06 | 24.29 GB | Framing setup 0:00-1:22; **Long ads L01 to L02:** **L01** Top 3 Superfoods That Detox Your Body (`RA-36`) 1:22-12:17 (editor note ~05:18 on eye line); **L02** 3 Toxin-Containing Foods You Should Avoid (`RA-37`) 12:17-22:02 |
| C1997 | landscape | white tank | 23:58 | 26.31 GB | **Long ads L03 to L05:** **L03** Are Vegans And Vegetarians Healthy? (`RA-38`) 0:01-9:05; **L04** Gummy Bears vs. Greens Powder (`RA-39`, Script 5 in Selected Ad Scripts) 9:06-17:23; **L05** Stop Eating Broccoli! Eat This Instead (`RA-40`, Script 6) 17:24-23:59 |
| C1998 | landscape | black tank | 10:14 | 11.27 GB | **Long ad L06** Stop Eating Artichoke Hearts! Eat This Instead (`RA-41`, Script 7) 0:00-4:54; **Long ad L07** Why 90% Of Americans Must Detox (`RA-42`, Script 8) first half 4:55-10:14 (hook through CDC stat and vegetable shortfall; continues in C1999) |
| C1999 | landscape | black tank | 3:50 | 4.23 GB | **Long ad L07** Why 90% Of Americans Must Detox (`RA-42`) second half 0:00-3:43 (picks up at "When you go week after week..." through full closing CTA "I'll see you in the next video" at 3:25-3:41); 3:43-3:50 slate only for Long Ad 8 ("Does Your Soup Contain Toxins?") before crew calls a 5-minute break to swap card |

## By video

- **All American Greens Sales Videos (AD, Website VSLs, 5 complete, portrait 9:16):**
  - VSL (`WV-08`, C1989)
  - Upsell 1: Pre-Paid Packs (`WV-09`, C1990)
  - Upsell 2: Eternal Burn AM/PM (`WV-10`, C1991)
  - Upsell 3: ACV Detox Gummies (`WV-11`, C1992)
  - Upsell 4: Abs By AI (`WV-12`, C1993)
- **All American Greens Long-Form Ads (AD, landscape 16:9, 7 complete on Card 1):**
  - L01 Top 3 Superfoods That Detox Your Body (`RA-36`, C1996)
  - L02 3 Toxin-Containing Foods You Should Avoid (`RA-37`, C1996)
  - L03 Are Vegans And Vegetarians Healthy? (`RA-38`, C1997)
  - L04 Gummy Bears vs. Greens Powder (`RA-39`, C1997, Script 5 in Selected Ad Scripts)
  - L05 Stop Eating Broccoli! Eat This Instead (`RA-40`, C1997, Script 6 in Selected Ad Scripts)
  - L06 Stop Eating Artichoke Hearts! Eat This Instead (`RA-41`, C1998, Script 7 in Selected Ad Scripts)
  - L07 Why 90% Of Americans Must Detox (`RA-42`, C1998 + C1999, Script 8 in Selected Ad Scripts)
- **All American Greens Short-Form Ads (AD, portrait 9:16, 12 complete on Card 1):**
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
- **Not on Card 1 (remaining for Card 2 or next shoot):**
  - 3 remaining All American Greens long-form ads from `All American Greens | Selected Ad Scripts` (`1o3oRtuBoUVyCPlR79hB9xWwwO33gEOROqWgbz_iA2XE`): Script 9 **Does Your Soup Contain Toxins?** (slated only at C1999 3:43-3:50), Script 10 **Is Your Pan Poisoning You?**, and Script 11 **How To Age Like A Classic Corvette**.
  - All organic content and Great Again T leftovers carried from the 11/14 Unfilmed Content And Ads doc (none were filmed on Card 1).

## Orientation check

- The VSL (`C1989`), all four upsells (`C1990` to `C1993`), and all 12 short-form ads (`C1994` to `C1995`) were filmed portrait (native 9:16 phone format, matching the Great Again T VSL/upsell funnel model and vertical ad delivery).
- All 7 long-form ads (`C1996` to `C1999`) were filmed landscape (16:9 YouTube ads). No orientation mismatches or reshoots needed.

## Edit Queue (added 2026-12-08)

All 24 filmed videos are registered on the Abs By AI Edit Queue in master-list section `1C6 · 12/08 shoot, green screen`, status `ready`, and live in `edit-queue-status.json` on Google Drive:
- `WV-08` to `WV-12`: All American Greens VSL and Upsells 1 to 4 (`Website VSLs`)
- `RA-36` to `RA-42`: All American Greens Long Ads L01 to L07 (`Short-form ads`)
- `RA-43` to `RA-54`: All American Greens Short Ads S01 to S12 (`Short-form ads`)

## Double-check (2026-12-08)

- **Local drives (Extreme + Seagate):** All 11 rolls (`C1989.MP4` to `C1999.MP4`, 245.6 GB) and all 11 XML sidecars are on both Extreme and Seagate with identical byte sizes; every MP4 passed SHA-256 verification on both drives against the card stream (`SUMMARY {"ok": 11}`):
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
- **Google Drive backup:** Upload is running in the background on M2 (`rclone_part1.log` for C1989 to C1990, chained automatically to `rclone_all.log` for all 11 rolls + `rclone check --one-way`). Card 1 is **not yet safe to format** until `rclone check` finishes with 0 differences.
- **Transcripts and sidecars:** Full Gemini 3.8 Flash audio map completed for all 11 rolls (`~/process-footage/1208/map.json`), plus full verbatim transcript verification of C1999 confirming L07 finishes cleanly through `"I'll see you in the next video"`. Whisper roll sidecars (`roll_sidecar.py`) are queued on M2 for all 11 rolls; once complete, run `announcements.py` to double-check every start timestamp against spoken announcements.
- **Edit Queue Drive status check:** Verified `edit-queue-status.json` on Drive contains all 24 new rows (`WV-08` to `WV-12`, `RA-36` to `RA-54`, 298 total jobs, 0 missing).
