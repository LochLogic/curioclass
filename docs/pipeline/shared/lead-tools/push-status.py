"""One line per lane, the pool and its pace. Read-only. `--alert` prints only trouble."""
import csv,glob,os,re,sys,time,datetime as dt
from pathlib import Path
B=Path('S:/CurioClass/_work/lanes'); now=dt.datetime.now(); alert='--alert' in sys.argv
since=dt.datetime(2026,12,28,16,45); kinds={}; bad=[]; out=[]; n1=0
for wt in sorted(B.glob('sd-*')):
    for lg in wt.glob('build/lanes/*/run.log'):
        L=lg.read_text(encoding='utf-8',errors='replace').splitlines()
        if not L or L[-1][:16]<'2026-12-25 18:40' or not L[-1].startswith('202'): continue
        for r in L:
            m=re.match(r'(\S+ \S+) done (\S+) (\S+) (\S+?): (\w+)',r)
            if m and m.group(5)=='ok':
                t=dt.datetime.fromisoformat(m.group(1))
                if t>since: kinds[m.group(4)]=kinds.get(m.group(4),0)+1; n1+=t>now-dt.timedelta(hours=1)
        w=lg.parent/'WAITING'; age=(now-dt.datetime.fromisoformat(L[-1][:19])).total_seconds()/60
        out.append('%-20s %3.0f min  %s'%(wt.name[3:],age,L[-1][11:130]))
        if w.exists(): bad.append('WAITING %s: %s'%(wt.name[3:],' '.join(w.read_text(encoding='utf-8',errors='replace').split())[:260]))
        elif age>75: bad.append('QUIET %s %.0f min: %s'%(wt.name[3:],age,L[-1][11:150]))
        if re.search('lane ends|lane finished|lane done',L[-1]): bad.append('ENDED %s: %s'%(wt.name[3:],L[-1][:150]))
used=None; rs=0   # newest pool only: a reset gives a later resets_at (a minute of jitter is the same pool)
for f in sorted(Path.home().glob('.codex/sessions/202*/*/*/*.jsonl'),key=os.path.getmtime)[-12:]:
    for m in re.finditer(r'"used_percent":([0-9.]+),"window_minutes":10080,"resets_at":(\d+)',f.read_text(encoding='utf-8',errors='replace')):
        u,r=float(m.group(1)),int(m.group(2))
        if r>rs+600: used,rs=u,r
        elif r>rs-600: used=max(used or 0,u)
_dl=now.replace(hour=16,minute=0,second=0); _dl=_dl if now<_dl else _dl+dt.timedelta(days=1); h=(_dl-now).total_seconds()/3600   # Lemay 12-28: use each pool by 4 pm, daily resets to 12-31
hist=B.parent.parent/'_scratch/push-pool.csv'
with open(hist,'a') as f: f.write('%s,%s,%d\n'%(now.isoformat(timespec='seconds'),used,sum(kinds.values())))
print('%s  pool used %s%%; %.1f h to deadline, needs %.1f%%/h; jobs since start %s; last hour %d'%(now.strftime('%H:%M'),used,h,(98-(used or 0))/max(h,.1),kinds,n1))
if not alert: print('\n'.join(out))
print('\n'.join(bad) or 'no lane stuck')
