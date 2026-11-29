# SixPackAbs Google Ads remediation, November 29, 2026

Claude Opus 5.5 High (Antigravity). Read-only investigation. No site, DNS, ad, campaign, budget, appeal or email changes.

## Live Ads state (API read 2026-11-29 18:19 UTC)
- Campaign 24453238073 PAUSED. Ad group 202364288815 ENABLED. Ad 831186217897 ENABLED, DISAPPROVED / REVIEWED.
- Topics on the ad and on all 5 served text assets: MISLEADING_CONTENT (PROHIBITED), COMPROMISED_SITE (PROHIBITED, evidence websiteList parklogic.com/).
- Final URL https://sixpackabs.com/ only. No final mobile URL, tracking template, final URL suffix or custom parameters at customer, campaign, ad group, ad or keyword level. No campaign or ad-group assets; only a customer business logo.
- Change history since Nov 10: ad edits Nov 10 (2) and Nov 14 13:37 only. Nothing since.

## Site checks (domain we control only; no third-party host contacted)
- DNS (ns1.wordpress.com and 8.8.8.8): apex A 192.0.78.185 / .248; www CNAME apex; deals, ww1, ww12, wildcard and 9 other legacy names NXDOMAIN. Registrar Namecheap, NS WordPress.com.
- Host header deals.sixpackabs.com sent to WordPress IPs: 403, no redirect.
- Homepage: 200, no redirect, for desktop Chrome, mobile AdsBot, AdsBot, and with google.com referrer + gclid. http and www redirect only to https apex.
- /desktop/science on apex: WordPress 301 (x-redirect-by: WordPress, closest-slug guess) to /science-based-six-pack-with-biohack-supplements/ (200). /desktop/ketox: 404.
- Homepage hosts: WordPress/Jetpack CDNs, gravatar, jsdelivr (lite-youtube), Google tag GT-55B9VXZW (contains G-H78EXV18JR; only Google, Facebook, merchant-center-analytics domains), YouTube, Instagram, shop.sixpackabs.com, absbyai.com.
- REST content: 220 posts/pages + 91 spa_video + sitemap: zero hits for parklogic, deals.sixpackabs, ketox, ww12, desktop/, or the four unconfirmed domains.
- shop.sixpackabs.com (Shopify) returns a Cloudflare "Verifying your connection" challenge to scripted requests; not bypassed, not inspected. It is linked from the homepage but is not the ad destination.

## Gmail (read-only)
- Nov 28 7:32 AM clarification is in Sent. No Google reply after Sourav's Nov 23 2:41 AM message.
- Held draft 1a2239c1b96c3014 still unsent. Proposed replacement: brain artifact fresh-scan-email-draft.md (not sent).
- Sourav Nov 23 recommends a targeted check, then Appeal "Made changes" or an ad edit, 72 h recrawl. Not done: no cause found, Dan forbids ad rewrites and unjustified "Made changes".

## Appeals
- Policy Manager appeal history not re-read today (Ads web needed a separate sign-in). Last recorded (Nov 16): 61736603 Compromised Site review complete / failed; 61735511 Unreliable Claims not reviewed / failed.

## Result
Not reproduced. No current redirect or reference to ParkLogic or the named domains on any host we control. Remaining gap: Google's own scan record. Nothing fixed or staged; nothing to roll back.

Evidence: tmp/spa-ads-remediation-20261129/ (ads-read.json, ads-read2.json, policy-live.json, headers.txt, extra-checks.txt, desktop-science-headers.txt, home-*.html, gtag.js, rest-*.json).
