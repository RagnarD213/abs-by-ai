# Scheduling, privacy, assessments and purchases

Read `Docs/memory/hub-workflow.md`, local-only `hub-private.md`. For email read “No em dashes in outward-facing writing” in AGENTS.md. Do not swap in an en dash (–) to fake it in outward-facing text.

Travel purchases: before spending, check availability and prepare the full dependency list, exact dates, participant assignments, required lessons/lift coverage/rentals, full taxes and fees, payment route, total cap, and refund terms. Maintain a single status ledger with one line per component. Include not booked, payment attempted/unknown, confirmed with supplier ID, amount charged and balance due. Verify every line.

- Keep private plans off the personal dashboard (Dan, 2026-11-30)
- Emails and messages to people: sound like a person, greeting first (Dan, 2026-12-22)
- Gmail and outward-facing emails: single line breaks, visually checked before Send (Dan, 2026-11-29)
- Travel purchases: verify every component (Dan, 2026-11-15)
- Meeting hours (Dan, 2026-11-06)
- Checkout and purchases: do every step up to payment (Dan, 2026-11-05)
- Assessing people and worldviews: one standard for every side (Dan, 2026-10-08)

## Keep private plans off the personal dashboard (Dan, 2026-11-30)

The Abs By AI board at `/dash` can be seen by others. Keep workouts, dates, private outings, personal companions and women's names off its cards, calendar and notes. Use private calendar information only to check availability. Leave the time open on the board or use “Unavailable” when an explicit hold is needed. See `workboard/PLANNING.md`.

## Emails and messages to people: sound like a person, greeting first (Dan, 2026-12-22)

Applies to every email or message written for Dan to a real person: accountant, lawyer, vendor, support, client, editor, friend. Dan added "Hope you're doing well!" to a drafted email before sending it, and said the draft "seemed pretty AI-generated": a long list of complex questions with no greeting and no human-sounding sentences. His instruction: "avoid purely informational, robotic-seeming emails."

- **Open like a person.** After "Hi <first name>,", write one short friendly line before any business. "Hope you're doing well!" is right for a new thread or after a gap. If something real fits better (thanks for their last help, a trip they mentioned), use that. Never invent it.
- **In a thread that is already moving, don't repeat the greeting.** Answer what they said first. The no-stock-openers rule in `client-message` still holds there.
- **Say why you're writing in everyday words** before the first question, so the ask has a reason.
- **Lighten a big ask.** Send only the questions needed now, most important first. If there are more than three, say so in a human way ("Sorry for the long list, the first two are the important ones"). Hold the rest for the reply or suggest a quick call if Dan is open to one.
- **Ask the way Dan would say it aloud.** "Do you know if a final return got filed for the old company?" beats "Has a final 2026 S corp return been filed, or is one due?" Use contractions. Don't make every item the same shape.
- **Close warmly.** One line of thanks that fits ("Thanks for your help with this, I really appreciate it"), then "Thanks," / "Dan" or just "Dan".
- **Keep it in proportion.** One or two human lines, not a paragraph of small talk. No gushing.
- **Test before showing Dan:** cover the questions and read what is left. If nothing sounds like one person writing to another, rewrite it.

## Gmail and outward-facing emails: single line breaks, visually checked before Send (Dan, 2026-11-29)

Standing rule for Claude, Codex and Antigravity. Never send a Gmail message with double blank lines between paragraphs or blank lines separating consecutive list items, `Key: Value` detail lines, or `Thanks,` / `Dan`. Double-spaced emails look like pasted AI output. In Gmail's `div[role="textbox"]` compose editor, plain-text `\n\n` via `insertText` or `innerText` can inflate into double `<div><br></div><div><br></div>` gaps: use at most one `<div><br></div>` between paragraphs, adjacent `<div>...</div>` lines (zero blank lines) inside lists, detail blocks and sign-offs, and always inspect a screenshot of the populated Gmail compose box against the thread's incoming human emails before clicking Send. Memory: `gmail-single-line-breaks-no-double-spacing`.

## Travel purchases: verify every component (Dan, 2026-11-15)

Dan explicitly requires no untracked or falsely complete half-booked trips. Before spending, check availability and prepare the full dependency list, exact dates, participant assignments, required lessons/lift coverage/rentals, full taxes and fees, payment route, total cap, and refund terms. Use refundable holds where practical; independent suppliers cannot be made one atomic transaction. Maintain a single status ledger per component: not booked, payment attempted/unknown, confirmed with supplier ID, amount charged and balance due. Verify every line of multi-product orders, not merely an order heading. Flag partial failures immediately, reconcile supplier orders and charges before retrying, and never duplicate confirmed items. Own recovery through resolution or an explicit support handoff; do not describe a trip as all set while anything required is missing or unverified. Keep personal booking details and credentials out of public business repositories.

## Meeting hours (Dan, 2026-11-06)

Prefer messages when a meeting is unnecessary. Offer or schedule meetings only entirely within noon to 7 p.m. Central (America/Chicago), except Tuesdays: noon to 6 p.m. Always check Google Calendar and avoid existing commitments. Gerben Dimmendaal's Monday, November 9, 2026 at 10 a.m. Central call is an approved exception; keep it.

## Checkout and purchases: do every step up to payment (Dan, 2026-11-05)

When Dan asks to check out or buy something, do every step available before payment: pick order types, add to cart, click Continue, fill shipping and contact details from his saved defaults, choose shipping options, and stop on the payment page. Do not stall at the cart or list clicks for him. Hand over only entering payment details or passwords and the final pay/Complete order click, and say where you stopped and the total. Dan: "I want you to do every step that you can... no need to slow things down by not clicking a Continue button or not filling in my shipping address." Memory: `do-the-clicks-yourself`.

## Assessing people and worldviews: one standard for every side (Dan, 2026-10-08)

- Assess any public figure or worldview with the same template (what they get right, what is impressive, where I
  disagree, what it means for Dan's business), the same length and the same tone, judged on their own words and
  record, never on reputation or press framing.
- **Swap test before delivering:** would I write this sentence about the closest counterpart on the other side (Trump
  and Newsom, Tate and Destiny or a feminist influencer)? If not, rewrite it. No label ("polarizing", "controversial",
  "misogynist", "extremist") for one side that I would not use for the counterpart.
- Empirical questions (sex differences, attraction research): report what the evidence says plainly, even when it is
  unpopular. Partisan policy fights: take no side unless Dan asks for my view.
- **Judge records on results, not on what supporters and critics say (Dan, 2026-10-08).** For a politician or public
  figure, measure results against their own promises and a fair benchmark (predecessor, or the rest of the country), with
  numbers and sources, then state a definite conclusion. A supporters-versus-critics summary is false balance when the
  numbers exist. If the verdict depends on a value choice rather than a number, say which one in one line.
- Why: Dan found assessments of Trump and Tate harsher than Claude would write about Newsom or Destiny.
