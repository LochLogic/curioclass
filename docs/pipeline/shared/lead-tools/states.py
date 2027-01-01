import sys,csv,collections; sys.path.insert(0,'scripts')
import chain
for C in sys.argv[1:]:
    d=list(csv.DictReader(open(f'data/plans/{C}/days.csv',encoding='utf-8-sig')))
    st=[];se=[]
    for r in d:
        if r['stretch'].isdigit() and r['stretch'] not in st: st.append(r['stretch'])
        if '.' in r['unit'] and r['unit'] not in se: se.append(r['unit'])
    nodes=[f'frame:{C}',f'ss:{C}']+[f'unit:{C}:{i}' for i in st]+[f'section:{C}:{x}' for x in se]+[f"day:{C}:{r['day']}" for r in d]
    c=collections.defaultdict(list)
    for n in nodes:
        try: c[chain.chain_state(n)].append(n.replace(f':{C}',''))
        except BaseException as e: c['ERR '+str(e)[:60]].append(n)
    print('##',C)
    for k,v in c.items(): print(' ',k,len(v),'' if k=='green' else ' '.join(v))
