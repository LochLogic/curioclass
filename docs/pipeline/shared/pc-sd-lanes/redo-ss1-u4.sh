#!/bin/bash
# retro-social-studies-1: un-mark u4 done and soft-restart so u4 runs (coordinator, 2026-12-15).
cd /s/CurioClass/_work/lanes/retro-social-studies-1 || exit 1
L=build/lanes/retro-social-studies-1
alive() { powershell -NoProfile -c "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | ? CommandLine -match 'run retro-social-studies-1\s*\$' | % ProcessId" | grep -q .; }
until ! alive; do sleep 30; done
echo "$(date +%T) lane ended: $(tail -1 $L/run.log | cut -c12-120)"
B=/s/CurioClass/_scratch/launch-bak-20261214/ss1-u4-redo-20261215; mkdir -p $B
cp $L/done.txt $B/done.txt; [ -e $L/WAITING ] && mv $L/WAITING $B/WAITING-stale-0147
grep -vx 'social-studies-grade-1:retro-u4' $B/done.txt > $L/done.txt
echo "done.txt now: $(tr '\n' ' ' < $L/done.txt)"
git fetch -q origin main
if git merge -q --no-edit origin/main >/dev/null 2>&1; then git push -q origin lane/retro-social-studies-1 2>/dev/null; echo "$(date +%T) merged main $(git rev-parse --short HEAD)"
else git merge --abort; echo "$(date +%T) CONFLICT merging main; aborted; lane left stopped"; exit 1; fi
rm -f build/lanes/STOP; powershell -NoProfile -c "Start-ScheduledTask CurioSD-retro-social-studies-1"; echo "$(date +%T) restarted"
n0=$(wc -l < $L/usage.csv)
until tail -n +$((n0+1)) $L/usage.csv | grep -q ',social-studies-grade-1,r04,'; do
  tail -1 $L/run.log | grep -q WAITING && { echo "$(date +%T) WAITING: $(tail -1 $L/run.log | cut -c12-200)"; exit 1; }
  sleep 60; done
sleep 60; git fetch -q origin lane/retro-social-studies-1
echo "$(date +%T) usage: $(tail -n +$((n0+1)) $L/usage.csv | grep ',r04,' | cut -d, -f1-7)"
echo "commit: $(git log -8 --format='%h %s' | grep -m1 'u4')"
echo "origin $(git rev-parse --short origin/lane/retro-social-studies-1) local $(git rev-parse --short HEAD)"
tail -3 $L/run.log | cut -c12-160
