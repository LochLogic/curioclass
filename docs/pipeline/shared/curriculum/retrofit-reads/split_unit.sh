#!/bin/bash
# on /tmp/split-<lane> (part A already committed): also hold back section-layer changes
set -e
lane=$1; wt=/tmp/split-$lane; cd $wt
b=$(git -C /tmp/lw-$lane merge-base HEAD origin/main)
python3 -X utf8 scripts/chain.py lock --base $b 2>&1 | grep -oP 'chain lock: \K\S+(?= changes section:)' | sort -u > /tmp/split-$lane.sec
for f in $(git diff --name-only --diff-filter=A $b HEAD -- data/plans/stamps.d); do
  if ! tail -n +2 $f | cut -d, -f1 | grep -qv '^section:'; then echo $f >> /tmp/split-$lane.sec; fi
done
git diff --name-only $b HEAD -- docs/reviews | grep -E '/(stamp-read-)?sec-' >> /tmp/split-$lane.sec || true
sort -u -o /tmp/split-$lane.sec /tmp/split-$lane.sec
while read p; do
  if git cat-file -e $b:$p 2>/dev/null; then git checkout -q $b -- $p; else git rm -q $p; fi
done < /tmp/split-$lane.sec
git add -A; echo "held back sections: $(wc -l < /tmp/split-$lane.sec)"
git commit -q --amend -m "Proof unit ($lane), part A: unit and scope-and-sequence reads first; sections, then days, follow

The chain lock lets a layer change only once the layer above is green on the base, so
the unit layer merges first.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01QUhvMDVA3SBUAZMLj3Eni8"
python3 -X utf8 scripts/chain.py lock --base $b 2>&1 | grep -v "^chain lock: [0-9]" | head -5
python3 -X utf8 scripts/chain.py lock --base $b 2>&1 | tail -1
