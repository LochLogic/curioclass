import csv,sys,re,glob
ids=set()
for f in glob.glob('/home/user/curioclass/courses/math-grade-1/u02-2/*.md'):
    ids|=set(re.findall(r'\[\[(s02-[A-Za-z0-9]+)\]\]',open(f).read()))
rows=list(csv.DictReader(open('/home/user/curioclass/data/plans/math-grade-1/items.csv',encoding='utf-8')))
for r in rows:
    if r['item_id'] in ids and not r['item_id'].startswith(('s02-X','s02-S')):
        print('##',r['item_id'],r['day'],r['check'],r['code'],r['part'],'| stem:',r['stem'],'| ans:',r['answer'],'| comp:',r['compute'],r['value'],'| path:',r['path'],'| fig:',r['figure'],'| steps:',r['steps'],'| samples:',r['samples'])
