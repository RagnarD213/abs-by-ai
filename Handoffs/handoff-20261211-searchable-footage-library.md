# Searchable footage library

Build working search for CONTENT and AD footage from the existing text records only.

December 11, 2026. Dan starts this in a fresh Codex chat on M6. Recommended model is GPT-6.3 Astra, High effort, Standard speed. Work from `/Users/danrrose/Projects/Claude/Projects/Abs By AI`. This is a standalone research or software task. No video production, independent film review, setup, marketing writing or contests.

## Protect the edits on both Macs

Dan said “Also just confirm that these won't require any render slots or local compute. I have a lot of edits going on right now”.

- Zero edit slots, zero render slots. Never join a queue, claim a slot, launch a helper session or change any running job. No work on the M2 or external drives, including checking media paths. No new background services, watchers or scheduled jobs.
- Use hosted Codex reasoning and hosted tools for substantial work. On the M6 allow only ordinary chat overhead, small targeted text reads and writes and brief single-process text checks. No local bulk processing, crawling, full-drive or whole-repo scans, media access, playback, decoding, hashing footage, transcription, AI inference, embeddings, builds, package installs, browser automation or parallel workers. No paid services. If work would cross this limit, finish the light portion, record the exact gap and stop there. Do not automatically resume the heavy portion later.
- Read existing sources without changing them. Keep the private deliverables together in `/Users/danrrose/Projects/Codex/2026-12-11/footage-search/` outside the shared checkout. Create that folder if needed. Reuse progress on resume. No changes to live apps, shared production tools or media catalogs. No publishing or sending anything externally.
- Complete the deliverables, including the working data and checks. Give Dan direct links, the most useful result first and specific coverage gaps. Distinguish tests actually run from future checks.

## What to build

Give Dan and his editors one private search page that answers questions like “Dan doing cable crunches”, “pointing up in a black tank”, “pool footage in portrait” or “where did I say this phrase?” Return useful source locations and times when available. Deliver working search populated with real records in this session.

## Use the existing library

- Read the format notes in `.claude/skills/_shared/rolls/README.md` and `.claude/skills/_shared/cliplib/README.md`. Use them for field definitions only. Do not invoke their production, refresh, sync or registration commands.
- Use the M6 text mirror under `Media/footage-index/<shoot>/*.roll.json`, including existing shot descriptions and transcript segments. If needed, read only selected existing time records from adjacent text files. Use `Media/clip-library/catalog.json` for permanent A/B IDs and status, and `Media/clip-library/broll-cut-list.json` for leads. Supplement gaps from `Docs/SHOOT_*_FOOTAGE_REPORT.md`, including the December 8 shoot. Treat historical copies and shoot notes as dated evidence. Do not assume the mirror equals the M2 master.
- Use the existing indexes directly. Start with the small clip catalog and a representative selection of real roll records from different shoots. Support searching additional existing text records on demand by shoot, without any up-front full-library processing. For instance, use a self-contained offline HTML file with embedded starter data and a user-initiated file selector for additional text records. Provide a clear way to select a shoot without touching raw media. No requirement to load the whole library into memory. Never trigger a bulk import on open. If a complete text snapshot can be processed remotely within the existing private workspace limits, use it. Otherwise clearly label partial coverage. Do not leave Dan with only a mockup or an empty import screen.

## Search behavior

1. Match exact spoken phrases, action descriptions, names, file stems, clip IDs and everyday synonyms. Distinguish speech matches from visible actions. Rank exact matches first. Filter by shoot, orientation, real versus generated versus stock, exercise, setting, outfit, usage and known approval status where recorded. Keep unknown fields unknown.
2. Show why a result matched, what the source says, shoot, ID, original filename, recorded path, start and end, duration, format and known previous uses. Offer one-click copy of the reference for an editor with a selectable text fallback. Never open the source video. Identify whole-roll leads separately from timed matches. No invented timestamps or claims of visual verification.
3. Preserve locked human corrections, permanent IDs, separate usable ranges and exclusion notes. Deduplicate by existing identity and time range. Keep rejected, unusable and unreviewed items out of usable results. Distinguish raw candidates from cleared clips and edited exports. Mark exercise leads as needing the normal active-rep check before use unless that exact interval already has documented verification.
4. Keep all private data offline. Escape imported text. No remote scripts, network requests, analytics or external dependencies. Show what was loaded, snapshot dates, omitted records and coverage by shoot. Provide refresh instructions using existing text records alone.

## Deliver

Provide `index.html`, readable search code, a coverage summary, a short guide and a small repeatable set of test queries with expected source IDs. Check at least 12 cases against the underlying text, including a phrase, a synonym, a permanent ID, duplicate records, portrait footage, exclusions, missing timestamps and no results. Run brief text-only checks of search logic. State whether the interface itself was tested. List any future deep indexing separately and leave it unstarted.

## Starter for Dan

```text
Read and execute "/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261211-searchable-footage-library.md". Use zero edit or render slots. Keep both Macs free of heavy work. Follow the resource limits in the handoff throughout.
```
