import re,sys
for fn in sys.argv[1:]:
    for ln,line in enumerate(open(fn,encoding='utf8'),1):
        for svg in re.findall(r'<svg.*?</svg>',line):
            rects=[(float(m.group(1)),float(m.group(2))) for m in re.finditer(r'<rect x="([\d.]+)" y="[\d.]+" width="([\d.]+)" height="[\d.]+" rx',svg)]
            rects=[r for r in rects if r[1]>40]
            texts=re.findall(r'<text[^>]*>([^<]*)</text>',svg)
            gs=re.findall(r'<g transform="translate\(([\d.]+),([\d.]+)\)[^"]*">(.*?)</g>',svg)
            out=[]
            for x0,w in rects or [(0,9999)]:
                inside=[g for g in gs if x0<=float(g[0])<x0+w]
                kinds={}
                for g in inside:
                    k=re.sub(r'\d','',g[2])[:40]
                    kinds[k]=kinds.get(k,0)+1
                out.append((x0,len(inside),list(kinds.values())))
            loose=[g for g in gs if not any(x0<=float(g[0])<x0+w for x0,w in rects)]
            print(fn,ln,texts,out,'loose',len(loose))
