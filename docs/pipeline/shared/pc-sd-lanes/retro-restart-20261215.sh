#!/bin/bash
# Soft-restart the 4 subject retro lanes after PR 1454 merges; then start retro-science-1 and retro-social-studies-1.
cd /s/CurioClass/_work/lanes
st() { powershell -NoProfile -c "(Get-ScheduledTask CurioSD-retro-$1).State"; }
until [ "$(gh pr view 1454 --repo LochLogic/curioclass --json state -q .state)" = MERGED ]; do sleep 60; done
echo "$(date +%T) 1454 merged"
for s in math ela; do  # lanes idle in a lead wait do not see STOP; end their task (no job is running)
  if tail -1 retro-$s/build/lanes/retro-$s/run.log | grep -q WAITING; then powershell -NoProfile -c "Stop-ScheduledTask CurioSD-retro-$s"; echo "$(date +%T) retro-$s ended from its wait"; fi
done
left="math science social-studies ela"
for i in $(seq 1 240); do
  for s in $left; do
    if [ "$(st $s | tr -d '\r')" != Running ]; then
      (cd retro-$s && git fetch -q origin main && git merge -q --no-edit origin/main && git push -q origin lane/retro-$s; echo "$(date +%T) retro-$s merged main $(git rev-parse --short HEAD) rc=$?")
      rm -f retro-$s/build/lanes/STOP; powershell -NoProfile -c "Start-ScheduledTask CurioSD-retro-$s"; echo "$(date +%T) retro-$s restarted"
      case $s in science|social-studies) powershell -NoProfile -c "Start-ScheduledTask CurioSD-retro-$s-1"; echo "$(date +%T) retro-$s-1 started";; esac
      left=$(echo $left | sed "s/\b$s\b//")
    fi
  done
  [ -z "$(echo $left)" ] && break; sleep 30
done
echo "left: $left"
