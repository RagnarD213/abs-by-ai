---
name: copy-contest-blind-review-ui
description: "2026-12-02 Blind copy-contest review page standard: white text on black background, inline word-diff highlights, blind 'What's Different' summary box under each section, identical/nearly identical badges, 'No preference' option, and zero writer-identity leaks in chat/step titles"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-02T18:27:00-06:00
---

Dan's standing preferences for blind `/copy-contest` review pages (2026-12-02, All American Greens Upsell 1 blind contest):

1. **Zero writer-identity leaks anywhere during the blind phase:** Never put model names (`Neon`, `Opus`, `Fable`, `Astra`, `Gemini`, `Claude`) or `Writer 1` / `Writer 2` labels (or per-writer total word counts) in progress checklists, tool focus lines, review HTML, JS, or chat messages before Dan submits his picks. Scramble `Entry A` / `Entry B` (or `A` to `D`) independently per section and hide per-entry writer `notes` on the blind page so note formatting cannot reveal authorship.
2. **White text on a black/dark background:** Default blind copy review pages to pure white body copy on a black/dark background (`#000000` canvas, `#0e1116` cards, `#ffffff` body copy), because harsh white backgrounds strain Dan's eyes when comparing long copy.
3. **Highlight wording differences + "What's Different" summary note:** When entries follow a tight outline or reference closely, highlight differing words and phrases inline (with an on/off toggle) and place a blind **"What's Different (what to look for)"** bulleted summary box directly underneath the side-by-side entries.
4. **Flag identical or nearly identical sections + "No preference" button:** Show a clear badge when entries are word-for-word identical (`100%`) or nearly identical (`>= 85%`), and include a **"No preference"** decision button on every section so Dan can mark ties and keep moving.
