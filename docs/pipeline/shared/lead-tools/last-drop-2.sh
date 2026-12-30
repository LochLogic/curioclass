# last-drop-2.sh <lane>:<subject>[:<course>] ... : like last-drop.sh, any split lane by course; refuses to start while the old runner is alive
for x in "$@"; do IFS=: read L S C <<< "$x"; W=/s/CurioClass/_work/lanes/sd-$L; B=$W/build/lanes/$S; LOG=$B/run.log
  N0=$(wc -l < $LOG); touch $B/STOP; ok=; for i in $(seq 420); do [ "$(powershell -NoProfile -Command "(Get-ScheduledTask 'CurioSD-$L').State" | tr -d '\r')" = Ready ] && { ok=1; break; }; sleep 5; done
  [ -z "$ok" ] && { echo "$L did not stop in 35 min; skipped"; rm -f $B/STOP; continue; }
  sleep 6; rm -f $B/STOP; N=$(wc -l < $LOG); U=$(wc -l < $B/usage.csv)
  ( if [ -n "$C" ]; then A="S:\\CurioClass\\_scratch\\sd-lanes\\run-sd-last-drop-split.cmd $L $S $C"; else A="S:\\CurioClass\\_scratch\\sd-lanes\\run-sd-last-drop.cmd $L"; fi; MSYS_NO_PATHCONV=1 cmd.exe /c "$A" ) & P=$!
  sleep 150; touch $B/STOP
  wait $P; rm -f $B/STOP; echo "$(date +%H:%M) $L:"; tail -n +$((N+1)) $LOG | cut -c1-200; tail -n +$((U+1)) $B/usage.csv | cut -d, -f3-7,16-18
  powershell -NoProfile -Command "Start-ScheduledTask 'CurioSD-$L'"
  tail -n +$((U+1)) $B/usage.csv | grep -q ",limit," && { echo "limit reached, stopping"; break; } || true
done; echo ALL-DONE
