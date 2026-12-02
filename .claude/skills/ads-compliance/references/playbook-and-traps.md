# Google Ads Compliance Playbook & Measured Traps

Proven rules and measured traps from resolving policy issues across Abs By AI (`342-717-0837`), SixPackAbs.com, and supplement/fitness campaigns (including the Nov-Dec 2026 SixPackAbs `Compromised Site` + `Unreliable Claims` case `6-9185000041268`, receipt `Docs/SIXPACKABS_ADS_REMEDIATION_20261129.md`).

---

## 1. Appeal Budget & Policy Manager Traps

1. **Hard cap of 3 self-service appeals per ad:**
   - Google Ads allows at most **3 self-service Policy Manager appeals per ad** (`Made changes to comply with policy` or `Dispute decision`). After 3 failed self-service appeals, automated appeals lock permanently on that ad.
   - Always check `Tools > Troubleshooting > Policy manager > Appeal history` (`https://ads.google.com/aw/policy/appeals?ocid=8444849202&__c=1207582498`) read-only first to count how many appeals have already been used (`X of 3`).
2. **Never appeal before fixes are live, SSL-active, and cache-purged:**
   - Wait until DNS records resolve cleanly, SSL certificates validate (`authorized: true`), and WordPress.com / CDN edge cache is purged before triggering any Google recrawl.
3. **Paired destination + claims flags (`Compromised Site` + `Unreliable Claims`):**
   - When an ad has both `Compromised Site` (`COMPROMISED_SITE`) and `Unreliable Claims` (`MISLEADING_CONTENT`), `Unreliable Claims` is often automatically paired to the security scan rather than the ad copy.
   - Appealing `Unreliable Claims` while `Compromised Site` is still active automatically fails as `Not reviewed / Failed`. Clear the destination security issue first.
4. **`Decision type: Google Investigation` lock (critical):**
   - On `/aw/policy/review`, always expand `Show more detail` (read-only, without clicking `Appeal issue`).
   - If it shows `Decision type: Google Investigation` alongside `Appeal status: Failed` (even after Google's team confirmed the domain is clean and `parklogic.com/` disappeared from the API), **self-service ad edits on `Campaigns > Ads` will NOT clear it automatically**, and clicking `Appeal issue` wastes a self-service appeal.
   - Instead, reply on the open gTech support email thread quoting the exact three lines (`Policy`, `Appeal status: Failed`, `Decision type: Google Investigation`) and ask the rep to have their specialist team manually clear the `Google Investigation` lock and push manual re-approval on the ad ID.
5. **Respect Google's 24-hour review and sync clock:**
   - Every edit saved to an ad restarts its review window. Check `change_event` timestamps in `triage.js` before re-editing an ad that is inside a 24-hour support sync window.

---

## 2. Domain & Destination Traps (`Compromised Site`, `Destination not working`)

1. **Orphaned historical subdomains in Certificate Transparency (`crt.sh`):**
   - Acquired or rebuilt domains (`sixpackabs.com`) often have pre-acquisition promo or domain-parking hostnames in `crt.sh` (`deals.*`, `www.deals.*`, `ww1.*`, `ww7.*`, `ww12.*`).
   - Leaving those subdomains as `NXDOMAIN` causes Google's malvertising scanner to receive DNS errors instead of a clean HTTP page, preserving stale parking associations (`parklogic.com/`).
   - **Fix on WordPress.com (`$0` cost):** Use WordPress.com's subdomain forwarding tool (`wpcom-domain-forwarding-save`) to create permanent (`301`), path-dropping redirects straight to `https://<root>/` with automatic SSL certificates, while keeping the root domain Primary and leaving existing DNS records (`@`, `www`, `shop`, `try`, `send`, DKIM, MX, TXT) untouched.
2. **Legacy flagged paths (`/desktop/*`, old promo slugs):**
   - Add permanent `301` redirects on the root domain (for WordPress.com, extend the active redirect snippet in WPCode with `wp_safe_redirect(home_url('/'), 301)`) so any historical path probed by Google's scanner lands on `HTTP 200` instead of `404`.
3. **Duplicate XML sitemaps serving stale `404` URLs:**
   - Check `robots.txt` and both `/sitemap_index.xml` (Yoast) and `/sitemap.xml` (Jetpack). If Jetpack SEO's duplicate XML sitemap lists deleted `404` pages or removed videos, uncheck `Generate an XML sitemap` in Jetpack SEO so `robots.txt` advertises only the clean primary sitemap, then purge WordPress.com Edge Cache (`wpcom-hosting-edge-cache-update` `purge`) and run the site URL baseline check (`sixpackabs/url-check.sh` -> `219/219` `HTTP 200`).
4. **Private or unlisted YouTube video traps:**
   - Ad videos on YouTube must always stay **Unlisted** (`privacyStatus: unlisted`, never Public and never Private). If a YouTube video in a Demand Gen ad is switched to Private or deleted, `triage.js` catches `oEmbed` `401/403`. Also remember Dan's Nov 18 rule: any public YouTube video made private must have its `sixpackabs.com` page set to `draft` the same day.

---

## 3. Copy, Metadata & Supplement/Fitness Claims Rules

1. **No GLP-1 or pharmaceutical drug terms on advertised videos (`AGENTS.md`, 2026-11-18):**
   - Never put `Zepbound`, `Ozempic`, `Wegovy`, `Mounjaro`, `GLP-1`, `semaglutide`, `tirzepatide`, needles, syringes, pens, vials, or pharmacy imagery in YouTube titles, descriptions, thumbnails, ad headlines, long headlines, descriptions, or final-URL page text we control on any video that is or may be advertised (including `AT ·` engagement ads). Use neutral curiosity packaging ("Got Abs? You need to see this.").
2. **Unbelievable claims / `Misleading content` / `Healthcare and medicines`:**
   - Follow `ad-copy-no-unbelievable-claims` and `ad-retry-rule-and-no-trick`: never use `"trick"`, `"guaranteed"`, exact pound-per-week promises, or disease cure/treatment claims; never claim benefits for ingredients not on the Supplement Facts label. When rewriting flagged copy, step back to plain, believable personal experience or educational framing rather than trying to disguise a banned phrase.

---

## 4. Outbound Google Ads Support Emails (Opus + Single-Line-Break Gmail Rule)

1. **Always draft with Claude Opus 5.5 (High effort):**
   - Run `/Users/danrrose/.local/bin/claude -p "<brief>" --model claude-opus-5-5 --effort high --no-chrome --output-format text < /dev/null` and verify with `python3 scripts/voice/voice_check.py --hard`.
   - Tone: warm, empathetic, appreciative small-business owner thanking the named support reps (`Sujit`, `Chiamaka`, etc.) for taking ownership, paired with exact IDs (Account ID, Case ID, Campaign ID, Ad Group ID, Ad ID, Appeal ID, Final URL, exact timestamps). Zero robotic AI filler, zero em or en dashes.
   - Always show Dan the full draft for approval before sending.
2. **Single-line-break Gmail formatting (`AGENTS.md`, 2026-11-29):**
   - Never use `insertText` or `innerText` with `\n\n` inside Gmail's `div[role="textbox"]` compose editor (which inflates into double `<div><br></div><div><br></div>` gaps).
   - Set clean `<div>` HTML directly: at most **one** `<div><br></div>` between paragraphs, and **zero** blank lines (adjacent `<div>...</div>` elements) inside numbered lists, `Key: Value` blocks (`Policy:`, `Appeal status:`, `Decision type:`), and sign-offs (`<div>Thanks,</div><div>Dan</div>`).
   - **Mandatory visual check before Send:** Screenshot the populated Gmail compose box next to the incoming human email above it, verify single-line spacing visually, click **Send** once, wait 15+ seconds past Undo Send, and verify `#drafts` (`0` leftover case drafts) and `#sent`.

---

## 5. Post-Clearance Verification & Auction Diagnostics

1. **Ignore stale Google Search `"Your Google Ads Summary"` cards:**
   - Searching your own keyword on `google.com` while signed in shows a cached `"Your Google Ads Summary"` card that can still display `"Your ad is disapproved"` for hours after Google Ads approves the ad. Never click `"Fix it"` on that Search card.
2. **Verify inside Google Ads API + `Ad Preview and Diagnosis`:**
   - Confirm `approvalStatus: "APPROVED"`, `primaryStatus: "ELIGIBLE"`, and empty `policyTopicEntries` via `scripts/triage.js`.
   - Check live auction eligibility in `Tools > Troubleshooting > Ad Preview and Diagnosis` (`https://ads.google.com/aw/diagnostic/AdPreview?ocid=8444849202&__c=1207582498`). After a security clearance, allow 12 to 48 hours for `Eligible (Learning)` auction ramp-up, and check `TARGET_SPEND` Max CPC bid ceilings (`cpcBidCeilingMicros`) if `Ad Preview and Diagnosis` cites `low Ad Rank` (campaign-level bid cap adjustments never re-trigger ad policy review).
3. **Campaign spend safety (`ADS_ALLOW_ENABLE_CAMPAIGN`):**
   - Never switch a `PAUSED` campaign to `ENABLED` without Dan's explicit confirmation, and always tell Dan clearly whether the campaign is currently `PAUSED` (`$0/day`) or `ENABLED` (with its daily budget) once an ad becomes `ELIGIBLE`.
