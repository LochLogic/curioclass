# batch-hold-out.sh <course> <lanes to skip besides the usual>: as batch-sel-out.sh for any one chain course
export PYTHONUTF8=1; cd /s/CurioClass/_work/batch; c=$1
git fetch -q origin; git checkout -q -B lead/base-holdout lead/lane-batches || exit 1
git diff --name-only --diff-filter=A origin/main HEAD | grep stamps.d | while read f; do o=$(grep -vc "$c" "$f"); s=$(grep -c "$c" "$f"); [ $s -gt 0 ] && echo "$f"; done > /s/CurioClass/_scratch/hold-stamps.txt
wc -l < /s/CurioClass/_scratch/hold-stamps.txt; head -2 $(head -1 /s/CurioClass/_scratch/hold-stamps.txt) | cut -c1-200
xargs -a /s/CurioClass/_scratch/hold-stamps.txt grep -lE '(day|section|unit|ss|course|piece):[a-z]' | xargs grep -ohE '(day|section|unit|ss|course):[a-z0-9-]+' | sort | uniq -c
git rm -rqf courses/$c data/plans/$c docs/courses/$c; git checkout origin/main -- courses/$c data/plans/$c docs/courses/$c
xargs -a /s/CurioClass/_scratch/hold-stamps.txt git rm -qf
git commit -qm "Hold $c at the published version until its open section is signed

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
python -X utf8 scripts/lane_batch.py build --first lead/base-holdout --skip ela,ela-8,ela-9,ela-10,statistics,sel,cte,library,health,computer-science,eld,physical-education,$2 > /s/CurioClass/_scratch/batch-build.txt 2>&1
grep -vE "^ {5}" /s/CurioClass/_scratch/batch-build.txt | tail -20 | cut -c1-200; git branch --show-current; git diff --name-only origin/main HEAD | wc -l; git diff --name-only origin/main HEAD -- courses | cut -d/ -f2 | sort | uniq -c
bash /s/CurioClass/_scratch/batch-check.sh
