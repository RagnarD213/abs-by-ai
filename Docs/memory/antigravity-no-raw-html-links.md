---
name: antigravity-no-raw-html-links
description: "12-11: Never hand Dan a file:// link to a raw .html file in Antigravity (it opens as source code); show a rendered visual PNG/Markdown artifact or Generative UI artifact instead"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-11T18:31:00-06:00
---

When showing Dan a visual preview of an email, webpage, or HTML layout in Antigravity, NEVER link him to a raw `file:///.../preview.html` scratch file. Clicking a plain `.html` file link in Antigravity opens the raw HTML source code editor instead of rendering the page.

**Why:** On 2026-12-11 Dan clicked `preview-4a55jDzpPL0.html` to review a sample broadcast email and got raw HTML code ("I can't review that email. It's just a bunch of HTML").

**How to apply:**
- Render real desktop and phone screenshots via headless Chrome (and inspect them with `read_file` to verify zero clipping or broken images), then embed the PNGs in a **User-Facing Markdown Artifact** (`UserFacing: true`) in the artifact directory, OR use a proper Generative UI HTML artifact (`write_file` with `ArtifactMetadata: { UserFacing: true }` and any external images inlined as base64 data URIs since CSP blocks external image URLs).
- Never claim an unrendered `.html` file link is a visual preview.
