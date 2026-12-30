export PYTHONUTF8=1; cd /s/CurioClass/_work/lanes/sd-library || exit 1; G=library-and-research-skills-grade-4; B=${1:-lead/hand-lib5u}
echo lead > build/lanes/library/STOP
for i in $(seq 40); do [ "$(powershell -NoProfile -Command "(Get-ScheduledTask 'CurioSD-library').State" | tr -d '\r')" = Running ] || break; sleep 30; done
[ -n "$(git status --porcelain --untracked-files=no)" ] && { echo DIRTY; git status --short | head; exit 1; }
git merge --no-commit $B 2>&1 | grep CONFLICT
for p in courses/$G data/plans/$G docs/courses/$G; do git checkout -q $B -- $p; done
u=$(git diff --name-only --diff-filter=U); [ -n "$u" ] && { echo "STILL: $u"; git merge --abort; exit 1; }
python scripts/rows.py check | tail -1
git -c core.safecrlf=false commit -qm "Lead: signed library 4 and the signed library 5 unit plans" ; git log --oneline -1
python /s/CurioClass/_scratch/lane-accept.py $G 1.1 2.1 3.1 4.1
[ -f build/lanes/library/WAITING ] && { cat build/lanes/library/WAITING | cut -c1-200; mv build/lanes/library/WAITING build/lanes/library/WAITING.done-1228; }
git push -q origin HEAD:refs/heads/lane/library; rm -f build/lanes/library/STOP
powershell -NoProfile -Command "Start-ScheduledTask 'CurioSD-library'"; sleep 60; tail -n 3 build/lanes/library/run.log
