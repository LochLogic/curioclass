# lane-restart.sh <lane>...: let each lane finish its job, move it onto lead/lane-batches (with main), start it again. Writes _scratch/lane-restart.log
export PYTHONUTF8=1; W=/s/CurioClass/_work/lanes; L=/s/CurioClass/_scratch/lane-restart.log
say(){ echo "$(date +%H:%M) $*" | tee -a $L; }
state(){ powershell -NoProfile -Command "(Get-ScheduledTask 'CurioSD-$1').State"  | tr -d '\r'; }
todo="$*"
for l in $todo; do D=$W/sd-$l/build/lanes/$l; [ "$l" = civics ] || [ -d $D ] || D=$(ls -d $W/sd-$l/build/lanes/*/ | head -1); for d in $W/sd-$l/build/lanes/*/; do [ -f $d/run.log ] && echo "restart for batch pull requests" > $d/STOP; done; done
S=$(date +%s)
while [ -n "$todo" ] && [ $(( $(date +%s)-S )) -lt 9000 ]; do next=""
 for l in $todo; do
  if [ "$(state $l)" = Running ]; then next="$next $l"; continue; fi
  cd $W/sd-$l; rm -f build/lanes/*/STOP
  if [ -n "$(git status --short | grep -v '^??')" ]; then say "$l DIRTY, left stopped"; continue; fi
  if git merge --no-edit -q lead/lane-batches >/dev/null 2>&1; then git push -q origin HEAD:refs/heads/lane/$l 2>&1 | grep -v remote:; say "$l moved to $(git log -1 --format=%h)"; else say "$l CONFLICT $(git diff --name-only --diff-filter=U | tr '\n' ' '), started as it was"; git merge --abort; fi
  n=$(gh pr list --repo LochLogic/curioclass --head lane/$l --state open --json number -q '.[0].number'); [ -n "$n" ] && gh pr close $n --repo LochLogic/curioclass --comment "Lane work now lands in one batch pull request about every three hours (scripts/lane_batch.py). The branch stays." >/dev/null 2>&1 && say "$l closed pull request $n"
  powershell -NoProfile -Command "Start-ScheduledTask 'CurioSD-$l'"
 done; todo="$next"; [ -n "$todo" ] && sleep 45; done
say "done; not reached:${todo:- none}"
