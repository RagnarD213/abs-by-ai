#!/bin/zsh
exec python3 "/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/_shared/renderq/renderq.py" run --group SL-14 --unit-seconds ${U:-45} -- "$@"
