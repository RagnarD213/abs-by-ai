# Before recommending changes to a client video

Use [the client rule](../../../../Docs/rules/client-work.md#preserve-explicit-choices-across-rounds-dan-2026-12-13). At intake or takeover, read the client's own messages, linked feedback, option descriptions and picks through the latest reply. Look up each affected scene in the private ledger across **all** rounds, including completed notes, rules and approvals. Resolve the old and current timestamps against the shot. A timestamp alone can refer to a different scene after a cut.

Keep the decisions in the private job's `client-choices.json`. One entry per independently chosen detail. Use stable keys including the deliverable, scene and property. Link the client ledger item and record the exact sample or reference, any tradeoff explained before the pick and related correspondence separately. Include rejected alternatives when they could return. Keep client data out of this skill.

```json
[
  {"key":"main.quote.position","value":"bottom","item":"L14","sample":"round 2 option B","context":"Controls can overlap. Client selected B after warning.","correspondence":["L18"]},
  {"key":"main.quote.title","value":"small","item":"L19"}
]
```

Run from the client-vsl tools folder. On each round, append new choices and review the current list before writing the plan. Check the actual proposed values in a private JSON object such as `{"main.quote.position":"bottom"}` for affected choices.

```sh
python3 client_choices.py "$JOB"
python3 client_choices.py "$JOB" --changes "$JOB/proposed-values.json"
```

For a genuine change, append the new value with its client item, `replaces` set to the previous item ID, and `why` quoting how this precise detail changed. For same-day decisions include `order_evidence` with the sequence from the original thread. Preserve older rows. Do not use a different key to bypass a conflict. Verify scope yourself. The checker verifies linked text, source and declared values, and cannot infer the meaning of a new note or inspect pixels.

Record conflicting promises separately as correspondence in the revision plan. Keep related choices in each brief and independent review, with the selected clip or frame. Compare against the last delivered version, including in bulk fixes, and repeat with the observed values for each export. A higher title, for example, leaves the previously chosen position of a separate credit unchanged. On handoff include the private record and what remains open.
