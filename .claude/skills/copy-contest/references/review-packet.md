# Review packets

Build using Python's standard library only:

```sh
python3 .claude/skills/copy-contest/scripts/build_packet_review.py contest/packet-r1.json contest/review-r1.html
```

Open the HTML locally or serve it through an existing private review service. No third-party scripts or network requests are embedded. This helper builds the review artifact; it does not launch contestants, upload files or send feedback to models. The coordinator performs those actions within authorization.

Packet shape:

```json
{
  "id": "product-contest-r1",
  "title": "Product VSL section review",
  "opening": "Dan's exact opening, including any locked filming cues.",
  "sections": [
    {
      "id": "s02",
      "title": "The prospect's problems",
      "context": "Exact outline instruction and neighboring context.",
      "entries": [
        {"id":"fable-r1-s02","label":"Fable","model":"Verified version or unknown in supplied historical entry","round":1,"source":"Source URL or immutable file","text":"Exact section copy"},
        {"id":"opus-r1-s02","label":"Opus","model":"Verified version","round":1,"source":"Source","text":"Exact section copy"},
        {"id":"neon-r1-s02","label":"Neon","model":"Verified version","round":1,"source":"Source","text":"Exact section copy"},
        {"id":"astra-r1-s02","label":"Astra","model":"Pending","round":1,"source":"Not supplied","text":""}
      ]
    }
  ]
}
```

An empty text means missing, never a fabricated entry. Preserve full unedited drafts outside the packet, including factual notes. Put only the relevant section and cues in each text field. Blind packets use neutral labels and model metadata too; keep identifying source metadata in a separate private key, not just hidden CSS.

The SHA-256 packet fingerprint binds browser decisions and exported backups to the exact source revision. New text means a new fingerprint, preventing silent reuse of prior approvals. Keep round packets immutable. On a revision, reconcile the backup against old sources and explicitly carry accepted text/provenance into the new round. Don't relabel a prior decision as acceptance of new text.

Decision states: undecided, editing, selected, revise_all. Editing or appending excerpts requires confirming the assembled section. Reject-all requires written feedback. Full-entry picks select immediately; subsequent edits return to editing. Complete export requires every section selected with nonempty wording. Partial export shows unresolved section markers. Exports include a source map; browser downloads may need approval for the second file, so also save the decisions backup explicitly.

The page saves into that browser's local storage and can export/import JSON backups. File URLs can have browser-specific storage behavior; the page reports failures. Save JSON at every review pause. Ingest that file into the contest folder before using its decisions to revise/compile. No automatic synchronization to Google Docs or project files is claimed.
