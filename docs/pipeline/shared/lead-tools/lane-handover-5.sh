# lane-handover.sh <lane> <branch,branch> <course> <section>... : pause the lane at its next job end, merge signed copies, set them as baseline, push, restart
export PYTHONUTF8=1; L=$1; B=${2//,/ }; D=/s/CurioClass/_work/lanes/sd-$L; T=CurioSD-$L; cd $D || exit 1
say(){ echo "$(date +%H:%M) $L: $*"; }
stops(){ for d in build/lanes/*/; do [ -f $d/run.log ] && { [ $1 = on ] && echo "Lead: signed copies" > $d/STOP || rm -f $d/STOP; }; done; }
state(){ powershell -NoProfile -Command "(Get-ScheduledTask '$T').State" | tr -d '\r'; }
start(){ stops off; [ -n "$HOLD" ] && { say "left stopped"; return; }; powershell -NoProfile -Command "Start-ScheduledTask '$T'"; sleep 5; say "restarted, $(state)"; }
stops on; S=$(date +%s); while [ "$(state)" = Running ]; do [ $(( $(date +%s)-S )) -gt 5400 ] && { stops off; say "TIMEOUT, left running"; exit 1; }; sleep 45; done
[ -n "$(git status --porcelain --untracked-files=no)" ] && { say "DIRTY, not touched:"; git status --short | head -5; stops off; exit 1; }
O=$(git rev-parse HEAD); python /s/CurioClass/_scratch/hand-hashes.py before || exit 1
# UNDO="text": first revert this lane's own commits not in the signed branches whose title holds the text (repairs made on a stale copy)
[ -n "$UNDO" ] && for c in $(git log --no-merges --format=%H --fixed-strings --grep="$UNDO" HEAD --not $B origin/main); do git revert --no-edit $c >/dev/null 2>&1 && say "undid $(git log -1 --format=%h $c)" || { say "REVERT FAILED $c"; git revert --abort; git reset -q --keep $O; start; exit 1; }; done
for b in $B; do git merge -q --no-edit $b >/dev/null 2>&1 || python /s/CurioClass/_scratch/union-new-rows.py || { say "CONFLICT with $b:"; git diff --name-only --diff-filter=U; git merge --abort; git reset -q --keep $O; start; say "NOT HANDED OVER: fix the conflict and run again"; exit 1; }; done
python /s/CurioClass/_scratch/hand-hashes.py after || { say "ACCEPT FAILED"; exit 1; }
python scripts/rows.py check | tail -1; git push -q origin HEAD:refs/heads/lane/$L && say pushed; start
