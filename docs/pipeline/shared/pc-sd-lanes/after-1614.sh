#!/bin/bash
# After PR 1614 merges: sel and social-studies pull main, their wait keys are deleted (not marked done), lanes restart.
cd /s/CurioClass/_work/lanes
until [ "$(gh pr view 1614 --repo LochLogic/curioclass --json state -q .state)" = MERGED ]; do sleep 60; done
echo "$(date +%T) 1614 merged"
B=/s/CurioClass/_scratch/launch-bak-20261214/after-1614-20261215; mkdir -p $B
for L in sel social-studies; do
  cd sd-$L
  for id in $(powershell -NoProfile -c "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | ? CommandLine -match 'run $L\s*\$' | % { \$_.ProcessId; \$_.ParentProcessId }"); do powershell -NoProfile -c "Stop-Process -Id $(echo $id | tr -d '\r') -Force -ErrorAction SilentlyContinue"; done
  powershell -NoProfile -c "Stop-ScheduledTask CurioSD-$L"
  git fetch -q origin main
  if git merge -q --no-edit origin/main >/dev/null 2>&1; then
    git push -q origin lane/$L 2>/dev/null
    k=$(grep -m1 '^key:' build/lanes/$L/WAITING | cut -c6-); mv build/lanes/$L/WAITING $B/WAITING-$L
    grep -qx "$k" build/lanes/$L/done.txt && echo "WARNING $k is in done.txt"
    powershell -NoProfile -c "Start-ScheduledTask CurioSD-$L"; echo "$(date +%T) $L merged $(git rev-parse --short HEAD), key $k deleted, restarted"
  else git merge --abort; echo "$(date +%T) $L CONFLICT; left stopped"; fi
  cd ..
done
sleep 600
for L in sel social-studies; do echo "$L: $(awk '$1"T"$2>="'"$(date +%Y-%m-%d)"'T00"' sd-$L/build/lanes/$L/run.log | tail -4 | cut -c12-170)"; done
