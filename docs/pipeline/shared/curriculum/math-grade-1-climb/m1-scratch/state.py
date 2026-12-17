import sys; sys.path.insert(0,'/home/user/curioclass/scripts')
import stamp, csv
c='math-grade-1'
secs=sorted({r['unit'] for r in csv.DictReader(open('data/plans/math-grade-1/days.csv')) if r['unit']})
bad=[]
for s in secs:
    st=stamp.state('section:%s:%s'%(c,s))
    if st!='held': bad.append('section %s %s'%(s,st))
for d in range(1,161):
    st=stamp.state('day:%s:%d'%(c,d))
    if st!='held': bad.append('day %d %s'%(d,st))
from collections import defaultdict
print('\n'.join(b for b in bad if not b.endswith(' none') and 'missing' not in b) or 'all read nodes held')
print(len(bad),'not held')
