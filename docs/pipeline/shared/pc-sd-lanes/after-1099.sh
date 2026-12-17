# After PR 1099 merges: STOP all 11 sd lanes; as each stops, pull main and restart it, a minute apart,
# except a non-core lane whose next job is a day-layer step (day hold, day-hold.py): it stays stopped.
# Library: clear 010 DAY 1.1, 011 KEYPREP u1, 012 KEY u1 (done.txt backed up), WAITING moved aside; stays held.
cd /s/CurioClass
P=/s/CurioClass/_work/tools/python313/python.exe
until [ "$(gh pr view 1099 --json state --jq .state)" = "MERGED" ]; do sleep 60; done
echo "$(date +%H:%M:%S) 1099 merged"
LANES="math science social-studies ela library computer-science cte eld health physical-education sel"
for l in $LANES; do touch /s/CurioClass/_work/lanes/sd-$l/build/lanes/$l/STOP; done
echo "$(date +%H:%M:%S) STOP placed on all 11"
left="$LANES"
while [ -n "$left" ]; do
  next=""
  for l in $left; do
    if powershell -c "(Get-ScheduledTask CurioSD-$l).State" | grep -q Running; then next="$next $l"; continue; fi
    if [ $l = library ]; then
      d=/s/CurioClass/_work/lanes/sd-library/build/lanes/library
      /c/Users/Cory/AppData/Local/Programs/Python/Python313/python.exe C:/Users/Cory/AppData/Local/Temp/claude/s/579959371256/scratchpad/unmark.py library library-and-research-skills-kindergarten 999 10,11,12
      [ -f $d/WAITING ] && mv $d/WAITING $d/WAITING.bak-$(date +%Y%m%d-%H%M%S) && echo "library WAITING moved aside"
    fi
    case $l in math|science|social-studies|ela) ;; *)
      if ! $P -X utf8 /s/CurioClass/_scratch/sd-lanes/day-hold.py next $l > /dev/null; then echo "$(date +%H:%M:%S) $l: next is a day-layer step; stays stopped (day hold)"; continue; fi ;;
    esac
    powershell -NoProfile -ExecutionPolicy Bypass -File S:/CurioClass/_scratch/sd-lanes/start-lanes.ps1 -Lanes $l
    sleep 60
  done
  left="$next"
  [ -n "$left" ] && sleep 20
done
echo "$(date +%H:%M:%S) done"
