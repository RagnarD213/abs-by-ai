"""Assign neutral IDs to a round's verified entries. Keep both paths private."""
import argparse
import json
import os
from pathlib import Path
import secrets
import tempfile


def assign(entries_path, key_path):
    entries = json.loads(entries_path.read_text())
    if not isinstance(entries, list) or not entries or not all(isinstance(e, str) and e.strip() for e in entries):
        raise ValueError("Supply a nonempty JSON array of private entry IDs.")
    if len(set(entries)) != len(entries):
        raise ValueError("Each concept needs a unique ID.")
    labels = [str(i).zfill(max(2, len(str(len(entries))))) for i in range(1, len(entries) + 1)]
    if not key_path.exists():
        key_path.parent.mkdir(parents=True, exist_ok=True)
        secrets.SystemRandom().shuffle(entries)
        with tempfile.NamedTemporaryFile(mode="w", dir=key_path.parent, delete=False) as draft:
            tmp = Path(draft.name)
            json.dump(dict(zip(labels, entries)), draft, indent=2)
        try:
            os.link(tmp, key_path)
        except FileExistsError:
            pass
        finally:
            tmp.unlink()
    saved = json.loads(key_path.read_text())
    if set(saved) != set(labels) or sorted(saved.values()) != sorted(entries):
        raise ValueError("The saved round has a different set of entries. Reconcile the roster or use a new round key.")
    return len(saved)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entries", type=Path)
    parser.add_argument("key", type=Path)
    args = parser.parse_args()
    print(f"{assign(args.entries, args.key)} blind IDs ready.")
