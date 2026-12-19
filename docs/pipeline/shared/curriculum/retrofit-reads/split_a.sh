#!/bin/bash
# usage: split_a.sh <lane>  -> makes /tmp/split-<lane> on branch claude/proof-<lane>-a with day-layer changes held back
set -e
lane=$1; src=/tmp/lw-$lane; wt=/tmp/split-$lane
cd $src; git fetch -q origin main
b=$(git merge-base HEAD origin/main); head=$(git rev-parse HEAD)
rm -rf $wt; git worktree prune; git worktree add -q -B claude/proof-$lane-a $wt $head
cd $wt
python3 -X utf8 scripts/chain.py lock --base $b 2>&1 | grep -oP 'chain lock: \K\S+(?= changes day:)' | sort -u > /tmp/split-$lane.refused || true
# day stamp rows and day read reports go with the days
for f in $(git diff --name-only --diff-filter=A $b HEAD -- data/plans/stamps.d); do
  if ! tail -n +2 $f | cut -d, -f1 | grep -qv '^day:'; then echo $f >> /tmp/split-$lane.refused; fi
done
git diff --name-only $b HEAD -- docs/reviews | grep -E '/(stamp-read-)?days-' >> /tmp/split-$lane.refused || true
sort -u -o /tmp/split-$lane.refused /tmp/split-$lane.refused
while read p; do
  if git cat-file -e $b:$p 2>/dev/null; then git checkout -q $b -- $p; else git rm -q $p; fi
done < /tmp/split-$lane.refused
echo "held back: $(wc -l < /tmp/split-$lane.refused) paths"
git add -A
git -c core.hooksPath=/dev/null diff --cached --stat | tail -1
python3 -X utf8 scripts/chain.py lock --base $b 2>&1 | tail -1
pr=$2
git commit -q -m "Proof unit ($lane), part A: section, unit and scope-and-sequence reads first; days follow in PR $pr

The chain lock lets days change only once their section is green on the base, so the
section layer merges first.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01QUhvMDVA3SBUAZMLj3Eni8"
python3 -X utf8 scripts/chain.py lock --base $b 2>&1 | tail -1
