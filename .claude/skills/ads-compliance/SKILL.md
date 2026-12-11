---
name: ads-compliance
description: "Investigate Google Ads disapprovals, limited ads and account or domain flags. Use for “Compromised Site,” “Unreliable Claims,” destination errors, restricted terms, Policy Manager, appeals and support threads. Routine setup and campaign performance use other workflows."
---
For Abs By AI, first read `Docs/rules/ads.md` from the project root.

## When to use

Diagnose, fix, appeal, and escalate Google Ads policy disapprovals and account/domain compliance flags
(Compromised Site, Unreliable Claims, Misleading Content, Healthcare and medicines, Destination not working,
restricted drug terms, limited ads) across Abs By AI, SixPackAbs.com, Great Again T, and All American Greens.
Runs a two-gear workflow: Gear 1 Fast API Triage for clear single-line flags, or Gear 2 Deep Multi-AI Read-Only
Diagnosis (Carbon + Claude Opus 5.5 High + Codex Astra High independently diagnosing from a shared evidence packet,
unified and executed by Carbon, with Opus-written single-line-break gTech support emails). Use whenever Dan mentions
a disapproved or limited Google Ad, a Google Ads policy warning, Compromised Site, Unreliable Claims, an appeal,
Policy Manager, or a Google Ads support email thread, even if he does not say "/ads-compliance".


# /ads-compliance: Google Ads Policy Diagnosis, Remediation & Support Escalation

Built 2026-12-02 from the multi-AI workflow (`Carbon` + `Opus 5.5 High` + live API/domain tooling) that resolved the three-week SixPackAbs.com `Compromised Site` + `Unreliable Claims` disapproval (`Docs/SIXPACKABS_ADS_REMEDIATION_20261129.md`).

Read `references/playbook-and-traps.md` before touching Policy Manager, DNS/WordPress redirects, ad copy, or any Google Ads support email.

---

## Core Operating Rules (Non-Negotiable)

1. **Parallel *Diagnosis* = Yes; Parallel *Fixing* = Never:**
   - Multiple models (`Carbon`, `Opus 5.5 High`, `Astra High`, and optional `Neon` in `/swarm`) must work **100% read-only** during diagnosis.
   - Never let two agents mutate Google Ads, DNS, WordPress, or Gmail simultaneously. **Carbon** (or the single active coordinator session) unifies all findings, cross-checks every claim live, and executes **one** coordinated fix plan.
2. **Protect the 3-Appeal Cap & 24-Hour Review Clock:**
   - Each ad gets at most **3 self-service appeals** in Policy Manager. Never submit a self-service appeal before fixes are live, SSL-active, and cache-purged, and **never** click `Appeal issue` when `/aw/policy/review` shows `Decision type: Google Investigation` on an already-clean domain (that lock requires manual specialist override via gTech email).
   - Check `change_event` timestamps before editing an ad so you do not reset an active 24-hour support review clock.
3. **Google subscription (2026-12-11)**
   - From **Antigravity (Carbon)**: Carbon runs natively in the chat and can spawn **Claude Opus 5.5 High** (`/Users/danrrose/.local/bin/claude --model claude-opus-5-5 --effort high --no-chrome`) and **Codex Astra High** (`codex exec -m gpt-6.2-astra -c model_reasoning_effort="high"`) directly in parallel as read-only CLI investigators (and can add a `Neon` worker natively only when Dan is in `/swarm`). For headless tasks follow the rule below.
   - Use the official unmodified `agy -p` on Dan's main subscription for one complete task at a time per Mac (2026-12-11). Stop on any warning, suspension, verification or unusual activity on either Mac and tell Dan. No separate Gemini CLI, gemini.sh, token reuse, proxies, wrappers, tiny-call loops, alternate accounts, paid Gemini API or Vertex. Dan starts interactive handoffs.
4. **Dan Approves Every External Appeal, Support Email, or Spend Change:**
   - Reversible diagnostic reads and safe site cleanups (or staging a draft) need no unnecessary stops, **but** always get Dan's explicit approval before: (a) submitting a Policy Manager appeal, (b) sending any email to Google Ads Support, or (c) enabling a paused campaign / raising budgets or bids.
5. **Opus Human Support Emails + Single-Line-Break Gmail Check:**
   - Draft all outbound gTech support emails with **Claude Opus 5.5 (High effort)**, pass `python3 scripts/voice/voice_check.py --hard` (zero em or en dashes), populate Gmail's compose editor with explicit single-line-break `<div>` HTML, and visually inspect a screenshot of the compose box against the incoming thread email before clicking **Send**.

---

## Gear 1: Fast Triage (Run First on Every Request, ~2 Minutes)

Run the read-only triage script to pull exact API policy topics, `evidences` (`websiteList`, `textList`), per-asset statuses, YouTube video privacy, and recent `change_event` timestamps:

```bash
# Scan all active/paused campaigns in Account 342-717-0837 for any disapproved/limited ads:
node .claude/skills/ads-compliance/scripts/triage.js

# Or target a specific campaign or ad (includes REMOVED ads to test domain-wide vs ad-specific flags):
node .claude/skills/ads-compliance/scripts/triage.js --campaign <CAMPAIGN_ID>
node .claude/skills/ads-compliance/scripts/triage.js --ad <AD_ID>
```

**Route immediately based on what Gear 1 finds:**
- **Clear single-line copy, drug-term, or broken-URL flag (first offense, 0 failed appeals, no open gTech ticket):**
  - Stay in **Gear 1** (do not burn multi-AI tokens).
  - Identify the exact offending asset/URL (check `references/playbook-and-traps.md` Section 3 for GLP-1 / supplement claim rules and private-YouTube traps), verify the fix, present the clean replacement wording or URL fix to Dan (or apply if covered by standing rules), and re-verify via `triage.js`.
- **Hidden/domain-level flag (`Compromised Site`, mysterious `Unreliable Claims` / `Misleading Content`, `Circumventing systems`), any prior `Failed` appeal, or an open Google Ads Support case:**
  - Escalate immediately to **Gear 2 (Deep Multi-AI Investigation)**.

---

## Gear 2: Deep Multi-AI Read-Only Investigation -> Unified Carbon Execution

### Step 1: Build the Shared Read-Only Evidence Packet

1. Run `triage.js` in `--deep` mode to dump API policy evidence, 14-day `change_event` history, full HTTP/HTTPS redirect hops, TLS cert checks, `robots.txt` + all XML sitemaps, live HTML external script hosts + Google Tag IDs, and `crt.sh` historical subdomain DNS/HTTPS checks:
   ```bash
   CASE_DIR="/tmp/ads-compliance-$(date +%Y%m%d-%H%M)"
   node .claude/skills/ads-compliance/scripts/triage.js --campaign <CAMPAIGN_ID> --deep --out "$CASE_DIR"
   ```
2. If there is an open Gmail support thread or Policy Manager appeal history, inspect them **strictly read-only** (extracting full support email text, Case ID, Appeal IDs, `X of 3` appeal count, and any `/aw/policy/review` `Decision type` text) and save them into `$CASE_DIR/support-and-appeals.md`.
3. Check `AI_COORDINATION.md` so you do not collide with any active campaign/site task.

### Step 2: Independent Read-Only Diagnoses (Carbon + Opus 5.5 High + Astra High)

Feed the **exact same** `$CASE_DIR/EVIDENCE-SUMMARY.md` + `evidence-packet.json` + `support-and-appeals.md` to three independent AI families in parallel, **strictly read-only** (no file edits, no API mutations, no browser clicks):

1. **Carbon (Lead Coordinator in Antigravity):** Independently audits the evidence packet, live site/WordPress config, plugins/snippets, Search Console / Jetpack status, and Google Ads policy mechanics before reading the other two reports.
2. **Claude Opus 5.5 (High effort, independent CLI investigator):**
   ```bash
   /Users/danrrose/.local/bin/claude -p "Read $CASE_DIR/EVIDENCE-SUMMARY.md, $CASE_DIR/evidence-packet.json, and $CASE_DIR/support-and-appeals.md. Strictly read-only (modify nothing). Independently diagnose: (1) every plausible root cause of the Google Ads policy flag(s), (2) any overlooked legacy subdomains, paths, sitemaps, scripts, tags, or ad/landing-page claims, (3) appeal/review-clock traps to avoid, and (4) your recommended step-by-step fix and verification plan." \
     --model claude-opus-5-5 --effort high --no-chrome --output-format text < /dev/null > "$CASE_DIR/diag-opus.md"
   ```
3. **Astra / Codex (High effort, independent CLI investigator, zero fast-mode tier):**
   ```bash
   codex exec -C "$(pwd)" --sandbox read-only -c model_reasoning_effort='"high"' \
     "Read $CASE_DIR/EVIDENCE-SUMMARY.md, $CASE_DIR/evidence-packet.json, and $CASE_DIR/support-and-appeals.md. Strictly read-only. Independently diagnose all root causes of the Google Ads policy flag(s), edge cases other reviewers might miss, appeal-cap traps, and a concrete fix + verification plan." \
     > "$CASE_DIR/diag-astra.md"
   ```
*(Optional: If Dan invoked `/swarm` inside Antigravity for a major suspension/mystery, add one read-only `Neon` worker on the same packet as a fourth independent angle.)*

### Step 3: Carbon Unifies, Verifies Live & Executes One Clean Plan

1. **Cross-check & synthesize:** Compare `Carbon`, `diag-opus.md`, and `diag-astra.md` side by side:
   - Keep every hypothesis backed by live evidence; test any disputed URL, subdomain, redirect hop, sitemap entry, or script with `curl -sSI --max-redirs 0` before acting.
   - Check the **completeness sweep** (for example, if one model flags `ww12` and `deals`, verify **all** historical `crt.sh` hosts such as `ww1`, `ww7`, `www.deals`, and every path mentioned by support such as `/desktop/science` and `/desktop/ketox`).
2. **Execute technical fixes in one coordinated pass** (recording `before`/`after` snapshots in scratch/receipts and ensuring a 2-minute rollback path exists):
   - Reconnect orphaned subdomains (`301` + active SSL to root), add path `301` redirects, disable duplicate `404` sitemaps, fix flagged copy/metadata, purge edge cache, and run baseline URL checks (`219/219` `HTTP 200` on `sixpackabs.com`).
3. **Choose the right Google Ads review trigger (Critical Decision Gate):**
   - **If gTech confirmed the domain is clean and asked to edit/save on `Campaigns > Ads`:** Make a 1-word reversible edit on `Campaigns > Ads` and click **Save** (do **not** submit a Policy Manager appeal).
   - **If `/aw/policy/review` shows `Decision type: Google Investigation` + `Appeal status: Failed` past the 24h sync window:** Do **not** click `Appeal issue` and do **not** loop ad edits; escalate to gTech support for manual specialist override.
   - **If real site/copy fixes were just applied and a self-service appeal (`Made changes to comply with policy`) is genuinely appropriate (`<3` appeals used):** Present the appeal tradeoffs (`X of 3` appeals used) and get Dan's explicit approval before clicking submit.

### Step 4: Draft & Send Support Reply (Opus Writer + Single-Line-Break Visual Gate)

1. Have **Claude Opus 5.5 (High effort)** write the reply to the named gTech reps (`To: ads-support@google.com`, CC any specialist on the thread):
   - Genuine, human, empathetic, and appreciative (thanking the reps by name and briefly sharing why resolving this matters to our small business), plus crystal-clear IDs, timestamps, and verified actions.
   - Run `python3 scripts/voice/voice_check.py --hard` on the draft (zero em or en dashes).
2. **Show Dan the full email draft and wait for his `"Send it"` approval.**
3. **Send in Gmail with strict single-line-break verification (`references/playbook-and-traps.md` Section 4):**
   - Populate `div[role="textbox"][aria-label="Message Body"]` with explicit `<div>` HTML (one `<div><br></div>` between paragraphs; adjacent `<div>`s with **zero** blank lines inside lists, `Key: Value` detail blocks, and `Thanks,` / `Dan`).
   - Visually inspect a screenshot of the populated Gmail compose box against the incoming email above it **before** clicking **Send**.
   - Click **Send** once, wait 15+ seconds past Undo Send, and verify `#drafts` (`0` leftover case drafts) and `#sent`.

### Step 5: Follow-Through Schedule, Final Verification & Shared Memory Loop

1. **Schedule wakeup if waiting on a 24h sync window:** When Dan asks to check back after 24 hours, set a `schedule` timer anchored past the exact `change_event` timestamp so you never re-edit early and reset Google's review clock.
2. **Verify true clearance before declaring victory:**
   - Never call an issue resolved until `node .claude/skills/ads-compliance/scripts/triage.js --campaign <ID>` shows `approvalStatus: "APPROVED"` and `primaryStatus: "ELIGIBLE"` with **zero** `policyTopicEntries` across the ad and all enabled assets.
   - Check `Ad Preview and Diagnosis` (`https://ads.google.com/aw/diagnostic/AdPreview?ocid=8444849202&__c=1207582498`) for live auction status (`Eligible (Learning)` ramp-up vs `cpcBidCeilingMicros` Max CPC cap; ignore stale `"Your Google Ads Summary"` cards on `google.com`).
   - State plainly whether the campaign is `PAUSED` (`$0/day`) or `ENABLED` (and its daily budget).
3. **Close the loop:** Write/update `Docs/<BRAND>_ADS_REMEDIATION_YYYYMMDD.md` (zero em or en dashes), clear the finished item from `AI_COORDINATION.md`, save any new policy trap to shared memory + `scripts/sync-memory-to-repo.sh`, and commit with `scripts/git/safe-push.sh`.
