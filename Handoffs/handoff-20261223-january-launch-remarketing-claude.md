# January launch: remarketing campaigns and campaign plan (Great Again T + All American Greens)

Written December 23, 2026 from Dan's daily planning chat. **Dan starts it.** Claude Opus 5.6, High, on the M6. Chat name: `January Launch Campaigns`. Google Ads account `3427170837` (342-717-0837).

## Goal

Dan: "should set up remarketing campaigns in advance for January" and "do more planning for the January launch in terms of how I should set up the campaigns." January is the all-out launch month for both offers.

Done when:
1. Visitor audiences exist for both funnels and are confirmed to be collecting.
2. One remarketing campaign per offer is built, **PAUSED**, and read back clean.
3. Dan has one short review page with the January campaign plan and the choices only he can make.

Do the audiences first. They can only be useful once they hold people, and Dan flies at 11:55 AM Central on December 24.

## Authorization and limits

- Approved: creating audiences, and building campaigns, ad groups and ads PAUSED.
- Not approved: enabling anything, spending, or changing the two live campaigns (status, budget, bids, targeting, ads). Dan manages the Greens campaign by hand.
- No new ads and no new marketing copy. Reuse approved ads and their approved text.

## Verified December 23 (live, read-only). Recheck before relying on it.

| | Great Again T (GAT) | All American Greens (AAG) |
|---|---|---|
| Cold campaign (ENABLED) | `24648468645` | `24652323751` |
| Last 14 days | $20.64, 61 clicks | $25.79, 40 clicks |
| In-Stream 16:9 group | `211419119268` | `204592528764` |
| Shorts 9:16 group | `211419118308` | `202992926797` |
| Custom goal | `6460640403` | `6460604319` |
| Initial-sale conversion | `7907328453` | `7948474222` |
| Pages on shop.sixpackabs.com | `/pages/great-again-t`, `/pages/great-again-t-quiz`, `/pages/great-again-t-order` | `/pages/greens`; confirm the quiz and checkout paths |

- GAT's 4 reported conversions were YouTube follow-on views as of the December 21 receipt, not sales.
- **No open audience in the account is named for shop.sixpackabs.com or either funnel.** The website lists are for absbyai.com. The general lists ("All visitors", 180 people; "All site visitors - 540 days", 760) need their rules checked before use.
- The YouTube "watched any video" lists cover general channel viewers and currently show a display size of 0. Find out whether that is a privacy threshold, a broken link or a format limit. In October they held about 21,000.
- GAT Shorts ad `835543139221` is DISAPPROVED. Find out what it is and why, report it, and do not copy it.
- All four older remarketing campaigns are PAUSED (`24169507109`, `24305381214`, `24316408288`, `24437265255`). Leave them alone.

## Part 1: audiences

For each offer, separately:
1. Sales page visitors, 7 and 30 day.
2. Quiz starters or finishers who did not buy, 30 day. Check which events the page really sends.
3. Reached checkout and did not buy, 14 and 30 day.
4. Purchasers, 540 day, used only to exclude.
5. Viewers of that offer's own ad videos, 30 day, if the account supports it.

Confirm the Google tag fires on every page these depend on, and that the lists use that tag. Prefill from past visitors where Google allows it. Try the API first; if a list type cannot be made there, use Ads in Dan's Chrome. If a page or quiz change is waiting for Dan's approval in the chat `GAT + AAG Funnel Fix`, do not edit those pages. Coordinate through its results.

Before building campaigns, use a Google `validateOnly` run plus the account's own eligibility messages to learn whether these audiences can serve for these two products. If Google will not serve them, stop Part 2 and give Dan the best alternative, such as contextual or custom segment campaigns.

## Part 2: remarketing campaigns, PAUSED

- One Demand Gen campaign per offer. Follow the current naming style, with `[RMKTG]` in the name. US, same exclusions as the matching cold campaign, optimized targeting OFF.
- Keep checkout abandoners apart from general page visitors only if the lists are large enough. Otherwise use one website group and one video viewer group.
- Exclude that offer's purchasers.
- Copy only ENABLED, approved ads whose page matches the group. Every ad in a group uses the same domain. Give the links their own `utm_campaign` so remarketing sales can be told apart. AAG text must pass the tame lint.
- Bid only on that offer's initial sale, through its custom goal. **Trap:** attaching a custom goal leaves six inherited goals active. Set all six `campaignConversionGoal` rows to `biddable: false` and verify the count of biddable goals is 0.
- Placeholder budget: $5 a day each. Suggest a frequency cap and a starting bid with a reason.
- Useful code: `scripts/ads/api/client.js` (search, dry run, policy), `dgen-rmktg-campaigns.js` (pattern to copy), `dgen-gat-add-ad.js`, `dgen-aag-add-ad.js`. Dry run, apply, then read back every setting.

## Part 3: January campaign plan, one page

Dan's direction from December 23:
- $5,000 into each offer for early evaluation.
- "Unless it's a total bomb, I go to 10,000 if I'm making, let's say, at least projected 2,000 back, and then I evaluate from there."
- If one or both work, he goes all in on the fitness business. If neither works, he splits his time with client work.

Cover, per offer: campaign structure, daily budget ramp to $5,000 with dates, the share for remarketing, what to check at set spend points, and the exact rule for continue, fix or stop. Use real costs, upsells, refunds and refills from the funnel records, and show break-even cost per customer. List what must be true before scaling: stock, supplier connection, checkout tests, approved ads.

**Settle with Dan, do not assume:**
1. What "2,000 back" means: revenue, profit, or money above ad spend. Earlier planning used about 0.7 return on ad spend as the pivot line, which is $3,500 back on $5,000.
2. The total cap. $10,000 on each offer is $20,000, while an earlier plan capped both offers together at $10,000 to $15,000.

Show the plan with your recommended answer to each so he can approve it quickly.

## Read first

`AGENTS.md`, `Docs/rules/ads.md`, `Docs/memory/gat-aag-conversion-goals-and-secondary-tracking.md`, `Docs/GAT_WARMUP_CAMPAIGN_RECEIPT_20261221.md`, `Docs/GOOGLE_ADS_API.md`, `Docs/greens-funnels-20261129/`. Older model, verify first: `Docs/GREAT_AGAIN_T_FUNNEL_PLAN_20261110.md`.

Finish with a receipt in `Docs/`, a link to the review page, and what still waits on Dan. Outward-facing text has no em dashes.
