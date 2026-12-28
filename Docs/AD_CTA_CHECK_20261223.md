# Ad promise and page check, 2026-12-23

Dan's rule: ads that promise the quiz open the quiz, ads that promise a video open the video. Checked by Claude for every enabled ad in the two sales campaigns: full transcript, end screen, and the link opened in a browser.

**Result: 35 of 35 match. No link changed.** This replaces the earlier advice to move L04, L05 and S05 to the video page: L04, L05 and L22 say "you'll answer four quick questions, and then it starts playing", and S05's approved end screen says "Tap the button below to start the free testosterone quiz."

**Button labels: changed 2026-12-23 on Dan's yes, 23 ads.** 7 quiz ads now say Start now (asset `401407635767`), 16 Greens video ads now say Watch now (asset `450017206626`). Read back: 23 of 23 correct; the other 12 ads and every other field (links, videos, text) unchanged. All 23 ads stayed APPROVED; only the new label itself showed REVIEW_IN_PROGRESS the same afternoon. Check: `node scripts/ads/api/client.js policy 24648468645` and `... policy 24652323751`, `CALL_TO_ACTION` lines. Undo: `mutate Docs/ad-cta-20261223/undo-23-labels.json`.

**New Greens ads:** `dgen-aag-add-ad.js` now picks Start now for a `/greens-quiz` link and Watch now otherwise (`cta` in the config overrides). `dgen-gat-add-ad.js` (local only, not on GitHub) still always uses Watch now: set Start now by hand for a new Great Again T ad that promises the quiz.

**January campaigns: done, nothing left (read back 2026-12-28).** Dan said yes on 2026-12-23 to the same labels on 39 copies. 16 Greens copies were matched by the January launch chat on 2026-12-25; the other 23 sat in the two "Ad viewers" groups, which were removed on 2026-12-23. All 54 ads in the four remaining groups of GAT `24671803411` and AAG `24660555969` carry the right label. Do not run `Docs/ad-cta-20261223/january-39-labels-not-applied.json`.

**Google's review of the 23 labels: finished.** All 38 ads now in the two sales campaigns carry the right label (RA-53, RA-56 and RA-57 were added since, through the new default). 37 are approved or approved with limits; only S13 `835543139221` stays disapproved, as before.

The 20 follower ads (campaigns `24163535721`, `24422704023`, 12 films) open sixpackabs.com and promise no quiz or sales video.

| Ad | Ad ID | Promise | Opens | Button before | Button now |
|---|---|---|---|---|---|
| AAG L01 | `835558934840` | Watch the free video | Video page | Learn more | Watch now |
| AAG L02 | `835404799607` | Watch the free video | Video page | Learn more | Watch now |
| AAG L04 | `835093564227` | Watch the free video | Video page | Learn more | Watch now |
| AAG L05 | `835326309268` | Watch the free video | Video page | Learn more | Watch now |
| AAG L06 | `835320965727` | Watch the free video | Video page | Learn more | Watch now |
| AAG L07 | `835586301349` | Watch the free video | Video page | Learn more | Watch now |
| AAG L08 | `835093564230` | Watch the free video | Video page | Learn more | Watch now |
| AAG S01 | `835093537599` | Watch the free video | Video page | Learn more | Watch now |
| AAG S02 | `835396680916` | Watch the free video | Video page | Learn more | Watch now |
| AAG S03 | `835093537602` | Watch the free video | Video page | Learn more | Watch now |
| AAG S04 | `835396435888` | Take the detox quiz, get a personalized plan | Quiz | Learn more | Start now |
| AAG S05 | `835425886230` | Watch the free video | Video page | Learn more | Watch now |
| AAG S06 | `835276953792` | Watch the free video | Video page | Learn more | Watch now |
| AAG S07 | `835667103596` | Watch the free video | Video page | Learn more | Watch now |
| AAG S08 | `835558826819` | Watch the free video | Video page | Learn more | Watch now |
| AAG S09 | `835323358693` | Watch the free video | Video page | Learn more | Watch now |
| AAG S10 | `835535021007` | Watch the free video | Video page | Learn more | Watch now |
| GAT L01 | `835248885310` | Watch the free video. Mentions “four quick questions” once | Video page | Watch now | Watch now |
| GAT L02 | `835248885313` | Watch the free video | Video page | Watch now | Watch now |
| GAT L04 | `835248885316` | Free video, after “four quick questions” | Quiz | Watch now | Watch now |
| GAT L05 | `835248885319` | Free video, after “four quick questions” | Quiz | Watch now | Watch now |
| GAT L07 | `835512744467` | Take the free quiz, get a personalized plan | Quiz | Watch now | Start now |
| GAT L17 | `835430762380` | Take the free quiz, get a personalized plan | Quiz | Watch now | Start now |
| GAT L20 | `835430806258` | Take the free quiz, get a personalized plan | Quiz | Watch now | Start now |
| GAT L22 | `835379800956` | Free video, after “four quick questions” | Quiz | Watch now | Watch now |
| GAT L23 | `835430762593` | Take the free quiz, get a personalized plan | Quiz | Watch now | Start now |
| GAT L30 | `835430783932` | Watch the free video | Video page | Watch now | Watch now |
| GAT S01 | `835334174117` | Watch the free video | Video page | Watch now | Watch now |
| GAT S02 | `835334174120` | Watch the free video | Video page | Watch now | Watch now |
| GAT S03 | `835334174123` | Watch the free video | Video page | Watch now | Watch now |
| GAT S04 | `835334174126` | Watch the free video | Video page | Watch now | Watch now |
| GAT S05 | `835512714674` | Voice: new video. End screen: free testosterone quiz | Quiz | Watch now | Watch now |
| GAT S11 | `835430801038` | Take the free quiz, get a personalized plan | Quiz | Watch now | Start now |
| GAT S13 | `835543139221` | Watch the free video | Video page | Watch now | Watch now |
| GAT S21 | `835512717353` | Take the free quiz, get a personalized plan | Quiz | Watch now | Start now |

Notes
- S13 (`835543139221`) is enabled but DISAPPROVED for clickbait, so it is not showing.
- Greens S04 promises a personalized detox plan. The plan section went live 2026-12-23 at 5:22 PM Central (`Docs/AAG_QUIZ_PLAN_RECEIPT_20261223.md`).
- "Came for the video? Watch it now." shows on the quiz for L04, L05 and S05 only. L22 makes the same promise as L04 and L05.
