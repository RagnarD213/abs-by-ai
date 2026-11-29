---
name: gmail-single-line-breaks-no-double-spacing
description: "Dan 2026-11-29: never send Gmail messages with double blank lines or spaced-out key/value and list lines; use normal single line breaks and visually inspect the compose box before clicking Send"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-29T21:58:30Z
---

When composing or sending any email in Gmail (browser compose box, draft update, or API), match normal human Gmail line spacing and visually inspect the rendered compose box before clicking Send.

**Why:** On 2026-11-29 (`[6-9185000041268] Multiple Polices`), inserting plain-text `\n\n` into Gmail's `contenteditable` compose editor produced double blank lines between paragraphs, list items, and `Key: Value` lines (`Appeal ID:`, `Policy:`, `Scope:`). Dan flagged the screenshot: double line breaks are an immediate giveaway of pasted AI output ("AI slop") compared to normal human emails in the thread.

**How to apply (Claude, Codex, and Antigravity):**
1. **Paragraph breaks:** Use a single blank line between paragraphs (`<div>paragraph 1</div><div><br></div><div>paragraph 2</div>` in Gmail's `div[role="textbox"]`, never `<p>` tags with extra margins and never two consecutive `<div><br></div>` rows).
2. **Lists, detail blocks, and sign-offs:** Use tight single line breaks with zero blank lines between numbered/bulleted items (`1.`, `2.`, `3.`), consecutive `Key: Value` lines (`Appeal ID:`, `Policy:`, `Scope:`), and sign-offs (`Thanks,` followed immediately on the next line by `Dan`), implemented as adjacent `<div>line 1</div><div>line 2</div>`.
3. **Beware `insertText` / `\n\n` inflation in Gmail:** Setting `innerText` or calling `execCommand('insertText')` with `\n\n` inside Gmail's compose editor often doubles blank lines. Set clean `<div>` HTML directly or verify the resulting DOM has never more than one `<div><br></div>` in a row (`editor.innerHTML` must not contain `<div><br></div><div><br></div>`).
4. **Mandatory visual check before Send:** Always capture and read a screenshot of the populated Gmail compose box before clicking **Send**, comparing its spacing directly against the other person's emails in the thread. Fix any double-spaced gaps before sending.
