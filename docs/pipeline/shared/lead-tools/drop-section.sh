# drop-section.sh <lane> <subject> <course> : last 2% of the pool. Runs one stopped lane with the soft stop off until its section
# gets its last fix or passes, or the pool is empty. Leaves the lane stopped.
L=$1; S=$2; C=$3; B=/s/CurioClass/_work/lanes/sd-$L/build/lanes/$S; LOG=$B/run.log
st(){ powershell -NoProfile -Command "(Get-ScheduledTask 'CurioSD-$L').State" | tr -d '\r'; }
touch $B/STOP; for i in $(seq 420); do [ "$(st)" = Ready ] && break; sleep 5; done; [ "$(st)" = Ready ] || { echo "$L did not stop"; exit 1; }
sleep 45; rm -f $B/STOP; N=$(wc -l < $LOG); echo "$(date +%H:%M) $L starts, soft stop off"
( MSYS_NO_PATHCONV=1 cmd.exe /c "S:\\CurioClass\\_scratch\\sd-lanes\\run-sd-last-drop-split.cmd $L $S $C" ) & P=$!
sleep 20
while kill -0 $P 2>/dev/null; do
  tail -n +$((N+1)) $LOG | grep -qE "get the last Codex fix|gets the last Codex fix|clean after|changed no file|last fix made|WAITING for the lead|usage limit|limit reached|has 0\.0% left" && touch $B/STOP
  sleep 30; done
wait $P; rm -f $B/STOP; echo "$(date +%H:%M) $L ended"; tail -n +$((N+1)) $LOG | cut -c1-190 | tail -14; tail -1 /s/CurioClass/_scratch/push-pool.csv
