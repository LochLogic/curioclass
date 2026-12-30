# in a paused lane worktree. before: note each written section's plan hashes. after: a section whose plan the merge changed takes the merged text as its baseline
import sys,json,glob;sys.path.insert(0,'scripts');import codex_lane as C
from pathlib import Path
note=Path('build/lanes/hand-before.json'); now={}
for f in glob.glob('build/lanes/*/day-plans.json'):
    for k in json.loads(Path(f).read_text(encoding='utf-8')): now[k]=C.plan_hashes(*k.split('|'))
if sys.argv[1]=='before': note.write_text(json.dumps(now),encoding='utf-8'); print(len(now),'sections noted'); sys.exit()
was=json.loads(note.read_text(encoding='utf-8'))
for f in glob.glob('build/lanes/*/day-plans.json'):
    p=Path(f);d=json.loads(p.read_text(encoding='utf-8'));r=p.with_name('read-fixes.json');rf=json.loads(r.read_text(encoding='utf-8')) if r.exists() else {}
    for k in d:
        if now.get(k)==was.get(k): continue
        s=C.node_state(C.section_nodes(*k.split('|'))[0])   # a pending fix goes only when Claude holds the section
        print('accepted',k,s,'pending fix removed' if s=='green' and rf.pop(k,None) else 'pending fix kept' if k in rf else ''); d[k]=dict(now[k],at=C.now())
    p.write_text(json.dumps(d,indent=1,sort_keys=True),encoding='utf-8'); r.write_text(json.dumps(rf,indent=1,sort_keys=True),encoding='utf-8')
