# Organic engagement and YouTube pins

Dan's November 17, 2026 policy applies to organic video and image posts. For a ranking, reaction, real choice or experience, ask one question viewers can answer easily. For a clear lesson or demonstration, offer one specific reason to follow or subscribe. Use Dan's voice and plain words. Make the ask fit the audience. Continue genuine viewer replies through the existing engagement workflow. Use no keyword-to-DM promises.

## At setup and release

- Save the chosen line as `engagement_prompt` in the video config. Write follow benefits as “Follow for …”. YouTube converts them to “Subscribe for …”. A question ends with a question mark. Keep the prompt under 180 characters and free of links, hashtags and long dashes. Preserve existing useful description links and tracking.
- Use the same line in the caption and the supported scheduled first-comment field on Instagram and Facebook. The caption provides the release-time ask on TikTok. If native TikTok comment access is available, use it after publication and record the actual comment. Only record pinning where visibly supported.
- YouTube has the prompt in the description at release. For the comment, use the release worker when it can verify the exact public video and owner channel. The daily Claude routine `youtube-pinned-comment-daily` verifies and pins in Chrome as the backstop. It works only with matching public content and the planned text. Ads and private videos get no comment.
- Record an actual post ID, publication time and comment ID separately from the scheduled intent. A visible pin is separate again. A delayed comment never stops an approved release. For a retry, read the existing owner thread first and reuse the exact comment if found. Do not displace a manual or viewer pin. Record the conflict.

## Verify or repair the YouTube pin in Chrome

1. Run `node scripts/youtube/pinned_comment_gap.js --json`. Use the planned text. A historical video with no planned comment is not a new gap.
2. Open the exact video in the Chrome owner account. For media checks, start muted, verify mute and keep playback silent. Confirm the owner controls and open the comments.
3. Use `scripts/youtube/pinned_comment_helper.js` if your Chrome tool supports it. Call `H.a(text)` first. It reports an existing pin or existing comment before opening the composer. Preserve a conflicting pin. If the text is already posted by the channel, continue with the pin steps. Otherwise type the exact text and call `H.b1()`.
4. Call `H.b2()`, `H.b3()`, then `H.b4()` individually as the menu and confirmation appear. Verify the exact owner thread via `H.b5()` and the visible “Pinned by” badge. Record with `node scripts/youtube/pinned_comment_gap.js --mark <videoId> "<text>"` only after verification. If the exact planned thread is already pinned, verify and record it without another write.

## Measure the test

The November 17 rollout plan and observed data live in `output/social-engagement-20261117/`. Record topic, format, placement and caption-only versus spoken treatment. Take comparable snapshots around 24 hours and seven days. Keep views and reach separate. Summarize outside-account messages and post-attributed follows or subscriptions per 1,000 views, plus unique participants. Exclude Dan's owned accounts and label paid or mixed traffic. Record missing metrics explicitly. Compare within platform, format, topic and placement. Account-wide follower changes are context. Check a sample of apparently responsive comments before counting them as answers.
