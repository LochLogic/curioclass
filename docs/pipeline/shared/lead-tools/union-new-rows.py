# during a merge: settle conflicts in plan csv tables row by row (3-way, by row id). A row both sides changed differently stops it (exit 1, merge left open).
# Files without a unique first column (wrongs.csv, defects.csv, handbacks.csv): rows are whole lines; only pure additions/removals are joined.
import subprocess,sys,csv,io
def git(*a,t=True):
    r=subprocess.run(['git',*a],capture_output=True); return r.stdout.decode('utf-8') if t else r
fs=[f for f in git('diff','--name-only','--diff-filter=U').split('\n') if f]
if not fs or any(not(f.startswith('data/plans/') and f.endswith('.csv')) for f in fs): sys.exit(1)
def rows(s):
    out=[];buf='';q=0
    for l in s.splitlines(True):
        buf+=l;q+=l.count('"')
        if q%2==0: out.append(buf);buf='';q=0
    return out+([buf] if buf else [])
n=lambda r:None if r is None else r.replace('\r\n','\n').rstrip('\n')
done={}
for f in fs:
    b,o,t=[rows(git('show',f':{i}:{f}')) for i in (1,2,3)]
    key=lambda r:next(csv.reader(io.StringIO(r)),[''])[0]
    uniq=all(len({key(r) for r in x})==len(x) for x in (b,o,t))
    k=key if uniq else n
    B,O,T=[{k(r):r for r in x} for x in (b,o,t)]
    if not uniq and any(len(m)!=len(x) for m,x in ((B,b),(O,o),(T,t))): print('repeated rows, stop',f); sys.exit(1)
    take={}
    for i in {**O,**T}:
        x,y,z=n(B.get(i)),n(O.get(i)),n(T.get(i))
        if y==z or z==x: take[i]=O.get(i)
        elif y==x: take[i]=T.get(i)
        else: print('both changed',f,i); sys.exit(1)
    out=[take[k(r)] for r in o if take.get(k(r)) is not None]
    have={k(r) for r in o}; prev=None
    order=[k(r) for r in out]
    for r in t:                       # new rows go after the row they follow on their own side
        i=k(r)
        if i not in have and take.get(i) is not None:
            p=order.index(prev)+1 if prev in order else len(order); order.insert(p,i); out.insert(p,r)
        prev=i
    nl='\r\n' if '\r\n' in o[0] else '\n'
    done[f]=''.join(n(r).replace('\n',nl)+nl for r in out)
    print('settled row by row',f,len(b),len(o),len(t),'->',len(out))
for f,s in done.items():
    open(f,'w',encoding='utf-8',newline='').write(s); git('add','--',f)
r=subprocess.run(['git','commit','--no-edit','-q']); sys.exit(r.returncode)
