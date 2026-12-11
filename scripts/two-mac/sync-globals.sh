#!/bin/bash
# M6 -> M2. Keep private files out of the checkout, back up before replacing.
set -euo pipefail
umask 077
[[ "$HOME" == /Users/danrrose && "$(hostname -s)" == m6 ]] || {
  echo 'Run this on the M6 as danrrose.' >&2
  exit 1
}
files=(.claude/CLAUDE.md .codex/notes/standing-task-authorizations.md .codex/AGENTS.md .gemini/GEMINI.md)
cd "$HOME"
for f in "${files[@]}"; do test -s "$f"; done
remote=$(ssh -o BatchMode=yes m2 'set -e; test "$HOME" = /Users/danielrose; umask 077; mkdir -p ~/.startup-slimdown-backups; mktemp -d ~/.startup-slimdown-backups/globals.XXXXXXXX')
[[ "$remote" == /Users/danielrose/.startup-slimdown-backups/globals.* ]]
echo "M2 backup in $remote/before"
COPYFILE_DISABLE=1 tar -cf - "${files[@]}" | ssh m2 "mkdir '$remote/new' && cd '$remote/new' && tar -xf -"
ssh m2 bash -s -- "$remote" "${files[@]}" <<'REMOTE'
set -euo pipefail
umask 077
dir=$1
shift
cd "$HOME"
for f in "$@"; do
  test -s "$dir/new/$f"
  test ! -L "$f"
  mkdir -p "$dir/before/$(dirname "$f")"
  if [ -e "$f" ]; then cp -p "$f" "$dir/before/$f"; fi
done
for f in "$@"; do
  mkdir -p "$(dirname "$f")"
  if [ -f "$dir/before/$f" ]; then cmp "$dir/before/$f" "$f"; else test ! -e "$f"; fi
  chmod 600 "$dir/new/$f"
  mv "$dir/new/$f" "$f"
done
REMOTE
expected=$(shasum -a 256 "${files[@]}")
actual=$(ssh m2 shasum -a 256 "${files[@]}")
[[ "$actual" == "$expected" ]] || { echo 'Global files differ' >&2; exit 1; }
echo 'Verified all four files on both Macs.'
