# Check the actual writer handoff against Dan's source

Use this before a writer receives an outline, copy assignment, or revision with Dan's authored opening or explicit offer. Check each actual outbound prompt, including one prepared for Dan to paste. Repeat after changing the source or adding any instructions.

1. Read Dan's latest prompt and source document directly. Record the source link and revision. For each ad or section, copy his exact opening lines in order, any supplied first-frame or action cues, and each specific requested promise. Preserve verbatim CTA lines where he supplied them. Use the latest finished script as the fixed source when Dan wrote one. Create this record before drafting the writer instructions, independently of the packet being checked.
2. Assemble one final text file per writer. Start it with the source-lock block, then include all of the starter, shared assignment, style directions, referenced writer instructions and any launch or revision notes that the writer will receive. If Dan writes the whole handoff himself, use his original text as the full writer prompt and keep the source-lock record separate. Review the **whole file** side by side with Dan's source. An opening copied into an appendix still fails if another instruction permits replacing or reordering it. An offer copied into an outline still fails if the assignment makes it conditional, puts it only in notes, or substitutes another deliverable.
3. Keep any production or fulfillment gap in a separate build note. Read Dan's latest clarification before deciding whether there is a gap. Timing pressure can move the rest of a locked opening into the next beat in original order. If you think Dan made a mistake or an instruction materially conflicts with the evidence, ask him about the exact instruction and any proposed fix before changing it. A draft, reference, or prototype cannot resolve that choice for him.
4. Record the reviewed packet and verify it immediately before sending. Deliver those same bytes. For a CLI run, verify immediately before feeding that file to the writer and use the file as the full prompt. For Antigravity, hand Dan the checked file to paste in full. When preparing a revision, check the full new message and any text added to the prior approved packet. A failed check means correct the packet before dispatch.

## Record and verify

The independent source record is UTF-8 JSON. Use the exact source wording in the arrays. The source value can include the document revision. Use one item per writer assignment unit.

```json
{
  "source": "Dan's approved Google Doc URL and revision",
  "items": [
    {
      "id": "ad-01",
      "visuals": ["[EXACT OPENING ACTION IF SUPPLIED]"],
      "opening": ["Dan's first line.", "Dan's second line."],
      "promises": ["Promise the complete five-food video and the delicious green smoothie recipe."]
    }
  ]
}
```

From the project root, use the printed lock block as the first text in the outbound packet. Append the complete assignment after it.

```bash
python3 .claude/skills/copy-contest/scripts/handoff_check.py locks --source approved-source.json
python3 .claude/skills/copy-contest/scripts/handoff_check.py record --source approved-source.json --packet writer-prompt.md --receipt writer-prompt.checked.json --reviewed-all-instructions
python3 .claude/skills/copy-contest/scripts/handoff_check.py verify --source approved-source.json --packet writer-prompt.md --receipt writer-prompt.checked.json
```

Record only after comparing every instruction. The tool verifies the exact lock block and fingerprints the full packet and source to detect later additions. The coordinator's comparison is what catches a contradiction elsewhere in the brief. Keep the source record and receipts with private contest files. Use the same source for the separate check of the writer's returned script.

When Dan wrote the entire prompt, pass `--authored-prompt dan-original.md` to both `record` and `verify`. The tool compares the actual packet byte for byte with Dan's file. Use the approved source record for the separate editorial comparison. Keep concerns in a message to Dan, outside his prompt.
