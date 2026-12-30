# lane-fill.sh <lane> <course> <job num> <source id,source id>: let a lane write days it skipped because a source page needed a browser check.
# Waits for the lane's job to end, marks those source rows checked, takes the DAY job off done.txt, limits the course to its missing days, restarts.
export PYTHONUTF8=1; L=$1; C=$2; N=$3; IDS=$4; T=CurioSD-$L; cd /s/CurioClass/_work/lanes/sd-$L || exit 1
state(){ powershell -NoProfile -Command "(Get-ScheduledTask '$T').State" | tr -d '\r'; }
B=$(ls -d build/lanes/*/ | while read d; do grep -q "^$C:$N\$" $d/done.txt 2>/dev/null && echo $d; done | head -1); [ -z "$B" ] && { echo "$C:$N not in done.txt"; exit 1; }
echo "Lead: fill days" > $B/STOP; S=$(date +%s)
while [ "$(state)" = Running ]; do [ $(( $(date +%s)-S )) -gt 5400 ] && { rm -f $B/STOP; echo TIMEOUT; exit 1; }; sleep 45; done
[ -n "$HOOK" ] && { python "$HOOK" || { rm -f $B/STOP; powershell -NoProfile -Command "Start-ScheduledTask '$T'"; echo HOOK FAILED; exit 1; }; }
python - "$C" "$N" "$IDS" "$B" <<'P' || { rm -f $B/STOP; powershell -NoProfile -Command "Start-ScheduledTask '$T'"; echo FAILED; exit 1; }
import sys,re,pathlib,time
sys.path.insert(0,'scripts'); import codex_lane as K
c,n,ids,b=sys.argv[1:]; p=pathlib.Path('data/plans')/c/'sources.csv'; raw=p.read_bytes().decode('utf-8'); lines=raw.split('\n'); hit=0
for i in ids.split(','):
    if not i: continue
    k=[j for j,l in enumerate(lines) if l.startswith(i+',')]
    assert len(k)==1 and lines[k[0]].count(',browser check,')==1,(i,k)
    lines[k[0]]=lines[k[0]].replace(',browser check,',',checked: 2026-12-29,'); hit+=1
p.write_bytes('\n'.join(lines).encode('utf-8'))
d=pathlib.Path(b)/'done.txt'; t=d.read_bytes().decode('utf-8'); (d.parent/('done.txt.bak-'+time.strftime('%Y%m%d-%H%M%S'))).write_bytes(t.encode('utf-8'))
d.write_bytes(''.join(l for l in t.splitlines(True) if l.strip()!='%s:%s'%(c,n)).encode('utf-8'))
m=sorted(K.missing_days(c)); (pathlib.Path(b)/(c+'.fill')).write_text(' '.join(map(str,m)),encoding='utf-8')
print(hit,'source rows checked; missing days',m[:12],'of',len(m))
P
git add data/plans/$C; git diff --cached --quiet || git commit -q -m "$C: ${WHY:-source pages opened in a browser, so the skipped days can be written}

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
python scripts/rows.py check | tail -1; git push -q origin HEAD:refs/heads/lane/$L && echo pushed
rm -f $B/STOP; powershell -NoProfile -Command "Start-ScheduledTask '$T'"; sleep 4; echo "$L $(state)"
