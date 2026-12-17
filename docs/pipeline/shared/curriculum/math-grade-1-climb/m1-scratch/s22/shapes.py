import re,sys
for f in sys.argv[1:]:
    t=open(f).read()
    print('==',f)
    for svg in re.findall(r'<svg.*?</svg>',t,re.S):
        # split by rect containers
        parts=re.split(r'(<rect [^>]*/>)',svg)
        for p in parts:
            if p.startswith('<rect'):
                print('  RECT',re.search(r'x="(\d+)" y="(\d+)"',p).groups()); continue
            gs=re.findall(r'<g transform="translate\(([\d.]+),([\d.]+)\)[^"]*">(.*?)</g>',p)
            kinds={}
            for x,y,inner in gs:
                k=re.sub(r'\d+(\.\d+)?','#',inner)[:60]
                kinds.setdefault(k,[]).append((x,y))
            for k,v in kinds.items(): print('    ',len(v),k, v[:3])
