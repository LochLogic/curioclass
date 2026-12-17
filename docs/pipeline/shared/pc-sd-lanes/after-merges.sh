# Once PRs 1099, 1106 and 1112 are all merged (checked every 10 min): end the day-hold watcher, STOP all 11 sd lanes,
# and as each stops: pull main, write ONLY (non-core lanes), library clears, restart, a minute apart.
cd /s/CurioClass
merged() { [ "$(gh api repos/lochlogic/curioclass/pulls/$1 --jq .merged 2>/dev/null)" = "true" ]; }
until merged 1099 && merged 1106 && merged 1112; do sleep 600; done
echo "$(date +%H:%M:%S) 1099, 1106, 1112 merged"
LANES="library computer-science health physical-education sel eld cte math science social-studies ela"
for l in $LANES; do touch /s/CurioClass/_work/lanes/sd-$l/build/lanes/$l/STOP; done
echo "$(date +%H:%M:%S) STOP placed on all 11"
powershell -NoProfile -c "Get-CimInstance Win32_Process | ? { \$_.CommandLine -like '*day-hold.py*watch*' } | % { Stop-Process -Id \$_.ProcessId -Force; 'day-hold watcher ended (pid ' + \$_.ProcessId + ')' }"
left="$LANES"
while [ -n "$left" ]; do
  next=""
  for l in $left; do
    if powershell -c "(Get-ScheduledTask CurioSD-$l).State" | grep -q Running; then next="$next $l"; continue; fi
    d=/s/CurioClass/_work/lanes/sd-$l/build/lanes/$l
    if [ $l = library ]; then
      /c/Users/Cory/AppData/Local/Programs/Python/Python313/python.exe C:/Users/Cory/AppData/Local/Temp/claude/s/579959371256/scratchpad/unmark.py library library-and-research-skills-kindergarten 999 10,11,12
      [ -f $d/WAITING ] && mv $d/WAITING $d/WAITING.bak-$(date +%Y%m%d-%H%M%S) && echo "library WAITING moved aside"
    fi
    case $l in math|science|social-studies|ela) ;;
      *) w=/s/CurioClass/_work/lanes/sd-$l
         if [ -n "$(git -C $w status --porcelain --untracked-files=no)" ]; then echo "$l: tracked changes; not merged, no ONLY, not started"; continue; fi
         git -C $w fetch -q origin main && git -C $w merge --no-edit -q FETCH_HEAD || { git -C $w merge --abort; echo "$l: merge failed; no ONLY, not started"; continue; }
         if ! grep -q KIND_WORDS $w/scripts/codex_lane.py; then echo "$l: 1112 not in worktree; no ONLY, not started"; continue; fi
         printf 'SEC PLAN-READ PLAN-FIX TEXT TEXT2 LEAD\n' > $d/ONLY; echo "$(date +%H:%M:%S) $l: main merged, ONLY written" ;;
    esac
    powershell -NoProfile -ExecutionPolicy Bypass -File S:/CurioClass/_scratch/sd-lanes/start-lanes.ps1 -Lanes $l
    sleep 60
  done
  left="$next"
  [ -n "$left" ] && sleep 20
done
echo "$(date +%H:%M:%S) all restarted"
