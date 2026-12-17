#!/bin/bash
# After PR 1461 merges: K uC for retro-science/-social-studies; soft-restart the other 14 retro lanes on new main.
cd /s/CurioClass/_work/lanes
st() { powershell -NoProfile -c "(Get-ScheduledTask CurioSD-$1).State" | tr -d '\r'; }
mm() { (cd $1 && git fetch -q origin main && git merge -q --no-edit origin/main && git push -q origin lane/$1 2>/dev/null; echo "$(date +%T) $1 merged main $(git rev-parse --short HEAD) rc=$?"); }
until [ "$(gh pr view 1461 --repo LochLogic/curioclass --json state -q .state)" = MERGED ]; do sleep 60; done
echo "$(date +%T) 1461 merged"
for w in retro-science retro-social-studies; do [ "$(st $w)" != Running ] && { mm $w; powershell -NoProfile -c "Start-ScheduledTask CurioSD-$w"; echo "$(date +%T) $w restarted"; }; done
left=$(ls -d retro-*-[0-9] retro-math retro-ela | tr '\n' ' ')
for w in $left; do touch $w/build/lanes/STOP; done
for i in $(seq 1 720); do
  for w in $left; do
    if [ "$(st $w)" != Running ]; then mm $w; rm -f $w/build/lanes/STOP; powershell -NoProfile -c "Start-ScheduledTask CurioSD-$w"; echo "$(date +%T) $w restarted"; left=$(echo " $left " | sed "s/ $w / /"); fi
  done
  [ -z "${left// /}" ] && break; sleep 60
done
echo "left: $left"
