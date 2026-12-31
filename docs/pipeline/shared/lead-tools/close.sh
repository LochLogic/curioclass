# close.sh <course> <slug> "<sign text>" <days sampled> <serious a day> "<pass note>"
export PYTHONUTF8=1; cd /s/CurioClass/_work/claude; C=$1; S=$2; T=$3
read -r U SE D <<<$(python - <<P
import csv
d=list(csv.DictReader(open('data/plans/$C/days.csv',encoding='utf-8-sig')))
u=list(dict.fromkeys(r['stretch'] for r in d if r['stretch'].isdigit())); s=list(dict.fromkeys(r['unit'] for r in d if '.' in r['unit']))
print(','.join('unit:$C:'+x for x in u),','.join('section:$C:'+x for x in s),','.join('day:$C:'+r['day'] for r in d))
P
)
[ -n "$D" ] || { echo NODAYS; exit 1; }
python _scratch/signlayer.py $S-unit "$T" ${U//,/ } | grep -v "green already"
python _scratch/signlayer.py $S-sec "$T" ${SE//,/ } | grep -v "green already"
python _scratch/signlayer.py $S-day "$T" ${D//,/ } | grep -v "green already"
git add data docs/reviews 2>/dev/null; git -c core.safecrlf=false commit -qm "$C: final reads signed

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" 2>/dev/null
python scripts/pass_marks.py add $C 2026-12-30 $4 $5 0 "" "$6"
python scripts/gate.py --course $C --record 2>&1 | tail -4
python scripts/spacing.py $C 2>&1 | tail -3
python scripts/day_version.py $C grade-read 2026-12-30 | tail -2
for d in ${D//,/ }; do python scripts/chain.py regreen $d 2>&1 | tail -1 | grep -v "version line only"; done
git add data courses docs 2>/dev/null; git -c core.safecrlf=false commit -qm "$C: grade close passed and recorded

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" 2>/dev/null
python /s/CurioClass/_scratch/states.py $C; echo CLOSE-DONE $C
