# closep.sh sign <course> <slug> "<text>" | regreen <course> : close.sh's slow parts, no commits, safe to run side by side
export PYTHONUTF8=1; cd /s/CurioClass/_work/claude; M=$1; C=$2; S=$3; T=$4
read -r U SE D <<<$(python - <<P
import csv
d=list(csv.DictReader(open('data/plans/$C/days.csv',encoding='utf-8-sig')))
u=list(dict.fromkeys(r['stretch'] for r in d if r['stretch'].isdigit())); s=list(dict.fromkeys(r['unit'] for r in d if '.' in r['unit']))
print(','.join('unit:$C:'+x for x in u),','.join('section:$C:'+x for x in s),','.join('day:$C:'+r['day'] for r in d))
P
)
[ -n "$D" ] || { echo NODAYS; exit 1; }
if [ $M = sign ]; then
for g in "unit $U" "sec $SE" "day $D"; do set -- $g; python _scratch/signlayer.py $S-$1 "$T" ${2//,/ } | grep -v "green already"; done
else for d in ${D//,/ }; do python scripts/chain.py regreen $d 2>&1 | tail -1 | grep -v "version line only"; done; fi
python /s/CurioClass/_scratch/states.py $C; echo $M-DONE $C
