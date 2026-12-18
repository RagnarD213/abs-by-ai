---
name: No YouTube AI label on VSL and upsell videos
description: Keep YouTube's "AI use" / containsSyntheticMedia flag OFF (No) on VSL and upsell videos so YouTube does not overlay the "(i) AI" badge on the embedded sales player.
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-18T09:00:00-06:00
---

Dan (2026-12-18), after seeing YouTube's `(i) AI` player overlay badge on `https://shop.sixpackabs.com/pages/greens-offer-2`:

> "Why is there an AI label displaying on this? Can we remove this?"
> "Remove the AI label from all of these upsells and the VSL videos"

**Rule:** When uploading Unlisted VSLs and post-purchase upsell videos to YouTube for funnel pages (All American Greens, Great Again T, and future funnels), do **not** set `containsSyntheticMedia: true` (leave YouTube Studio's **AI use** setting at **No**). In-video disclosures stay governed by the video editing rules, but YouTube's player-level `(i) AI` overlay badge must stay off on VSL and upsell embeds.
