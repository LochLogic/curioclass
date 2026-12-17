#!/bin/bash
# restore.sh <lane> <stage: sec|days> : new branch from main putting back what part A held back
set -e
lane=$1; stage=$2; a=/tmp/split-$lane; proof=$(git -C /tmp/lw-$lane rev-parse HEAD); tip=$(git -C $a rev-parse HEAD)
wt=/tmp/rs-$lane-$stage; cd /tmp/lw-$lane; git fetch -q origin main
rm -rf $wt; git worktree prune; git worktree add -q -B claude/proof-$lane-$stage $wt origin/main
cd $wt
if [ $stage = sec ]; then paths=$(cat /tmp/split-$lane.sec); else
  paths=$(git -C $a diff --name-only $tip $proof | grep -vxF -f <( [ -f /tmp/split-$lane.sec ] && cat /tmp/split-$lane.sec || echo __none__ )); fi
git -C $a diff --binary $tip $proof -- $paths > /tmp/rs-$lane-$stage.patch
git apply -3 --index /tmp/rs-$lane-$stage.patch
git commit -q -m "Proof unit ($lane), $stage layer: put back what part A held, now that the layer above is green on main

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01QUhvMDVA3SBUAZMLj3Eni8"
git diff --stat HEAD~1 | tail -1
python3 -X utf8 scripts/chain.py lock --base origin/main 2>&1 | grep -v "^chain lock: [0-9]" | head -3
python3 -X utf8 scripts/chain.py lock --base origin/main 2>&1 | tail -1
