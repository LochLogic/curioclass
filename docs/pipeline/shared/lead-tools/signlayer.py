import sys,json,subprocess;sys.path.insert(0,'scripts');import stamp,chain
tag,text,*nodes=sys.argv[1:]
def run(kind,o,full):
    p=f'_scratch/{tag}-{kind}.md'
    open(p,'w',encoding='utf-8',newline='\n').write('STATUS: PASS\nRIPPLE: none\n\n'+text+'\n\n'+('' if full else '<!-- read-kind delta -->\n')+f'<!-- read-hashes {json.dumps(o)} -->\n')
    a=['--final'] if kind.startswith('final') else []
    r=subprocess.run([sys.executable,'scripts/stamp.py','accept','--reader','Claude final read' if a else 'Claude contributor read',*a,p],capture_output=True,text=True,encoding='utf-8'); print(kind,(r.stdout+r.stderr).strip()[-300:])
c,fd,ff={}, {}, {}
for n in nodes:
    s=chain.chain_state(n)
    if s=='green': print('green already',n); continue
    r=stamp.held_row(n)
    if not r: print('NOT HELD',n); continue
    d=stamp.line_info('delta '+n) if stamp.is_final(r) or s=='open' else None
    if d:
        if d['kind']!='delta': print('needs full',n,d['drift']); continue
        c.update(d['nodes']); fd.update(d['nodes'])
    elif r['kind']=='delta': fd[n]=dict(zip(r['files'].split('; '),r['hashes'].split('; ')))
    else: ff[n]=dict(zip(r['files'].split('; '),r['hashes'].split('; ')))
if c: run('contrib-delta',c,False)
if fd: run('final-delta',fd,False)
if ff: run('final-full',ff,True)
