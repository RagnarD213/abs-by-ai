# Google images on Dan's subscription (Flow, Image mode)

Google's still-image model (Nano Banana Pro) is generated in Google Flow on Dan's Google AI Ultra, driving his Chrome, the same
way `_shared/veo/FLOW-RUNBOOK.md` does for video. No API (the paid scripts stay locked; consumer plans cannot use the API).

**Pacing and methods (Dan, 2026-12-11):** any method and pace is allowed (see FLOW-RUNBOOK, "Pacing and methods"). Included credits only; never automate login, passwords, account settings or billing; on any Google warning, CAPTCHA or identity check, stop immediately and tell Dan.

**Status 2026-10-30: MAPPED** (first run: three 9:16 Nano Banana Pro images, DS-43 covers, balance 24,162 before and after).

Steps (viewport about 1543x784; find controls by label if coordinates drift):
1. FLOW-RUNBOOK sections 0 to 2: own tab, avatar menu shows credits and Visible watermarking (was OFF), home page **New project** (click by `find` ref, a coordinate click on the banner did not work). Agent pill is grey by default in a new project.
2. Click the settings chip at the right of the prompt box. Popover: **Image | Video** toggle, aspect row (16:9, 4:3, 1:1, 3:4, **9:16**), model dropdown (**Nano Banana Pro**, Nano Banana 2 Lite, Nano Banana 2.1 default), count **x1..x4** (default x2), and "Generating will use N credits". Choose Image, 9:16, open the dropdown and pick Nano Banana Pro, x1. Settings persist for the project. Escape closes.
3. Reference photo: install the file-input hook from FLOW-RUNBOOK section 4, click the **+** left of the Agent pill (asset picker), **Upload media**, `find` "file input", `file_upload` the JPEG, wait about 4 s, click the asset row, **Add to prompt**. The reference chip shows in the prompt box.
4. Type the prompt (click the text area first), click the round arrow. Each submit CLEARS the prompt and DROPS the reference chip: for the next image press **+** again, click `identity-reference.jpg` in the list (the list re-sorts as new results appear, so look before clicking), **Add to prompt**, then type. No re-upload needed in the same project.
5. A 9:16 image finishes in about 20 to 30 s (tile shows a percentage, then the picture).
6. Download: click a tile to open the editor (filmstrip of all results at top, switch by clicking a thumbnail), click the download arrow top right, choose **1K Original size** (2K and 4K are "Upscaled": never click). It lands in ~/Downloads as `<auto title>_<hash>.jpg`, 768x1376 for 9:16. Convert with `sips -s format png`.

Cost: Ultra showed "0 credits" for Nano Banana Pro x1 and the balance did not move across three images (24,162 before and after). No agreement or payment screens appeared. No visible mark was on the saved images with Visible watermarking OFF (the invisible SynthID mark is not visible).

Lessons from the 2026-11-07 clip-library run (30+ images, 0 credits; it used three parallel agents, which is no longer allowed):
- **Never type a multi-paragraph prompt with the type action**: the first blank line submits a truncated prompt. Focus the
  `.ProseMirror` prompt box and insert the whole text with `document.execCommand('insertText', false, TEXT)`, then click the arrow.
- Viewport is now about 1568x741. A project can switch to a list layout (tiles left, prompts right); the newest tile is top left.
- Check the tab title shows YOUR project name before submitting.
- The download menu needs about a 1 s wait after it opens before clicking **1K Original size**.
- Clicking near a just-finished tile can attach it as a reference chip: check the chips before every submit.
- ~/Downloads is shared by every session: list it before each download, copy only the one new file, delete only that file.
- **Downloads land on the Mac that runs the connected Chrome, not the Mac the session runs on (2026-11-14).** With two Macs the Claude in Chrome browser can be the M2's: Flow said "downloaded" but the M6's ~/Downloads stayed empty, and the files were in `ssh m2 'ls -lt ~/Downloads'`. Check both Macs before calling a download failed. Each 1K download of the open image is a separate file; switch images with the filmstrip buttons (find "Man performing..." refs) and click the **1K Original size** menuitem by `find` ref about 1.5 s after the menu opens.

Rules that hold from the start:
- Same prompt text and same reference photos as the Codex twin, so the test compares models, not prompts.
- Visible watermarking switch OFF (as for video). If a visible mark still lands on an image, report it: it would give the model away.
- A refusal (shirtless, "reputational risk") is DATA: `blind.py add ... --source google --note "refused: <reason>"` is not possible
  without a file, so write the refusal in the set folder's `google-refusals.txt` and tell the main agent. Never retry by rewording
  around a safety filter; one retry with the plain prompt is enough.
- Credits low or any new agreement/payment screen: stop and report, as in FLOW-RUNBOOK. Never pay.
- Run it as a background `flow-veo`-style sub-agent (Sonnet, run_in_background) so editing continues.

## December 2026 Flow screen (RA-57 R3, 2026-12-22)
- The project is a chat. Type `/image` or `/animate` in the box and press Return. Images: Nano Banana 3, 1K native, 0 credits on Ultra.
- `/animate` has Start and End slots. Click a slot, type the exact file name, press Return. A click on a filled slot empties it. Slots and
  prompt clear after each submit. The chip at the right shows model, length and count; click it to read the credit cost.
- Edit a picture: `/image`, plus sign, pick the frame, Add to prompt, then describe only the change and name what must keep its size and
  place ("waistband and shorts stay in exactly the same place"). That stopped the body growing between START and END.
- Download: right-click the tile, hover Download, then **720p Original size** (video) or **1K Original size** (image).
- Uploads: override `HTMLInputElement.prototype.click` for file inputs, click Upload media, then use file_upload on the caught input.
