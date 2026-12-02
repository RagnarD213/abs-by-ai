# SixPackAbs Google Ads remediation, November 29, 2026

Combined investigation and live remediation across `GA ISSUE OPUS` (Claude Opus 5.5 High) and `GA ISSUE CARBON` (Gemini 4 High + Claude Opus 5.5 High writer/API).

**Current status (2026-12-02 08:32 CST, RESOLVED & APPROVED):** Google Ads Support (`Sujit`, Case **`6-9185000041268`**) confirmed `Compromised Site` has been removed following specialist review. Verified live via Google Ads API: Ad **`831186217897`** (`https://sixpackabs.com/`) and all 5 active headline/description assets are **`APPROVED` / `ELIGIBLE`** with **zero policy issues** (both `Compromised Site` and `Unreliable Claims` completely gone), Ad Group `202364288815` (`Brand - SixPackAbs.com`) and all 3 exact keywords (`[sixpackabs]`, `[sixpackabs com]`, `[sixpackabs.com]`) are **`APPROVED` / `ELIGIBLE`**, and Campaign `24453238073` (`[SEARCH] Brand - SixPackAbs.com - US`) is **`ENABLED`** (`LEARNING`, `$5.00/day` budget).

---

## 1. Account, Ad, Policy & Appeal State (`2026-11-29`)
- **Account:** `342-717-0837` (`Abs by AI`, `ENABLED`).
- **Campaign:** `24453238073` (`[SEARCH] Brand - SixPackAbs.com - US`), confirmed **`PAUSED`** (`$0.00` spend, `0` impressions). Keep paused even if approved.
- **Ad Group / Ad:** `202364288815` (`Brand - SixPackAbs.com`), RSA `831186217897` (`finalUrls: ["https://sixpackabs.com/"]` only; zero mobile URLs, tracking templates, suffixes, or extra campaign/ad-group assets; 3 exact keywords `[sixpackabs]`, `[sixpackabs.com]`, `[sixpackabs com]` `APPROVED`).
- **Active Policy Disapprovals (not cleared yet):**
  1. `Compromised Site` (`COMPROMISED_SITE`, `PROHIBITED`) on ad `831186217897` and all 5 active text assets (`409304657688`, `439356181929`, `439356181932`, `439356181935`, `439356181938`); API `websiteList` and UI hover card cite `parklogic.com/`. (Removed historical ad `821203328529` pointing to `https://try.sixpackabs.com` on Railway carries the identical verdict, confirming a `sixpackabs.com` domain-level record.)
  2. `Unreliable claims` (`MISLEADING_CONTENT`, `PROHIBITED`) on ad `831186217897` and all 5 active text assets; Sourav's Nov. 23 email (`1a20790db020970d`) confirmed this label is paired to the destination security scan rather than ad copy.
- **Policy Manager Appeal History (`1 - 3 of 3`):**
  1. **Appeal `62313222`** (`tableState=KhcqFQoKYXBwZWFsX2lkcxAQIgUYhqbbHQ==`): `Compromised Site` | `1 ad group: Brand - SixPackAbs.com` | `Nov 29, 2026` | `Made changes to comply with policy` -> **`In progress`** (submitted 2026-11-29 15:30 CST with Dan's approval).
  2. **Appeal `61736603`** (`tableState=KhcqFQoKYXBwZWFsX2lkcxAQIgUYm424HQ==`): `Compromised Site` | `1 ad group: Brand - SixPackAbs.com` | `Nov 10, 2026` | `Made changes to comply with policy` -> `Review complete` / `Failed`.
  3. **Appeal `61735511`** (`tableState=KhcqFQoKYXBwZWFsX2lkcxAQIgUY14S4HQ==`): `Unreliable claims` | `1 ad group: Brand - SixPackAbs.com` | `Nov 10, 2026` | `Dispute decision` -> `Not reviewed` / `Failed` (maps manual dispute `61735511`).

---

## 2. Root Cause & Verified Clean Site Checks
- **No live malware on `sixpackabs.com` or `shop.sixpackabs.com`:** All 321 live HTML pages, RSS feeds, 16 installed plugins, 5 active WPCode snippets (`395`, `175`, `168`, `167`, `110`), empty global Header/Body/Footer boxes, child theme (`sixpackabs-child`), Google Tag `GT-55B9VXZW` (`G-H78EXV18JR`, Tag Manager disconnected), and 8 `shop.sixpackabs.com` pages contain zero references to `parklogic.com`, `ketox`, `deals.sixpackabs.com`, `ww12`, `woof-wo0f.com`, `rolltrk7.com`, `smrtmnk2.com`, or `bderq.click`. Search Console (`https://sixpackabs.com/` and `sc-domain:sixpackabs.com`) shows `No issues detected` under Security Issues and Manual Actions; Jetpack Protect daily scan (`2026-11-29`) shows `No threats found`.
- **Actionable cause of persistent flag:** Certificate Transparency (`crt.sh`) lists 55 historical `sixpackabs.com` hostnames from before the March 2026 WordPress.com launch, including `deals.sixpackabs.com` (certs through `2025-08-30`), `www.deals.sixpackabs.com` (through `2025-07-31`), and ParkLogic parking hosts `ww1.sixpackabs.com`, `ww7.sixpackabs.com`, and `ww12.sixpackabs.com`. Because all 5 returned `NXDOMAIN`, Google's Malvertising scanner received DNS errors rather than a clean HTTP page when probing `http://deals.sixpackabs.com/desktop/science` and `/desktop/ketox`, leaving the stale `parklogic.com/` association intact. In addition, `/desktop/ketox` returned `404` on the main domain, and Jetpack's duplicate `/sitemap.xml` (`image-sitemap-1.xml`) still listed 3 removed `404` video URLs (including `/videos/why-i-dont-use-the-kwikpen/`).

---

## 3. Applied Fixes, Verification & Rollback (`2026-11-29`, Dan-Approved)
1. **WordPress.com Subdomain `301` Forwarding + Active SSL (`$0`):**
   - Created permanent (`301`, path-dropping) WordPress.com subdomain forwarding rules to `https://sixpackabs.com/` via `wpcom-domain-forwarding-save` for `deals.sixpackabs.com`, `www.deals.sixpackabs.com`, `ww1.sixpackabs.com`, `ww7.sixpackabs.com`, and `ww12.sixpackabs.com`.
   - Verified trusted SSL certificates and live `301 -> https://sixpackabs.com/` (`HTTP 200`) over both `http` and `https` (including `/desktop/science` and `/desktop/ketox`). `sixpackabs.com` remains Primary and all 17 pre-existing DNS records (`@`, `www`, `shop`, `try`, `send`, `rsend`, `wpcloud1`/`wpcloud2` DKIM, `MX`, and 7 `TXT` records) are untouched.
2. **WPCode Snippet `395` `/desktop/*` Redirect:**
   - Extended active WPCode snippet `395` (`SEO redirect fixes - Ahrefs 404 cleanup`) so `/desktop` and `/desktop/*` execute `wp_safe_redirect(home_url('/'), 301)` -> `https://sixpackabs.com/` (`HTTP 200`).
3. **Duplicate Jetpack Sitemap Disabled & Edge Cache Purged:**
   - Unchecked `Generate an XML sitemap` in Jetpack SEO Settings (`Allow search engines to index this site` kept ON) so `robots.txt` advertises only Yoast's clean `https://sixpackabs.com/sitemap_index.xml`, then purged WordPress.com Edge Cache (`wpcom-hosting-edge-cache-update` `purge` on site `253647467`).
   - Baseline verification: `sixpackabs/url-check.sh https://sixpackabs.com` passed **`219/219` `HTTP 200`**.
4. **Support Case `6-9185000041268` Reply Sent:**
   - Replaced held draft `1a2239c1b96c3014` on thread `1a1ee2a6b4030041` (`[6-9185000041268] Multiple Polices`) and sent message **`1a22943594ee2333`** at `2026-11-29 15:43 CST` to `ads-support@google.com` (CC `ifeanyic@xwf.google.com`), documenting the live fixes and Appeal `62313222` and requesting confirmation on both labels.
5. **Rollback (about 2 minutes if ever needed):**
   - Delete the 5 subdomain forwarding rules (`wpcom-domain-forwarding-delete` on `sixpackabs.com`), remove the `/desktop` `if`-block in WPCode snippet `395`, re-enable Jetpack XML sitemap if desired, and purge WordPress.com edge cache.

---

## 4. November 30, 2026 Support Confirmation, Direct Ad Resubmission & Next Follow-Up
1. **Google Ads Support Reply (`2026-11-30 03:32 CST`, Message `1a22bcc03597d998`, `Sujit`):**
   - Confirmed `Unreliable Claims` policy label was removed from Ad `831186217897` (verified via `scripts/ads/api/client.js`: `MISLEADING_CONTENT` and `websiteList: ["parklogic.com/"]` are both gone from Ad `831186217897` and all 5 active text assets).
   - Confirmed Google's dedicated specialist team completed a fresh review of `https://sixpackabs.com/` and verified the domain is **clean**, with full Google Ads system synchronization completing within up to **24 hours**. (Self-service Appeal `62313222` closed as `Failed` overnight before that specialist clean-domain review synchronized.)
   - Instructed resubmitting Ad `831186217897` directly on `Campaigns > Ads` (making a minor edit and clicking `Save` on the Ads page rather than Policy Manager) while keeping Campaign `24453238073` paused.
2. **Direct Ad Edit & Save on `Campaigns > Ads` (`2026-11-30 09:18 CST`):**
   - Edited Ad `831186217897` in Campaign `24453238073` (`[SEARCH] Brand - SixPackAbs.com - US`), Ad Group `202364288815` (`Brand - SixPackAbs.com`), changing only Description 2 from `"Explore workout videos, read articles and learn more about Daniel Rose."` to `"Watch workout videos, read articles and learn more about Daniel Rose."` (Final URL `https://sixpackabs.com/`, pinned Headline 1 `SixPackAbs.com`, Headlines 2 and 3, and Description 1 unchanged; `Ad strength` moved to `Pending`; Campaign `24453238073` verified `PAUSED` at `$0.00` spend in both UI and API).
3. **Dan-Approved Reply Sent (`2026-11-30 09:41 CST`, Message `1a22d1e547b49fd6`):**
   - Sent Reply All on thread `1a1ee2a6b4030041` (`[6-9185000041268] Multiple Polices`) to `ads-support@google.com` and CC `ifeanyic@xwf.google.com` thanking Sujit and Chiamaka and confirming the direct `Campaigns > Ads` edit/save (`0` leftover drafts in `#drafts`; single-line-break formatting verified visually before and after Send).
4. **December 1, 2026 Post-24h Check, Direct Resubmission & Specialist Escalation:**
   - Sujit's `2026-11-30 21:34 CST` reply (`1a22faad175272f1`) confirmed Dan's `2026-11-30 13:23 CST` update (`SixPackAbs.com Official Site` / `SixPackAbs.com - Daniel Rose`, automated updates through `13:35 CST`) and invited a direct reply after 24 hours if `Compromised Site` remained visible so he could coordinate further with Google's specialist team right away.
   - At `2026-12-01 13:49 CST` (past the 24h window and >34h after the clean-domain confirmation), Ad `831186217897` still showed `Not eligible / Disapproved (Compromised Site)`.
   - At `2026-12-01 13:52 CST`, edited Description 2 back to `"Explore workout videos, read articles and learn more about Daniel Rose."` and clicked `Save` directly on `Campaigns > Ads` (zero Policy Manager appeal). Saving immediately hit `/aw/policy/review` (`Policy: Compromised Site`, `Appeal status: Failed` on closed Appeal `62313222`, `Decision type: Google Investigation`, zero `parklogic.com/` evidence), proving the `Google Investigation` lock requires manual specialist override on Google's side.
   - Sent Dan-approved escalation reply **`1a23424b269ea91d`** (`2026-12-01 18:25 CST`) on Case `6-9185000041268` (`To: ads-support@google.com`, `Cc: ifeanyic@xwf.google.com`, `0` leftover drafts, single-line-break verified) asking Sujit's specialist team to manually clear `Compromised Site` (`Google Investigation`) and re-approve Ad `831186217897`.
5. **December 2, 2026 Final Resolution Verified (`08:32 CST`) & Closing Thank-You Sent (`08:55 CST`):**
   - Google Ads Support (`1a2361436f653f6f`, `2026-12-02 03:27 CST`) confirmed removal of the `Compromised Site` policy label and re-approval of Ad `831186217897`.
   - Verified live via `scripts/ads/api/client.js`, `Campaigns > Ads` UI, and `Ad Preview and Diagnosis`: Ad `831186217897` (`https://sixpackabs.com/`) and all 5 headline/description assets show `approvalStatus: "APPROVED"`, `reviewStatus: "REVIEWED"`, `primaryStatus: "ELIGIBLE"`, and zero `policyTopicEntries`; Ad Group `202364288815` and all 3 exact keywords (`[sixpackabs]`, `[sixpackabs com]`, `[sixpackabs.com]`) are `APPROVED` / `ELIGIBLE`; Campaign `24453238073` is `ENABLED` (`LEARNING`, `$5.00/day` budget).
   - Sent Dan-approved closing thank-you reply **`1a23741078167374`** (`2026-12-02 08:55 CST`, `To: ads-support@google.com`, `Cc: ifeanyic@xwf.google.com`, single-line-break verified, `0` leftover drafts) confirming everything is working and authorizing closure of Case `6-9185000041268`.
