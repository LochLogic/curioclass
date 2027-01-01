# pick-section.sh <lane> : run one stopped lane until its current section gets its last fix (or passes), then stop it. One hand-picked section at a time.
L=$1; W=/s/CurioClass/_work/lanes/sd-$L; LOG=$(ls -t $W/build/lanes/*/run.log | head -1); B=$(dirname $LOG)
st(){ powershell -NoProfile -Command "(Get-ScheduledTask 'CurioSD-$L').State" | tr -d '\r'; }
until [ "$(st)" = Ready ]; do sleep 20; done; rm -f $B/STOP; N=$(wc -l < $LOG); powershell -NoProfile -Command "Start-ScheduledTask 'CurioSD-$L'"; echo "$(date +%H:%M) $L picked"; sleep 15
while [ "$(st)" = Running ]; do
  tail -n +$((N+1)) $LOG | grep -qE "get the last Codex fix|gets the last Codex fix|clean after|changed no file|last fix made|WAITING for the lead" && touch $B/STOP
  python -X utf8 /s/CurioClass/_scratch/push-status.py 2>/dev/null | head -1 | grep -qE "pool used (9[89]|100)" && touch $B/STOP
  sleep 40; done
rm -f $B/STOP; echo "$(date +%H:%M) $L ended"; tail -n +$((N+1)) $LOG | cut -c1-170 | tail -14
