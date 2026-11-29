# SixPackAbs Google Ads remediation, November 29, 2026

Combined investigation and live remediation across `GA ISSUE OPUS` (Claude Opus 5.5 High) and `GA ISSUE CARBON` (Gemini 4 High + Claude Opus 5.5 High writer/API).

**Current status (2026-11-29 15:44 CST):** Live subdomain, path-redirect, sitemap, and edge-cache fixes applied and verified (`219/219` baseline URLs HTTP 200). Policy Manager `Compromised Site` appeal **`62313222`** (`Made changes to comply with policy`) is **`In progress`**. Support update sent on Case **`6-9185000041268`** (`1a22943594ee2333`). Both labels (`Compromised Site` and `Unreliable Claims`) remain `DISAPPROVED` pending Google's 72-hour automated recrawl. **Campaign `24453238073` remains `PAUSED`.**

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

## 4. Next Follow-Up (After Google's 24 to 72 Hour Recrawl)
- Check `node scripts/ads/api/client.js policy 24453238073`, Policy Manager Appeal `62313222`, and Gmail case `6-9185000041268` in 48 to 72 hours (`2026-12-01` or `2026-12-02`) to confirm both `COMPROMISED_SITE` and `MISLEADING_CONTENT` clear on Ad `831186217897` and its 5 text assets. Keep Campaign `24453238073` `PAUSED` until Dan chooses to launch.
