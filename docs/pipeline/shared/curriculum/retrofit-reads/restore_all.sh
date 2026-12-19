#!/bin/bash
set -e
lane=$1; a=/tmp/split-$lane; proof=$(git -C /tmp/lw-$lane rev-parse HEAD); tip=$(git -C $a rev-parse HEAD)
wt=/tmp/rs-$lane-all; cd /tmp/lw-$lane; git fetch -q origin main
rm -rf $wt; git worktree prune; git worktree add -q -B claude/proof-$lane-rest $wt origin/main
cd $wt
git -C $a diff --binary $tip $proof > /tmp/rs-$lane-all.patch
git apply -3 --index /tmp/rs-$lane-all.patch
git commit -q -m "Proof unit ($lane): sections and days with their final reads (the split held them; one PR now the lock counts same-PR final reads)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01QUhvMDVA3SBUAZMLj3Eni8"
git diff --stat HEAD~1 | tail -1

