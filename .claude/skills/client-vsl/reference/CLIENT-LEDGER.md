# The client ledger: nothing a client writes is ever lost again

**Revision scope (Dan, 2027-01-02).** Route [limited revisions to an approved cut](../../../../Docs/rules/client-work.md#limited-revisions-to-an-approved-cut-dan-2027-01-02) before using the full-build commands below. Keep the client decisions and a record of the changed scenes and delivery checks. The full-film review and receipt requirements below apply to full builds.

Follow [cumulative checks and micro-approvals](REVISION-SAFETY.md) at intake and on resume. Resolve edits inside old paragraphs before itemizing. The plan gate permits short decision previews. The full build, review and delivery gates check the complete history even when the page covers a subset.

**Rule.** Every instruction a client gives (brief, feedback doc, Upwork message, review-page picks and notes) and every
promise we make back goes into `CLIENT-LEDGER.json` in the private job folder, in the source's exact words, the same
turn it arrives. The film cannot be planned, built, reviewed or delivered past a failing ledger gate. Tool:
`.claude/skills/client-vsl/tools/client_ledger.py` (`--help` lists every command).

## Why (Joint Vigor, 2026-11-19: what actually went wrong)
Eric reviewed the trial lead in a detailed feedback doc on 11-09 (19 timestamp notes, seven overall directions) and
added a reference to it on 11-10. We replied "I can make every one of those changes", "Your feedback will be built
into the full VSL" and "I'll check it out before I start the full edit". The full film sent on 11-18 had none of the
timestamp notes and 80 of the sales-letter images he asked us not to reuse. Traced cause by cause:

| # | What failed | Evidence | What stops it now |
|---|---|---|---|
| 1 | **His notes existed only in his doc and our reply.** No file of ours listed them one by one. | The round 2 handoff shrank 19 notes to "Every timestamp revision will be made". | Sources saved word for word; one ledger item per instruction; quotes must match the source or `add` refuses |
| 2 | **Each round was planned from the last handoff plus his newest message**, in a fresh chat: a telephone game. | Round 3 handoff: timestamp notes gone. Round 4 plan: the no-sales-letter-images rule gone too. | `gate --stage plan` at the start of every round reads the whole ledger, not the last message |
| 3 | **The round structure only carried answers to OUR questions.** Notes that needed no A/B pick ("E doesn't need a comparison") had no round that owned them; the style lock was "written from the picks". | `STYLE-LOCK.md` of 11-16 has no line about his feedback doc. | The lock is written from picks AND every open ledger item; `gate --stage build` fails if an open item's id is in no brief |
| 4 | **"Approved" was invented.** He paid the $5 trial milestone and Dan approved the lead; the round 4 brief called it "approved by Eric" and said he "approved these rules in R1 to R3". His feedback doc was his review of that lead. | `BLOCKS-BRIEF.md` lines 8 and 16; a regression check then proved the head matched the un-revised trial. | `lint`: any "approved by the client" line must cite an approval item quoting his own words. A paid milestone, Dan's approval and silence are not approval |
| 5 | **Promises in our messages were not tracked.** The 11-10 reference he added, and our "I'll check it out", appear in no job file before 11-19. | No mention of it in any handoff or plan. | Our sent message is a source (`--kind ours`); each "will do" is a `promise` item. `recheck` flags a client doc that changed after we read it |
| 6 | **Every check compared the film with our own plan.** Six fresh reviews got the script, the lock and our rules, never his doc. Review F even wrote "I could not establish whether Eric approved this". | `REVIEWER-BRIEF.md` input list. | The reviewer gets his sources and `report --for reviewer`, marks every row; `gate --stage deliver` needs a PASS per item |
| 7 | **Dan's review page showed our fix list, not Eric's notes**, so Dan had no way to catch it. | `make_review_r2.py`. | The page opens with "What the client asked for", each row a chapter link |
| 8 | **The delivery message reported on picks only.** | Message of 11-18. | The message answers his notes one by one (`report --for client`) |

Seven of the eight are the same thing: the client's words were not an input to the step. Careful work on the wrong
target is what shipped.

## When to run what
| Moment | Do, in this order |
|---|---|
| **Round 0, intake** | `init`. Save the brief and every linked instruction doc as text in `<job>/client/`, `source` each, `add` one item per instruction, `itemized`. |
| **Any client message arrives** (before replying, before any other work) | Save it word for word, `source --kind message`. Fetch every doc it links, AND every doc already registered, again: `recheck` each (clients edit docs after sending them). `add` items. `itemized`. `sweep`. |
| **We reply** | After Dan sends: save the sent text, `source --kind ours`, one `promise` item per thing we said we would do or look at. |
| **Start of every round and every new chat on the job** | Read the client thread to its newest message yourself (not a handoff's summary), `sweep`, then `gate --stage plan`. A handoff never replaces this. |
| **After we send the client a question, and before every build, review and long overnight run** | Read the thread again to its newest message. The client answers questions within hours, and the round keeps building on the old answer otherwise. (Joint Vigor R27, 2026-11-27: the client answered our label and Joint Age Test questions under two hours after we asked. The session read the thread only at its start, so it found his reply 19 hours later, after every overnight build had kept the labels he asked us to remove.) |
| **Before full assembly or render** | `gate --stage build --brief STYLE-LOCK.md BLOCKS-BRIEF.md ...`. Every open item id must be in a brief, with its fix and its owner block. |
| **Fix landed in the finished master** | `done ID --at <film time> --evidence <frame pulled from the master>`. |
| **Before the reviewer** | `gate --stage review`. Give the reviewer `report --for reviewer` plus the client's source copies. |
| **Reviewer verdicts** | `review ID --result pass|fail --at T --by REVIEW-x` for every row. A fail is a MUST. |
| **Before the final full-film page and delivery** | `gate --stage deliver --file FILE --rows ROWS.json`. Paste its PASSED line into the receipt and the message draft. A send without it is not allowed. |

## Live feedback during an active edit

- **At intake and handoff:** In the private job folder, record the verified client room, registered feedback docs, and the single current edit owner/task in `FEEDBACK-CHECK.md` (reuse an existing equivalent record if present). Reuse the existing revision handoff when ownership changes. Make the successor read the last successful check and unresolved items; don't run a second editor or send updates to the retired one.
- **When to check:** Reuse existing authenticated Upwork alerts as wake-up signals. While production is active, check at least every three hours between safe work checkpoints (or on the existing authorized scheduler, if available). Check again immediately before queueing a full or overnight render and before finalizing any delivery, regardless of the last interval. If feedback arrives during a render, preserve the run and outputs; don't publish an affected export until reconciled. Stand down the production backstop when the job is paused, waiting with no active edit, delivered or closed. Recheck on resume.
- **What counts as checked:** Read new messages through the latest in the verified client room and check the actual linked feedback docs, including newly linked notes or comments. Full notification text can be an early signal; snippets, cached copies, timestamps alone and our own revision table are not substitutes. Reuse verified read-only connectors. Save the check time, newest native message ID, and doc revision/comment IDs or text fingerprints in the private job record. Feed actual changed text to the ledger and use `recheck` as needed. Do not record a successful `sweep` if required sources were unreadable. Record the gap, continue unrelated reversible work, and do not treat a check failure as approval to render or ship an affected cut. Without a live scheduler, record the next check at the current task's safe checkpoints and do not claim background coverage.
- **What to route:** Deduplicate by native message ID and document revision/comment ID or normalized note fingerprint, including the same instruction repeated in chat and a doc. Preserve both source references, but send one revision packet to the current owner: exact client wording, source and timestamp, affected time range/style/promise, and any approved choice it supersedes. The owner logs it once before more affected work. A clear on-scope edit does not need a new round of approval; use a safe checkpoint and update only the affected section. For uncertain treatments, prepare [micro-approvals](REVISION-SAFETY.md) for the client through Dan. Escalate conflicts with Dan’s instructions, scope, cost or timing to Dan. Keep existing render, source and approval gates.
- **What does not change the edit:** Route access requests and status questions to client-message. Do not invent a revision, restart a render, send a reply, or expand access from this intake procedure. Preserve separate authorization and sending rules.

At the existing build/review/delivery gates, use `--max-age-hours 3` for an active client edit in addition to the immediate checks above. The age flag only checks a recorded sweep timestamp; it does not fetch either source for you.

## Item rules
- **Exact words only.** Never paraphrase a client note into the ledger; `add` refuses a quote it cannot find in the
  source. Put our interpretation in the brief next to the id, not in the item.
- **One instruction, one item.** "Replace the TSL images at 5:38 and 5:41" is two film positions under one item; a
  whole-film direction ("Caucasian actors throughout") is a `rule` and is checked over the whole film, every round.
- **Positive notes are items too** ("I really like this split-screen scene", "please keep this caption style"): type
  `rule`, so a later change cannot remove what he liked.
- **Only the client drops a client item.** `waive` needs his words from one of his sources. Dan's approval, a SHIP
  review, schedule pressure or "it looks better this way" cannot close one. If we disagree, Dan asks him.
- **Replace only the part explicitly reversed** with `supersede JOB ID --by LID --reason WHY` (the brief said five testimonials; his feedback said
  three). Both stay in the ledger.
- **A style or key-visual pick is an `approval` item** quoting his pick message. It approves exactly what the page
  showed him, nothing around it.
- **Trial or sample footage is our draft** until he says in writing it is approved. Rebuild it from his feedback for
  the full film; never reuse it "as approved", and never write a regression check that proves the new film matches it.
- Questions he asks us are `question` items, closed when our answer is sent.
