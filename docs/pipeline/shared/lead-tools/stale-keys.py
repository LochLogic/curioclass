# lists check items whose blind read no longer matches the question or key (cheap: skips page hashes)
import sys,re,collections
sys.path.insert(0,'scripts'); import keyread as k
for p in sorted((k.ROOT/'data'/'plans').glob('*/item-reads.csv')):
    c=p.parent.name; m={r['item_id']:r for r in k.read_csv(p)}
    out=collections.defaultdict(lambda:[[],[]])
    try: items=k.read_csv(p.parent/'items.csv')
    except Exception: continue
    for r in items:
        x=m.get(r['item_id'])
        if not x: continue
        if x['task']!=k.task_hash(c,r): out[r['stretch']][0].append(r['item_id'])
        elif x['key']!=k.key_hash(r): out[r['stretch']][1].append(r['item_id'])
    for u in sorted(out,key=str):
        print(c,'u'+u,'question:',' '.join(out[u][0]) or '-','| key:',' '.join(out[u][1]) or '-')
