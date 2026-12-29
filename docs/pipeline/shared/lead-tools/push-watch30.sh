# Wakes the lead every 30 minutes with the pace and PC load, or within 4 minutes when a lane sticks. Trouble already named in push-known.txt does not wake it again.
P="python -X utf8 /s/CurioClass/_scratch/push-status.py"; K=/s/CurioClass/_scratch/push-known.txt; touch $K; S=$(date +%s)
trouble(){ $P --alert 2>&1 | grep -E "^(WAITING|QUIET|ENDED|Traceback)" | cut -d: -f1 | sed 's/ [0-9]* min$//' | grep -vxFf $K; }
while [ $(( $(date +%s)-S )) -lt 1740 ]; do sleep 180; [ -n "$(trouble)" ] && { sleep 45; [ -n "$(trouble)" ] && break; }; done
$P --alert | cut -d: -f1 | sed 's/ [0-9]* min$//' | grep -E "^(WAITING|QUIET|ENDED)" > $K
$P; tail -30 /s/CurioClass/_scratch/push-pool.csv | awk -F, 'NR%6==1'; powershell -NoProfile -ExecutionPolicy Bypass -File 'S:\CurioClass\_scratch\push-load.ps1'
python - <<'P'
import subprocess,time
r=subprocess.run(['git','-C','S:/CurioClass/_work/batch','for-each-ref','--sort=-committerdate','--count=1','--format=%(committerdate:unix) %(refname:short)','refs/remotes/origin/lead/batch-*'],capture_output=True,text=True).stdout.split()
if r: h=(time.time()-int(r[0]))/3600; print('last lane batch %s, %.1f h ago%s'%(r[1],h,': BATCH DUE' if h>=2.75 else ''))
P
