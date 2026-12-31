# lesson_course.py over every changed day and the day before it, against origin/main; prints FAIL lines. Run in the batch worktree.
import subprocess,re,collections
from concurrent.futures import ThreadPoolExecutor
f=subprocess.run(['git','diff','--name-only','origin/main...HEAD','--','courses'],capture_output=True,text=True).stdout.split()
D=collections.defaultdict(set)
import glob,os
for p in f:
    m=re.match(r'courses/([^/]+)/(u[^/]+)/(.*)',p)
    if not m: continue
    c,u,n=m.groups(); k=re.match(r'd(\d+)\.md',n)
    ds=[int(k[1])] if k else [int(os.path.basename(x)[1:4]) for x in glob.glob(f'courses/{c}/{u}/d[0-9][0-9][0-9].md')]
    for d in ds: D[c]|={d,d-1}
J=[]
for c,s in D.items():
    s=sorted(x for x in s if glob.glob(f'courses/{c}/u*/d{x:03d}.md')); a=None
    for x in s:
        if a is None: a=b=x
        elif x==b+1 and x-a<12: b=x
        else: J.append((c,a,b)); a=b=x
    if a is not None: J.append((c,a,b))
def go(j):
    r=subprocess.run(['python','-X','utf8','scripts/lesson_course.py',j[0],str(j[1]),str(j[2])],capture_output=True,text=True,encoding='utf-8',errors='replace')
    return j,[l for l in r.stdout.splitlines() if l.startswith('  FAIL')],r.returncode,r.stderr[-200:]
with ThreadPoolExecutor(5) as e: R=list(e.map(go,J))
seen=set()
for j,l,c,err in R:
    if c not in (0,1) or (c and not l): print('ODD',j,c,err)
    for x in l:
        if x not in seen: seen.add(x); print(x[:300])
print(len(J),'runs',len(seen),'FAIL')
