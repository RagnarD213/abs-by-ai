#!/bin/zsh
set -e
cd '/Users/danielrose/Projects/Claude/Projects/Abs By AI'
for photo_id in A B C D E; do
 python3 .claude/skills/_shared/deliver/watch.py "/Volumes/Extreme/_edit_work/DS-47/round3/review/media-v2/Intro-${photo_id}.mp4" --plan /Volumes/Extreme/_edit_work/DS-47/round3/intro-qc-plan.json --out "/Volumes/Extreme/_edit_work/DS-47/round3/evidence/watch-v2-${photo_id}" --log "/Volumes/Extreme/_edit_work/DS-47/round3/evidence/watch-v2-${photo_id}.json" --clips
done
