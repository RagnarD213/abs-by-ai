# Facebook followers → Instagram follow-back review (Dan, 2026-10-22)

Dan's personal Facebook profile (facebook.com/danroseninja) cannot be a Meta ad audience (Meta builds audiences only
from Pages and Instagram business accounts). Instead, a daily routine finds which of his Facebook followers have an
Instagram account and opens **5 matches every morning** in Chrome. Dan confirms each one is the same person and decides
himself whether to follow them from @danrosefit, so they see his content and may follow back.

- Routine: scheduled task `fb-ig-follow-matches-daily`, 6:45 AM every day (runs when the Claude app is open).
- Helper: `scripts/social/fbig_match.py` (`load`, `next`, `record`, `review`, `stats`).
- Ledger: `~/.absbyai-fbig/ledger.json`, **outside the repo** on purpose: it holds other people's names and profile
  links, and the repo may be public. Never copy it into the repo, a commit, an artifact or a Drive file.
- The list: 584 followers scraped 2026-10-22 from facebook.com/danroseninja/followers (Facebook shows only these, not
  the 2.8K header count). Many are pending friend requests; a good share are new spam accounts.

## Hard rules

1. **Read only.** Never click Follow, Message, Like, Confirm/Delete request, or anything else that acts, on Facebook or
   Instagram. Dan does every follow himself.
2. **Only `match` reaches Dan.** A match needs **the same person's face** visible in a photo on both sides (profile
   photo, posts or videos), **plus** at least one more signal agreeing: name or nickname, city, workplace, school, a
   handle built from the Facebook name, or "Followed by" people Dan knows. Anything weaker is `unsure` and stays out.
   - **A logo, brand, cartoon or object never counts as the face** (Dan, 2026-10-22, after a TikTok run sent him
     @mycoarranguez on a matching "Ascend" logo: "this guy has no pictures, so how did you tie it back?"). If Dan
     could not confirm it himself by looking at the pictures, it is not a match.
   - **The account must show a real, used profile:** at least a few posts or videos where the person appears. An account
     with no posts or videos, or no photo of the person, is `unsure` however strong the name match.
3. Look only at what both profiles show publicly to Dan's logged-in accounts. Do not dig further (no tagged photos of
   other people, no friends lists, no other sites), and keep no photos.
4. Pace like a person: one search at a time, a 3 to 5 second pause between searches, keep going until **5 matches** are
   recorded today (Dan, 2026-10-22: 5 every day, not fewer). Safety cap: 80 followers checked per run; stop there only
   if 5 still are not found, and say so.

## Steps per run

Chrome extension tools (`mcp__claude-in-chrome__*`), Dan's Chrome is signed in to his Facebook and to @danrosefit.

1. `python3 scripts/social/fbig_match.py next 80` gives the next unchecked followers.
2. For each follower:
   - **Facebook:** open their profile URL, wait 3 s, take a 0.5-scale screenshot (photo, name, nickname in brackets,
     city, work, school, mutual friends). An obvious spam or business account, or one with no photo and no details:
     `record` as `skip` and move on.
   - **Instagram search:** on `https://www.instagram.com/explore/` click the search box at the top (about x=780, y=35 in
     the 1564-wide frame), type the full name, wait 3 s, read the results with:
     ```js
     [...new Set([...document.querySelectorAll('a[href^="/"]')].filter(a=>/^\/[A-Za-z0-9._]+\/$/.test(a.getAttribute('href'))&&a.innerText.trim()).map(a=>a.innerText.replace(/\n+/g,' | ')))].slice(0,8)
     ```
     Nothing plausible: triple-click the box and try first + last name, then the nickname or a distinctive piece of the
     Facebook vanity URL (e.g. `oletsky` from `julie.oletskykatz`). A result that says "Followed by …" is a strong lead.
   - **Candidates:** open at most 3 plausible profiles. Read the header text (`document.querySelector('header').innerText`).
     The button reads `Following` or `Requested`: record `already_following`. Otherwise take a 0.6-scale screenshot and
     compare against the Facebook photo and details under rule 2.
   - **Record** one line per follower, always:
     ```bash
     python3 scripts/social/fbig_match.py record '{"u":"<facebook url>","result":"match","ig":"<handle>","why":"<one plain sentence: what matched>","confidence":"high|likely"}'
     ```
     `result` is one of `match`, `no_account`, `unsure`, `already_following`, `skip`.
3. When 5 matches are recorded today, or the 80-follower cap is hit: `python3 scripts/social/fbig_match.py review`
   prints the review page path. Open it and every match together in a **new Chrome window**, brought to the front,
   with Bash (the extension cannot open local files; `open -a` scattered them among Dan's existing tabs on 2026-10-22
   and he thought the run had not happened). Replace the page path and the profile URLs:
   ```bash
   osascript -e 'tell application "Google Chrome"
   make new window
   set URL of active tab of front window to "file://<review page path>"
   repeat with u in {"https://www.instagram.com/<handle1>/", "https://www.instagram.com/<handle2>/"}
   tell front window to make new tab with properties {URL:u}
   end repeat
   set active tab index of front window to 1
   activate
   end tell'
   ```
4. Close the extension tabs you worked in. Nothing is committed (the ledger is outside the repo).
5. Report one or two plain lines: how many matches are open, how many followers checked, how many left
   (`fbig_match.py stats`). No em dashes.

## TikTok pass (Dan, 2026-10-22)

Same followers, same hard rules, same 5 a morning, for Dan's TikTok @danrosefit. Routine
`fb-tiktok-follow-matches-daily`, 7:30 AM (after the Instagram run, so the two never write the ledger at once). Every
helper command takes `--platform tiktok`; TikTok results are kept apart from Instagram's.

- `fbig_match.py next 80 --platform tiktok` lists followers already matched on Instagram first, with `ig_result` and
  `ig` (their Instagram handle). A follower whose Instagram result is `skip` (spam or business): record `skip` on
  TikTok at once, open nothing.
- **Search by URL** (no typing): `https://www.tiktok.com/search/user?q=<name or handle>`, wait 4 s, read with:
  ```js
  [...document.querySelectorAll('a[href^="/@"]')].filter(a=>a.innerText.includes('Followers')).slice(0,8).map(a=>{const c=a.closest('div[class*=Container],div[class*=Item]')||a.parentElement.parentElement;return a.getAttribute('href')+' :: '+a.innerText.replace(/\n+/g,' | ')+' :: '+((c.querySelector('button')||{}).innerText||'')})
  ```
  Try in order: the Instagram handle (when there is one), the full name, first + last, the nickname. The Instagram
  handle reappearing as the TikTok handle is a strong signal, but still confirm the face or logo under rule 2.
- Candidate profile: `https://www.tiktok.com/@<handle>`, read the header text and the button. `Following` or `Friends`:
  record `already_following`. Accounts with no videos, or whose avatar and videos never show the person's face (logo-only accounts included), are `unsure` (rule 2).
- Record with `--platform tiktok` and `"ig":"<tiktok handle>"` (the field holds the handle on either platform).
- Close: `fbig_match.py review --platform tiktok`, then open the page and each match in a new Chrome window exactly as in step 3:
  `https://www.tiktok.com/@<handle>`.

## Traps (2026-10-22 pilot)

- Instagram's search API (`/api/v1/web/search/topsearch/`) returns an HTML page to a script; use the search box.
- Followers list: run long scroll loops in the background (`window.__…` state, poll it), or `javascript_tool` times out
  at 45 s. The Followers tab ends above "Check-ins"; drop those place links. Download the result as a JSON file from the
  page (a blob link) rather than returning it, which truncates.
- To refresh the list later (new followers): scrape again and `fbig_match.py load <file>`; only new links are added.
