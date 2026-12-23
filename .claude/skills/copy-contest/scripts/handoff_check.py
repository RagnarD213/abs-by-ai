#!/usr/bin/env python3
"""Check the fixed opening and offer in the exact Markdown sent to a writer."""

import argparse
import hashlib
import json
from pathlib import Path


def lock_block(approved):
    items = approved["items"]
    if not items or len({item["id"] for item in items}) != len(items):
        raise ValueError("Expected a nonempty list of uniquely identified ads or sections")
    lines = ["# Dan's fixed opening and offer", "", f"Source: {approved['source']}", ""]
    for item in items:
        lines.append(f"## {item['id']}")
        for key, title in (("visuals", "Opening visuals"), ("opening", "Exact spoken opening, in order"),
                           ("promises", "Required spoken promises")):
            if values := item.get(key):
                if not isinstance(values, list) or not all(
                    isinstance(value, str) and value.strip() for value in values
                ):
                    raise ValueError(f"{item['id']}: {key} must be a list of nonempty source lines")
                lines.append(f"### {title}")
                for value in values:
                    lines.extend("> " + line for line in value.splitlines())
        lines.append("")
    lines.extend([
        "Preserve these lines and promises. Put any unfinished fulfillment work in a separate build note.",
        "",
        "---",
        "",
    ])
    return "\n".join(lines)


def new_receipt(source, packet, authored_prompt=None):
    approved = json.loads(source)
    prefix = (lock_block(approved) + "\n").encode("utf-8")
    if authored_prompt is not None:
        if not authored_prompt.strip() or packet != authored_prompt:
            raise ValueError("The outbound packet differs from the complete handoff Dan wrote")
    elif not packet.startswith(prefix):
        raise ValueError("The actual outbound packet does not start with the exact approved opening and offer")
    elif not packet[len(prefix):].strip():
        raise ValueError("The actual outbound packet is missing the assignment after its source locks")
    return {
        "source_sha256": hashlib.sha256(source).hexdigest(),
        "packet_sha256": hashlib.sha256(packet).hexdigest(),
        "dan_wrote_entire_packet": authored_prompt is not None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    locks = sub.add_parser("locks", help="print the required prefix from the approved source record")
    locks.add_argument("--source", type=Path, required=True)
    for command in ("record", "verify"):
        action = sub.add_parser(command)
        action.add_argument("--source", type=Path, required=True)
        action.add_argument("--packet", type=Path, required=True)
        action.add_argument("--receipt", type=Path, required=True)
        action.add_argument("--authored-prompt", type=Path,
                            help="use the original untouched file when Dan wrote the entire prompt")
        if command == "record":
            action.add_argument("--reviewed-all-instructions", action="store_true", required=True,
                                help="confirm the entire writer-facing prompt was reviewed for overrides")
    args = parser.parse_args()
    try:
        source = args.source.read_bytes()
        if args.command == "locks":
            print(lock_block(json.loads(source)))
            return
        authored = args.authored_prompt.read_bytes() if args.authored_prompt else None
        receipt = new_receipt(source, args.packet.read_bytes(), authored)
        if args.command == "record":
            args.receipt.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
            print(f"Recorded reviewed handoff: {args.packet.name}")
        else:
            if receipt != json.loads(args.receipt.read_bytes()):
                raise ValueError("The approved source or actual packet changed after review")
            print(f"Verified exact reviewed handoff: {args.packet.name}")
    except (OSError, ValueError, TypeError, KeyError) as exc:
        parser.exit(1, f"Writer handoff blocked: {exc}\n")


if __name__ == "__main__":
    main()
