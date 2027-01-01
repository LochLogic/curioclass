# batch-all.sh <lanes to skip besides the usual>: combined batch from lead/lane-batches with no course held out
export PYTHONUTF8=1; cd /s/CurioClass/_work/batch
git fetch -q origin; git checkout -q -B lead/base-all lead/lane-batches || exit 1; : > /s/CurioClass/_scratch/hold-stamps.txt
python -X utf8 scripts/lane_batch.py build --first lead/base-all --skip ela,ela-8,ela-9,ela-10,statistics,sel,cte,library,health,computer-science,eld,physical-education,$1 > /s/CurioClass/_scratch/batch-build.txt 2>&1
grep -vE "^ {5}" /s/CurioClass/_scratch/batch-build.txt | tail -20 | cut -c1-200; git branch --show-current; git diff --name-only origin/main HEAD | wc -l; git diff --name-only origin/main HEAD -- courses | cut -d/ -f2 | sort | uniq -c
bash /s/CurioClass/_scratch/batch-check.sh
