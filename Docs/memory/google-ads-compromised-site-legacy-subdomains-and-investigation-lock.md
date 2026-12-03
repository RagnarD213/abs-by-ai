---
name: google-ads-compromised-site-legacy-subdomains-and-investigation-lock
description: "2026-12-02 SixPackAbs Ads resolution: legacy crt.sh parked subdomains left NXDOMAIN keep Compromised Site active until 301-forwarded with SSL; Google Investigation locks need gTech specialist manual override after domain clearance"
metadata:
  node_type: memory
  type: reference
  modified: 2026-12-02T14:33:00Z
---

When an acquired or rebuilt domain gets stuck on Google Ads `Compromised Site` (often paired with `Unreliable Claims`) even though Search Console, Safe Browsing, and every live page are clean (resolved on `sixpackabs.com` Ad `831186217897`, Case `6-9185000041268`, 2026-11-29 to 2026-12-02; full receipt `Docs/SIXPACKABS_ADS_REMEDIATION_20261129.md`):

1. **Check Certificate Transparency (`crt.sh`) for orphaned pre-acquisition subdomains:**
   - Old parked or promo subdomains (`deals.*`, `www.deals.*`, `ww1.*`, `ww7.*`, `ww12.*`) left returning `NXDOMAIN` give Google's malvertising scanner DNS errors instead of a clean HTTP response, keeping stale domain-parking associations (such as `parklogic.com/`) attached to the apex domain.
   - Reconnect those subdomains with active SSL and permanent path-dropping `301` redirects to the clean root (`wpcom-domain-forwarding-save` on WordPress.com costs `$0`), `301`-redirect any legacy flagged paths (`/desktop/*`), remove duplicate sitemaps serving old `404` URLs, and purge edge cache.
2. **`Decision type: Google Investigation` locks require manual gTech specialist override:**
   - Even after Google's specialist team confirms the domain is clean and `parklogic.com/` + `Unreliable Claims` disappear from the API, a `Compromised Site` disapproval showing `Decision type: Google Investigation` (especially alongside a closed `Failed` self-service appeal) will continue blocking self-service ad edits on `Campaigns > Ads`.
   - Do not burn remaining self-service Policy Manager appeals (hard cap 3 per ad). Quote the exact `/aw/policy/review` fields (`Policy: Compromised Site`, `Appeal status: Failed`, `Decision type: Google Investigation`) on the gTech support thread and ask the rep to have their specialist team manually clear `Compromised Site` and push manual re-approval on the ad ID.
