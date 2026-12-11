---
name: design-contest
description: "Run a blind visual comparison for packaging, branding, websites or other designs. Use for “design contest,” “show competing designs,” a blind pick across models or another round of an existing contest. Excludes single-design implementation and copy or outline contests."
---
For Abs By AI, first read `Docs/rules/design.md`, `Docs/rules/handoffs-and-models.md` from the project root.

## When to use

Run a blind visual design contest for packaging, branding, websites or other design work. Use when Dan asks for competing designs from multiple models, a blind review, or subsequent rounds of an existing design contest.


# Design contest

## Choose the contestants first

At the start of each new contest, ask Dan, “Which models should compete, and what effort level should each use?” Wait for his choices before starting entries, preparing entrant-specific launches, or dispatching work. If his initial request already supplies both, it answers the question. If only some choices are supplied, ask just for the missing ones. There is no default roster, number of entrants, model family, coordinator entry, or effort. A setting such as “default” is valid if Dan chooses it. If a client lacks the chosen setting, explain the actual options and get his choice before substituting.

Record the roster and effort privately. Keep it through later rounds unless Dan changes it. If he asks for solo refinements, do them in the current chat and preserve attribution to the original designer.

## Give every entrant the same starting point

Agree on the buyer, intended use and decision Dan is making. Gather approved artwork, content, references, fixed elements, variant counts and editable deliverables. Use existing answers and project assets. Distinguish facts that are confirmed from production placeholders. Use one shared brief with the same information, reference files and submission format for every entrant. Provide private role-specific destinations outside the review directory.

Use the model and effort Dan chose in each model’s permitted client. Give him a short, paste-ready handoff for any session he must start himself, and include the exact contest sidebar title in every contestant starter prompt using `<BRIEF DESCRIPTION> - <MODEL>` in ALL CAPS (for example: `Name this chat "FUNNEL DESIGN - NEON".` or `Name this chat "LABEL DESIGN - CARBON".`; use `<BRIEF DESCRIPTION> - COORDINATOR` for a separate coordinator chat). Every AI starting a contest session renames its sidebar chat to that exact title immediately at task start (`ConversationService/UpdateConversation` in Antigravity, `set_session_title("self", ...)` in Claude). This naming format is for contests only and never leaks into blind review exports. Honor project rules for manual launches and account access. If the coordinator is also competing, finish and timestamp its submission before it opens competing entries. Only credit an entry to the model that actually produced it.

## Collect and review blind

Use separate inboxes and a last-written completion marker. When asked to monitor, keep checking in the current chat until each active entrant has deposited its complete work. Verify each required variant opens, editable assets and dependencies are present, and the art matches the brief at the intended viewing size. For a faulty or absent entry, pursue repair with the actual entrant. Keep repair messages private and independent of review IDs.

Freeze a private random mapping once the requested set is ready. Use `scripts/assign.py ENTRIES.json PRIVATE_KEY.json` for stable numeric IDs. ENTRIES.json is a JSON array of unique private strings identifying actual concepts. For paired comparisons, identify the shared concept once and keep its variants together in a consistent order. Preserve the key across corrections to that round. Create a fresh mapping for a new blind round.

Build the review from neutral, sanitized exports in a dedicated served directory. Keep filenames, metadata, HTML, URLs, asset paths and on-image text free of authorship. Match scale, camera, backdrop, crop and controls. Show the real use case first, including readable phone layouts for storefront work. Give each entry the same close-ups, full views or interactions. Test the served review at the relevant sizes, check every asset and control, and verify private files are inaccessible. Send one link and an unambiguous way to vote. Keep credits private until Dan asks to reveal them.

## Refine and lock

Record Dan’s favorites, rejected elements and reasons in his words. Track whether he chose a whole design, a specific element, or a shortlist. Give all active entrants the same anonymized reference and editable starting artwork where available. Lock the selected parts. Vary just the requested elements, with side-by-side comparisons when Dan is deciding between two treatments. Use pixel or source comparisons for elements he asks to preserve exactly. A sample count from a previous round sets no default.

On explicit final approval, record the exact selection, date and component lineage. Verify the archived source and review exports against the chosen version, update the current approval record, and close voting in the current gallery. On request, distinguish the actual makers of the final parts from influences, the coordinator and Dan’s creative direction. Handoffs identify the approved master, remaining downstream work, and verified status of print, ordering, deployment or publication as relevant. Start a separate handoff only when Dan authorizes its launch.
