# Project delivery and standing provider permissions

After a push blocker, finish “Delivery and deployment” through verification. Confirm the commit reached main, the automatic Railway deployment completed successfully and the finished change works on the live site.

Read `Docs/memory/hub-app.md`, `Docs/memory/hub-workflow.md`. Memory: `auto-commit-push`.

- Delivery and deployment
- Standing authorization for routine provider configuration
- Standing authorization for SixPackAbs.com content and site changes
- Standing authorization for analytics and telemetry configuration

## Delivery and deployment

- Do not leave changes made for a task only on the local computer.
- After completing and verifying each change, commit all changes made for that task, push them to the `main` branch immediately, and confirm the automatic Railway deployment completes successfully.
- Verify the finished change on the live production site at `https://absbyai.com`.
- Treat commit, push, deployment, and live-site verification as required parts of completing every change. Do not wait for a separate request to perform them.
- Do not include unrelated pre-existing local files or changes in a commit unless they are part of the current task.
- **From the main project folder, push only with `scripts/git/safe-push.sh -m "message" -- <your files>`** (Dan, 2026-10-01). It commits only the files you name, merges GitHub's changes and pushes. Never `git pull --rebase`, `git stash` or `git add -A` there. Codex worktrees and other clean checkouts push with plain git; the script refuses to run in a worktree.
- If the script stops (exit 2: another session's edits are in the way; exit 3: needs a hand merge), report the files it lists and put one board entry up the same day. Do not commit more on top. `scripts/git/drift-check.sh` shows how far the folder is from GitHub.
- **A shared file is committed and pushed the moment it is edited (Dan, 2026-10-05).** Shared means any file under `.claude/skills/_shared/`, `AGENTS.md`, `CLAUDE.md`, `Docs/`, `scripts/`, and any skill file another job also uses. Edit it, then `safe-push.sh` that file in the same step, before going back to the task. Never leave one uncommitted until the end of a task.
- **When `safe-push.sh` stops on another session's files (exit 2), clear it instead of walking away (Dan, 2026-10-05),** if every blocking file was last modified more than 2 hours ago. The script prints each file's age. Run the same command again with `--adopt-stale`: it backs the files up to `tmp/`, commits them as they are with the message "Commit pending edits from earlier sessions so main can merge", and pushes. If a blocking file was modified inside the last 2 hours, its owner is live: put up the board note as before and retry at the end of the task. This replaces "Do not commit more on top" for the stale case only.
- Why: from 10-02 to 10-05 nothing from the main folder reached GitHub (41 commits stuck) because unsaved edits to shared files blocked the merge and every session left them for someone else.
- **Two Macs: a job on each keeps the folder level with GitHub (2026-11-15).** Every 30 minutes `scripts/two-mac/checkout-sync.py` pushes this Mac's commits through a merge that needs no working folder, so another session's unsaved edits cannot block it, then updates the folder to GitHub's version, keeping every unsaved edit. Keep pushing with `safe-push.sh`; if it stops on exit 2 your commit is safe and the job pushes it: do not ship the same change again from a clean checkout. If the job reports STOPPED (`python3 scripts/two-mac/checkout-sync.py --status`, also shown in the drift notice), do the fix in `scripts/two-mac/README.md`. The board and the handoff index keep both sides' lines when two sessions edit the same spot; delete your own stale duplicate.

## Standing authorization for routine provider configuration

- You are authorized to make routine, non-destructive external-account changes needed to configure, repair, verify, or maintain Abs By AI's email delivery and closely related production-provider setup without asking for confirmation each time.
- This standing authorization includes email-provider settings, sending-domain setup, SPF/DKIM/DMARC and related DNS records, sender and reply-to identities, mailbox forwarding, restricted API-key creation or rotation, Railway environment variables, provider verification checks, and the deployments caused by those configuration updates.
- Keep credentials secret, use least-privilege access, verify changes after applying them, and explain the result in simple language.
- This authorization does not permit sending emails to customers, activating marketing automations, purchasing or upgrading paid plans, destructive account or DNS actions, domain transfers, or application-code changes unless the user separately requests them.

## Standing authorization for SixPackAbs.com content and site changes

- You are authorized to create, edit, and publish content and site changes on sixpackabs.com (WordPress.com) without asking for confirmation each time: blog posts, pages, templates, template parts, CTAs, email-capture forms, tracking snippets, and SEO metadata.
- Follow these settled decisions: keep the informational content, disclose AI imagery according to the November 15, 2026 deception-risk rule, one email list on Resend, no display ads under ~50k views. (Full history/rationale, if needed: `AI_COORDINATION_ARCHIVE.md`.)
- Verify every change on the live site after publishing and record it in the coordination file.
- This authorization does not permit deleting existing posts or pages, changing the domain or DNS for sixpackabs.com, purchasing plans or plugins, or sending email to the list.

## Standing authorization for analytics and telemetry configuration

- You are authorized to create and modify PostHog dashboards, insights, annotations, and event definitions, and to add or adjust analytics tracking code (PostHog events, Google Ads tags, UTM conventions) in the product and on project sites, without asking for confirmation each time.
- Any tracking-code change to production follows the normal delivery rules: commit, push, deploy, live-verify, and flag native-retest triggers.
- This authorization does not permit deleting historical analytics data, changing feature flags that alter app behavior for users, granting other people access to analytics accounts, or purchasing paid analytics plans.
