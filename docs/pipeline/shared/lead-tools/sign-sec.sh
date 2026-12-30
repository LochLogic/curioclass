# sign-sec.sh <course> <section N.M> <read branch> <slug> "<text>" <first day> <last day> : merge a passed read into _work/claude and sign unit, section, days
export PYTHONUTF8=1
C=$1; S=$2; B=$3; G=$4; T=$5; U=${S%.*}
cd /s/CurioClass/_work/claude || exit 1
git merge -q --no-edit $B || { echo MERGE CONFLICT; git diff --name-only --diff-filter=U; exit 1; }
python _scratch/signlayer.py $G-unit "$T" unit:$C:$U 2>&1 | tail -n 3
python _scratch/signlayer.py $G-sec "$T" section:$C:$S 2>&1 | tail -n 3
python _scratch/signlayer.py $G-days "$T" $(for d in $(seq $6 $7); do echo day:$C:$d; done) 2>&1 | tail -n 4
python /s/CurioClass/_scratch/st.py $C unit:$C:$U section:$C:$S $(seq $6 $7)
git add data/plans/stamps.d docs/reviews
git commit -qm "$C $S: final signatures for the unit, the section and days $6 to $7

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git branch -f lead/hand-$G HEAD; git log --oneline -1 | cat
