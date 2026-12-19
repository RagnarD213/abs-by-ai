---
name: antigravity-chrome-devtools-flow-upload
description: How Antigravity uploads full-res frames and generates/downloads videos in Google Flow via chrome-devtools MCP on Dan's signed-in regular Chrome
metadata:
  node_type: memory
  type: reference
  modified: "2026-12-18T14:55:00-06:00"
---

## Why
Antigravity's built-in `browser` subagent blocks file uploads on `flow.google.com` (`NAVIGATION_NEEDS_PERMISSION: File upload is blocked on protected authentication pages`). Dan's regular Google Chrome is wired directly to Antigravity via `chrome-devtools-mcp --autoConnect` in `~/.gemini/config/mcp_config.json` (with Chrome remote debugging enabled at `chrome://inspect/#remote-debugging` and macOS Privacy & Security > Files & Folders > Antigravity > Google Chrome enabled).

## Reliable Flow Upload Recipe via `chrome-devtools` MCP
`chrome-devtools` MCP's `upload_file` and `evaluate_script(sourcePath=...)` reject local paths (`not within any of the configured workspace roots`) when Antigravity does not pass workspace roots to the stdio MCP server.

Use `FLOW-RUNBOOK.md`'s `window.__caught` file-input catch + brief localhost CORS fetch inside `evaluate_script`:
1. Install the catch on the Flow project tab (`evaluate_script`):
   ```js
   window.__caught = [];
   const orig = HTMLInputElement.prototype.click;
   HTMLInputElement.prototype.click = function() {
     if (this.type === 'file') { window.__caught.push(this); return; }
     return orig.apply(this, arguments);
   };
   ```
2. Click `Upload media` in the Flow project (captures the hidden `<input type="file">` without opening a macOS sheet).
3. Start a 10-second Python HTTP server on `127.0.0.1:<ephemeral_port>` serving the staged upload folder with `Access-Control-Allow-Origin: *` and `Access-Control-Allow-Private-Network: true`.
4. Inside `evaluate_script`, `fetch()` the full-resolution JPEG/PNG bytes from `http://127.0.0.1:<port>/<file>`, build `new File([blob], name, {type})`, add to a `DataTransfer`, assign `inp.files = dt.files`, and dispatch `new Event('change', {bubbles: true})`.
5. Immediately kill the temporary HTTP server once the tiles appear in Flow's All media grid.

## Generation & Download Notes (2026-12-18)
- Live Flow models on Ultra: `Omni 1.2 Flash` (`720p`, `4s`, 12 credits/take), `Veo 3.1 - Lite` (`4s`, 5 credits/take), `Veo 3.1 - Lite [Lower Priority]` (0 credits).
- Always confirm `Settings` -> `Return silent videos` ON and `Visible watermarking` OFF before submitting.
- Always assign **END frame first**, then **START frame**, and verify both thumbnails in the composer before clicking `Start generation`.
- On download (`More options` -> `Download`), `720p Original size` and `1080p Upscaled` are both **0 extra credits**; NEVER click `4K Upscaled · 50 credits`.
- Downloads from regular Chrome land in `/Users/danrrose/Downloads/`. Move them promptly into the job folder and archive ALL takes (used and unused) into `07 AI Generation Source Archive` + `source-register.json` under M2 `clip_library.catalog_lock()`.
