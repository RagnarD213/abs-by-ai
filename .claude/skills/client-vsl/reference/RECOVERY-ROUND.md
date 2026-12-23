# When the client is unhappy with a full edit: the micro-approval round

For every client revision page, follow the [client feedback and revision standard](</Users/danrrose/Projects/Claude/Projects/Abs By AI/Docs/rules/client-work.md#pair-each-client-comment-with-the-revision-on-every-review-page-dan-2026-12-15>).

**Standard since 2026-12-10 (Dan).** On Joint Vigor Upsell 1, Eric rejected Draft 1. The next round went to him as a micro-approval page: every change was a short clip in context, and our recommendation was already picked. He sent back definitive picks on all 38 items, mostly "Recommended," plus 14 targeted notes. There was no wave of negative feedback. Dan: "this round was more successful than our last round in determining what Eric wanted definitively and avoiding a lot of negative feedback ... this level of micro-approval should be our standard way of dealing with the client expressing dissatisfaction with the first-round edit."

**Trigger.** Run this round when a client is dissatisfied with a full edit. That covers any of these:
- a rejection;
- "disappointed" or "not what we wanted";
- a long list of notes;
- a repeat of a note from an earlier round;
- a draft that misses the brief.

It applies to the first round and to any later full round. It applies to every client video: front-end VSL, upsell, ad or vertical. Do not answer dissatisfaction with another full render. The next thing the client sees is a micro-approval page.

[REVISION-SAFETY.md](REVISION-SAFETY.md) still governs the records: ledger, revision plan, packet hashes, approval logging and the final comparison. This page sets the scope and the client-facing format of the round.

## 1. Intake: every note, verbatim
- Log the client's message or doc in the ledger word for word (`client_ledger.py source`, then `add` per instruction, then `itemized`).
- Split each independent instruction into its own item.
- For every note, find:
  - the timestamp in the version they watched;
  - the spoken line under it;
  - where that moment sits now.
- Re-read the full rejection history (`rejected-sources.json`, earlier feedback docs, front-end rejections for an upsell) before choosing any replacement footage.

## 2. Build one micro-approval page covering the whole round
- **Every change gets an item, not just the uncertain ones.** Each item is a short playable clip in context (about 5 to 20 seconds) with:
  - the real narration;
  - real speed and the real surrounding shots;
  - the lead-in and exit.
  
  Clear fixes still appear as an item with one option, so the client sees and approves them. Nothing the client will notice in the full draft should surprise them there.
- **Options.**
  - Give two to four genuinely different options where a choice is plausible. One option is fine where only one reading makes sense.
  - The recommended option is **pre-selected** and labeled "Recommended."
  - Use the same time window for every option, so only the decision changes.
- **Music.** Give each section's music as playable mixes over that actual section, at the final level under the voice.
- **Callouts and text overlays.** List every one as its own Keep / Remove item, timed to the words it belongs to.
- **Quote the client.** Put their own words next to every item they commented on: date, then their exact sentence. Add one plain line saying what changed and why.
- **Group** the items by section in film order: opening, mechanism, offer, close, callouts.

### Page format (Dan's simple top, 2026-12-10)
The client should feel this is quick, not a ton of work.
- **Top:**
  - the title;
  - one sentence: "Every change in Draft N is a short clip below. My recommended option is already picked on each one, so you only need to tap something if you want it different.";
  - a single **"Skip To A Clip"** dropdown, grouped by section;
  - one **"My Picks"** button;
  - one short context line.
  
  No step lists, instructions block or progress counters.
- **My Picks:** a floating "My Picks" button. It produces a numbered plain-text list, one line per item ("1. Opening music: Option 3 (Soft inspiring background, bright)"), plus any note the client typed on an item. The client pastes it straight into Upwork.
- **Build and hosting:**
  - Design phone first: 375 px with no horizontal overflow, and the dropdown must fit.
  - Host only on socialresponsemarketing.com, unlisted and noindex. Never a claude.ai link.
  - Add version cache-busters on clip and poster URLs (`?v=<mtime>`), so a re-rendered clip is never served stale.
- **Template:** the Joint Vigor OTO1 Draft 2 page, in the private SRM repo under `clients/goldenroots-naturals/joint-vigor-vsl/`:
  - `make_oto1_d2_spec.py` (items, recommended picks, client quotes);
  - `encode_oto1_d2_web.py` (web clips);
  - `build_oto1_d2_review_page.py` (page);
  - the M2 renderer `render/d2/samples_d2.py`.
  
  Live example: https://socialresponsemarketing.com/review/jv-oto1-r2-8nmrpc/

## 3. Before the client sees it
- Run silent checks:
  - every clip plays (206 responses);
  - the dropdown jumps to each item;
  - My Picks produces the right list;
  - no overflow at 375 px.
  
  Then hand the page off paused.
- Dan reviews the private copy first.
- The Upwork message that sends the page is pasted in chat for Dan's OK before it goes out (memory `client-messages-review-in-chat-first`).

## 4. When the picks come back
- Log every pick and every note as separate ledger items, word for word. Record "Recommended" and "Approved" picks as approvals.
- **A note overrides its pick.**
  - "Recommended" plus "neither of these works" means replace the footage.
  - A pick plus "make it larger" means that option with the change.
  
  Map each item to its sample clip ID and the final change.
- **Draft the reply for Dan's review** (`/client-message`). It should:
  1. thank the client and confirm every pick and note goes into the next round;
  2. answer each direct question plainly ("Yes, we can do this with AI");
  3. play back any note with two readings in one sentence ("Just to make sure I read this right: ...");
  4. recommend with a reason on open asks like "open to better ideas";
  5. list the remaining changes in one sentence;
  6. commit a delivery day.
- **New footage gets a second, smaller page.** New AI clips, new stock or new motion graphics that came out of the notes go on a short follow-up micro page before the full render. Keep it to just those items.
- **Write the handoff** for the full round. Include a table of every item: number, pick, clip ID, and each note turned into a concrete task with its timestamps.

## 5. Full render
Only after every item is decided:
- Render all versions with the picked options.
- Run every gate and the independent whole-film review.
- Compare each exported beat with the clip the client approved.
- Dan's private review comes first, then delivery.

## 6. Proof it works, and what the follow-up page taught (Dan, 2026-12-11)
The Joint Vigor Upsell 1 follow-up page covered just the 11 new or changed pieces from the client's 14 notes. The client approved all 11 the next morning. He took "Recommended" on every item that had options (four of them), and sent three short notes, each naming one exact fix.

Dan: "a fairly successful round where we didn't get any major negative feedback from the client, and we got clear directions on what should be changed. A lot of the rounds where we didn't do review pages like this, the feedback was ambiguous, and then he wasn't happy with how we implemented it later."

Do the same on every client round. Also apply these lessons:

- **A visible change has to be obvious.**
  - Twice the client asked for a larger product image. Twice a 14% increase came back as "Looks the same to me."
  - When a note asks for bigger, louder, slower or brighter, make a change a viewer notices at a glance: at least 1.5 times the size, about 3 dB or more for level.
  - Measure it against the version the client watched, in pixels or in dB, and put the before and after numbers in the round's notes.
  - Apply it everywhere that graphic appears (every CTA and the end card share one graphic).
- **Pin down the exact shot.**
  - "I'm not sure about the warehouse b-roll" meant one shot, a worker in a hard hat. The recommended option kept that worker and replaced only the shot after it.
  - When a note names footage loosely, list every shot in that window with a still and its time. Then either cut every candidate or ask which one, in one line, with the stills.
- **Each item says in one plain line what changed,** next to the client's quoted note. The client can answer item by item without rewatching anything.
- **Late items join the same page.** When one fix needs longer (the joint animation), add it to the live page as soon as it passes. Don't start a second page. The client reviews everything in one pass.
- **Map the client's numbers to item titles.** He numbers his picks in page order (1 to 11), which doesn't match the earlier page's item numbers.
- **Give real choices on new footage.** For each new footage item, give three or four options: stock, an AI take and the current footage. Pre-pick the strongest. The client chose the recommended option every time, so a careful pre-pick saves a round.
