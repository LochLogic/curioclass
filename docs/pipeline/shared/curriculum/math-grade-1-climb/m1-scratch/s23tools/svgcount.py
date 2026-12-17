import re,sys
from collections import Counter
t=open(sys.argv[1],encoding='utf-8').read()
for svg in re.findall(r'<svg.*?</svg>',t,re.S):
    print('LABEL',re.search(r'aria-label="([^"]*)"',svg).group(1))
    seq=[]
    for m in re.finditer(r'<text[^>]*>([^<]*)</text>|<g transform="translate\(([\d.]+),([\d.]+)\)[^"]*">(.*?)</g>',svg):
        if m.group(1) is not None: seq.append(('T',m.group(1)))
        else: seq.append(('G',m.group(4)[:25]))
    # compress runs
    out=[];prev=None;n=0
    for s in seq:
        if s==prev: n+=1
        else:
            if prev: out.append(f"{prev[1]!r}x{n}" if prev[0]=='G' else f"TEXT:{prev[1]}")
            prev=s;n=1
    if prev: out.append(f"{prev[1]!r}x{n}" if prev[0]=='G' else f"TEXT:{prev[1]}")
    print('  ',' | '.join(out))
    links=len(re.findall(r'<path d="M[\d.]+ [\d.]+ L[\d.]+ [\d.]+"/>',re.sub(r'<g transform=.*?</g>','',svg)))
    if links: print('   line paths outside groups:',links)
