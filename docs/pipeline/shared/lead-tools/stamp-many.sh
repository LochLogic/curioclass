# stamp-many.sh <worktree> <slug> "<text>" <node>... : files a small-change read on each node that has changed, one at a time
cd /s/CurioClass/_work/$1; s=$2; t=$3; shift 3; export PYTHONUTF8=1
for n in "$@"; do st=$(python -c "import sys;sys.path.insert(0,'scripts');import stamp;print(stamp.state('$n'))" 2>&1 | tail -1)
 if [ "$st" = held ]; then echo "$n held already"; else bash /s/CurioClass/_scratch/delta-stamp.sh "$n" "$s-$(echo ${n##*:}|tr . -)-$(echo ${n%%:*})" "$t" 2>&1 | tail -1; fi; done
