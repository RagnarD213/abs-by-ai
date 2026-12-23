# Great Again T Warm-Up Campaign Receipt (December 21, 2026)

- **Account:** `3427170837` (SixPackAbs.com)
- **Campaign:** [`24648468645`](https://ads.google.com/aw/ads?campaignId=24648468645): `[GAT] [DGEN] [PURCHASE] MU 35-65+ | US excl Naperville | DR VSL Competitors` (`ENABLED`, `MAXIMIZE_CONVERSIONS`)
- **Budget:** `$5.00/day` shared across both ad groups (`16195649242`, `5000000` micros, untouched)
- **Purchase Goal:** Custom goal `6460640403` (`Great Again T | Purchase only`, conversion action `7907328453`, untouched)
- **Ad Groups:**
  - `211419119268`: `Long-Form 16x9 | In-Stream` (`youtubeInStream: true` only), **10 ads**
  - `211419118308`: `Shorts 9x16 | Shorts` (`youtubeShorts: true` only), **8 ads**
- **Shared Identity Assets:** Business name `SixPackAbs.com`, logo `449578767152` (`sixpackabs-logo-square-1200.png`), CTA `450017206626` (`GAT Watch Now` / `WATCH_NOW`)
- **Greens Campaign (`24652323751`):** Untouched (`ENABLED`, `$5.00/day`).
- **Direction Applied:** Per Dan's explicit December 21 instruction superseding the pause note in `handoff-20261221-gat-warmup-campaign-gemini.md`, all 10 missing ads were added `ENABLED` (the 2 direct-CTA ads to `/pages/great-again-t` and all 8 quiz-CTA ads: L22, S05, L07, L17, L20, L23, S11, S21 to `/pages/great-again-t-quiz`).

## Summary Counts (Live Read-Back, Dec 21, 2026)

- **Total unique videos in campaign:** 18 (10 In-Stream, 8 Shorts; 0 duplicates across account)
- **Already present:** 8 (all `ENABLED`)
- **Added this run:** 10 (all `ENABLED`, validated via strict `{ tame: true }` lint + Google `validateOnly` dry-run + live read-back)
- **Paused:** 0
- **Policy status (verified live):**
  - `APPROVED` (Reviewed): **2** (`ra20-gat-l04`, `ra21-gat-l05`, quiz URL)
  - `APPROVED_LIMITED` (Reviewed, `UNAPPROVED_SUBSTANCES`, destination text `"Tongkat Ali"`): **6** (`ra17-gat-l01`, `ra18-gat-l02`, `ra28-gat-s01`, `ra29-gat-s02`, `ra30-gat-s03`, `ra31-gat-s04`, direct sales page URL)
  - `REVIEW_IN_PROGRESS` / `UNKNOWN` (**In review**, not yet approved): **10** (all 10 newly added ads)
  - `DISAPPROVED` / Blocked: **0**

## All 18 Ads in Campaign `24648468645`

| Ad | Title | Ad ID | YouTube ID | Group | Route | Status | Policy Result (Dec 21) | Added |
|---|---|---|---|---|---|---|---|---|
| `ra17-gat-l01` | Eat More of This, Less of This | `835248885310` | `Au-OZ0cgJrw` | In-Stream (`211419119268`) | Sales page | `ENABLED` | `APPROVED_LIMITED` / `REVIEWED` (`UNAPPROVED_SUBSTANCES`: `"Tongkat Ali"`) | Existing |
| `ra18-gat-l02` | 3 Foods Men Should Never Eat | `835248885313` | `NE8p4Um0BD4` | In-Stream (`211419119268`) | Sales page | `ENABLED` | `APPROVED_LIMITED` / `REVIEWED` (`UNAPPROVED_SUBSTANCES`: `"Tongkat Ali"`) | Existing |
| `ra20-gat-l04` | Stop Throwing Out the Yolk | `835248885316` | `qewBJqRxyXY` | In-Stream (`211419119268`) | Quiz | `ENABLED` | `APPROVED` / `REVIEWED` | Existing |
| `ra21-gat-l05` | The "Healthy" Breakfast | `835248885319` | `fvlQTyirc0M` | In-Stream (`211419119268`) | Quiz | `ENABLED` | `APPROVED` / `REVIEWED` | Existing |
| `ra22-gat-l07` | Your Low-Fat Diet Is Lowering Your Testosterone | `835512744467` | `L9cTsS4Pw8Y` | In-Stream (`211419119268`) | Quiz | `ENABLED` | **In review** (`REVIEW_IN_PROGRESS` / `UNKNOWN`) | Dec 21 |
| `ra23-gat-l17` | Fix This Hormone (That Helps You Attract Women) | `835430762380` | `FKqp3dn4ZnU` | In-Stream (`211419119268`) | Quiz | `ENABLED` | **In review** (`REVIEW_IN_PROGRESS` / `UNKNOWN`) | Dec 21 |
| `ra24-gat-l20` | Men Over 40: Fight Aging And Lose Your Belly Fat | `835430806258` | `_pd1V3eEwc8` | In-Stream (`211419119268`) | Quiz | `ENABLED` | **In review** (`REVIEW_IN_PROGRESS` / `UNKNOWN`) | Dec 21 |
| `ra25-gat-l22` | The Scene, The Rewind, The Explanation | `835379800956` | `gOEPpw2CI5I` | In-Stream (`211419119268`) | Quiz | `ENABLED` | **In review** (`REVIEW_IN_PROGRESS` / `UNKNOWN`) | Dec 21 |
| `ra26-gat-l23` | The Frog Study | `835430762593` | `YbgfXjzXO1s` | In-Stream (`211419119268`) | Quiz | `ENABLED` | **In review** (`REVIEW_IN_PROGRESS` / `UNKNOWN`) | Dec 21 |
| `ra27-gat-l30` | 3 Roots Men Have Used For Centuries | `835430783932` | `oeesmYgOzqA` | In-Stream (`211419119268`) | Sales page | `ENABLED` | **In review** (`REVIEW_IN_PROGRESS` / `UNKNOWN`) | Dec 21 |
| `ra28-gat-s01` | Stop Eating Egg Whites | `835334174117` | `7KqdFwVJLtI` | Shorts (`211419118308`) | Sales page | `ENABLED` | `APPROVED_LIMITED` / `REVIEWED` (`UNAPPROVED_SUBSTANCES`: `"Tongkat Ali"`) | Existing |
| `ra29-gat-s02` | Put The Potato Back On Your Plate | `835334174120` | `KX9aPLWdOZQ` | Shorts (`211419118308`) | Sales page | `ENABLED` | `APPROVED_LIMITED` / `REVIEWED` (`UNAPPROVED_SUBSTANCES`: `"Tongkat Ali"`) | Existing |
| `ra30-gat-s03` | Less Of This Meat, More Of This Meat | `835334174123` | `vyCCjwZgyB4` | Shorts (`211419118308`) | Sales page | `ENABLED` | `APPROVED_LIMITED` / `REVIEWED` (`UNAPPROVED_SUBSTANCES`: `"Tongkat Ali"`) | Existing |
| `ra31-gat-s04` | Stop Cooking With This | `835334174126` | `yaDjDlwcYlI` | Shorts (`211419118308`) | Sales page | `ENABLED` | `APPROVED_LIMITED` / `REVIEWED` (`UNAPPROVED_SUBSTANCES`: `"Tongkat Ali"`) | Existing |
| `ra32-gat-s05` | 3 Swaps, 10 Seconds | `835512714674` | `8AAo_Kjr0ZA` | Shorts (`211419118308`) | Quiz | `ENABLED` | **In review** (`REVIEW_IN_PROGRESS` / `UNKNOWN`) | Dec 21 |
| `ra33-gat-s11` | 3 Male Health Warning Signs. | `835430801038` | `YinvfN_xFFE` | Shorts (`211419118308`) | Quiz | `ENABLED` | **In review** (`REVIEW_IN_PROGRESS` / `UNKNOWN`) | Dec 21 |
| `ra34-gat-s13` | How To Keep Your Gut After 40 | `835430762362` | `N36HQt874qM` | Shorts (`211419118308`) | Sales page | `ENABLED` | **In review** (`REVIEW_IN_PROGRESS` / `UNKNOWN`) | Dec 21 |
| `ra35-gat-s21` | The Frog Study In 45 Seconds | `835512717353` | `V5attF4ZvVo` | Shorts (`211419118308`) | Quiz | `ENABLED` | **In review** (`REVIEW_IN_PROGRESS` / `UNKNOWN`) | Dec 21 |

## Pre-Submission Verification (All 10 Added Ads)

- **YouTube checks (oEmbed + yt-dlp + `maxresdefault.jpg`):** All 10 confirmed `unlisted`, HD (`1920x1080` for all 6 In-Stream ads; `1080x1920` for all 4 Shorts ads), playable, with approved custom thumbnails serving (`HTTP 200`, 104 to 277 KB). No re-uploads performed.
- **Destination URLs:** All 10 exact UTM-tagged URLs verified `HTTP 200` on desktop and mobile user agents with all query parameters preserved.
- **Script & Configs:** Created reusable `scripts/ads/api/dgen-gat-add-ad.js` (modeled on `dgen-aag-add-ad.js`, scoped strictly to GAT campaign `24648468645`) and 10 per-ad configs in `scripts/ads/api/dgen-ads/gat-warmup-20261221/`. Every ad passed `{ tame: true }` lint, GAT restricted-word guard, zero em/en dashes, and Google `validateOnly` dry-run before `--apply`.

## Delivery, Policy Impact, and Spend Checkpoints (Dec 19 to 20, 2026)

- **Total delivery so far:** `954` impressions, `28` clicks, `$10.20` spend, **0 purchases**. The 4 conversions reported on Dec 19 (`ra18-gat-l02`) are `YouTube follow-on views` (`7717762944`), not sales.
- **By format:**
  - In-Stream (`211419119268`): `559` impressions, `26` clicks (`4.65%` CTR), `$7.35` spend (`$4.45` Dec 19, `$2.90` Dec 20)
  - Shorts (`211419118308`): `395` impressions, `2` clicks (`0.51%` CTR), `$2.85` spend (`$0.53` Dec 19, `$2.32` Dec 20)
- **Effect of `APPROVED_LIMITED` ("Tongkat Ali") on delivery:** The limit is not preventing US delivery. On Dec 19 and 20, the two limited In-Stream ads (`ra17-gat-l01`: `149` impr / `$1.87`; `ra18-gat-l02`: `131` impr / `$1.83`) delivered at nearly identical volume to the two fully approved In-Stream quiz ads (`ra20-gat-l04`: `143` impr / `$2.05`; `ra21-gat-l05`: `136` impr / `$1.59`). All four limited Shorts ads (`s01` to `s04`) also served (`62` to `136` impr each). No site edits, ingredient changes, redirects, or appeals were made.
- **Profitability model checkpoints:**
  - **First look (`$60.00`):** `$10.20` spent (`$49.80` remaining; roughly 10 days at `$5/day`, around Dec 31 to Jan 1).
  - **Hard stop (`$200.00` or `10` paying customers):** `$10.20` spent (`$189.80` remaining), `0` paying customers.
- **Next routine check:** Re-run `node scripts/ads/api/client.js policy 24648468645` in about 24 hours to confirm Google's final review verdicts on the 10 newly submitted ads.
