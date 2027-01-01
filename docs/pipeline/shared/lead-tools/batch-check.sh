# batch-check.sh : every pre-push check on the current batch worktree, in parallel groups; prints only what matters
export PYTHONUTF8=1; cd /s/CurioClass/_work/batch; O=/s/CurioClass/_scratch/bc; mkdir -p $O; find $O -maxdepth 1 -type f -delete
git diff --name-only origin/main...HEAD > $O/paths.txt
( python scripts/rows.py check | tail -1; python scripts/homes.py check 2>&1 | tail -1 ) > $O/a-rows.txt 2>&1 &
( for s in kit gate chain stamp codex_lane lane_batch day_skeleton lesson; do echo "$s: $(python scripts/$s.py --self-test 2>&1 | tail -1 | cut -c1-120)"; done; f=$(ls scripts/test_keygate.py tests/test_keygate.py 2>/dev/null | head -1); [ -n "$f" ] && python $f 2>&1 | tail -1 ) > $O/b-self.txt 2>&1 &
python - > $O/c-lock.txt 2>&1 <<'P' &
import sys;sys.path.insert(0,'scripts');import chain;from pathlib import Path
import subprocess,tarfile,io,tempfile
BASE=Path(tempfile.mkdtemp(prefix='lockbase-'))   # the published data rows: without them a changed csv row looks unchanged (PR 2286, 2026-12-30)
tarfile.open(fileobj=io.BytesIO(subprocess.run(['git','archive','--format=tar','origin/main','data/plans','data/progressions'],capture_output=True,check=True).stdout)).extractall(BASE,filter="data")
c={}
for p in open('S:/CurioClass/_scratch/bc/paths.txt').read().split():
    for n in chain.nodes_of_path(p,BASE):
        s=next((a for a in reversed(chain.ancestors(n)) if not chain.green(a)),None)
        if s: c.setdefault(s,[]).append(p)
print('LOCK',{k:v[:3] for k,v in c.items()} or 'clear')
P
git diff origin/main...HEAD | grep '^+' | grep -nEf /s/CurioClass/_work/private/private-words.txt | cut -c1-200 > $O/d-privacy.txt &
python -X utf8 /s/CurioClass/_scratch/lesson-near.py > $O/f-near.txt 2>&1 &
wait
CS=$(grep -oE '^(courses|docs/courses|data/plans)/[a-z0-9-]+/' $O/paths.txt | cut -d/ -f2- | sed 's#^courses/##;s#/$##' | sort -u | while read c; do [ -f data/plans/$c/days.csv ] && echo $c; done | sort -u)
one(){ c=$1; O=$2; python scripts/unitplan.py check $c 2>&1 | grep -E '^ *FAIL' | cut -c1-220 | sed "s/^/$c unitplan: /"; python scripts/plan.py check $c 2>&1 | grep -E 'FAIL' | cut -c1-220 | sed "s/^/$c plan: /"; python scripts/kit21.py check $c 2>&1 | grep -E 'FAIL|[1-9][0-9]* failure' | cut -c1-220 | sed "s/^/$c kit21: /"
 D=$( (grep -oE "courses/$c/u[^/]+/d[0-9]+\.md" $O/paths.txt | grep -oE '[0-9]+\.md' | sed 's/\.md//;s/^0*//'; python /s/CurioClass/_scratch/item-days.py $c) | tr -d '\r' | sort -nu); [ -z "$D" ] && return; a=;b=; for d in $D; do if [ -n "$b" ] && [ $d = $((b+1)) ]; then b=$d; else [ -n "$a" ] && echo "$a $b"; a=$d; b=$d; fi; done > $O/r-$c; echo "$a $b" >> $O/r-$c
 while read x y; do python scripts/lesson_course.py $c $x $y > $O/l-$c-$x.txt 2>&1; grep FAIL $O/l-$c-$x.txt | cut -c1-240 | sed "s/^/$c lesson: /"; echo "$c days $x-$y: $(tail -1 $O/l-$c-$x.txt)"; done < $O/r-$c
 F=$(for d in $D; do ls courses/$c/u*/d$(printf %03d $d).md 2>/dev/null; done); [ -n "$F" ] && python scripts/lesson.py check $F 2>/dev/null | grep FAIL | cut -c1-240 | sed "s/^/$c page: /"; }
export -f one; echo "$CS" | xargs -P 4 -I{} bash -c 'one {} '$O > $O/e-courses.txt 2>&1
for f in a-rows b-self c-lock d-privacy f-near e-courses; do echo "== $f"; cat $O/$f.txt | head -60; done; # the records report the gate runs (5 new failures cost a 48-minute gate run on 2026-12-29)
python -X utf8 scripts/index.py build > /dev/null 2>&1; python -X utf8 scripts/index.py --reports 2>/dev/null | grep -E "status: [0-9]+ new|^ *FAIL" | grep -v "FAIL orphans" | cut -c1-220 | head -60   # every FAIL, not only status: 40 unresolved codes cost a gate run on 2026-12-31
echo CHECKS-DONE
