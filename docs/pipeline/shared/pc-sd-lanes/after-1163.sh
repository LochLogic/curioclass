# After PR 1163 merges: science (after DAY 2.1): lead's `done` for 017:pileup, pull main, restart.
# library, computer-science, cte (idle in waterfall wait) and health, physical-education, sel, eld: STOP, pull main, restart; ONLY stays.
cd /s/CurioClass
P=/c/Users/Cory/AppData/Local/Programs/Python/Python313/python.exe
until [ "$(gh api repos/lochlogic/curioclass/pulls/1163 --jq .merged 2>/dev/null)" = "true" ]; do sleep 300; done
echo "$(date +%H:%M:%S) 1163 merged"
LANES="science library computer-science cte health physical-education sel eld"
for l in $LANES; do touch /s/CurioClass/_work/lanes/sd-$l/build/lanes/$l/STOP; done
left="$LANES"
while [ -n "$left" ]; do
  next=""
  for l in $left; do
    if powershell -c "(Get-ScheduledTask CurioSD-$l).State" | grep -q Running; then next="$next $l"; continue; fi
    if [ $l = science ]; then
      (cd /s/CurioClass/_work/lanes/sd-science && $P -X utf8 scripts/codex_lane.py done science science-kindergarten:017:pileup) || { echo "science: done failed; not started"; continue; }
    fi
    powershell -NoProfile -ExecutionPolicy Bypass -File S:/CurioClass/_scratch/sd-lanes/start-lanes.ps1 -Lanes $l
    sleep 60
  done
  left="$next"
  [ -n "$left" ] && sleep 20
done
echo "$(date +%H:%M:%S) all restarted"
