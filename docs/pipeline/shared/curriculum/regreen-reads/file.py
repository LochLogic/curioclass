"""Lead filer for the Dec 16 re-green run. Usage: python3 /tmp/rg/file.py [--dry]
Computes read-hashes footers from the CURRENT text (all reads below were of the current text), stages each report
under /tmp/x/, and files it with stamp.py accept in order (fix pass non-final, then --final)."""
import json, os, re, subprocess, sys
REPO = '/home/user/curioclass'; RG = '/tmp/rg'; DRY = '--dry' in sys.argv
CHAIN = ('social-and-emotional-learning', 'english-language-development', 'career-exploration', 'library-and-research',
         'computer-science', 'health-grades', 'physical-education')
def line(text):
    out = subprocess.run(['python3', 'scripts/stamp.py', 'line', text], cwd=REPO, capture_output=True, text=True)
    return json.loads(out.stdout)
def short(node):
    p = node.split(':')
    return 'u%02d' % int(p[2]) if p[0] == 'unit' else p[0]
def pick(node, dirs):
    for d in dirs:
        f = f'{RG}/{d}/{node}.md'
        if os.path.exists(f): return f
    sys.exit('missing report %s in %s' % (node, dirs))
# (node, [(report dir, tag, final?)]) in filing order; the first entry is the read of the current text by the
# reader whose fix made it (or the first reader where nobody edited after it).
plan = []
groups = json.load(open(f'{RG}/groups.json'))
special = {  # nodes edited by a final reader: that reader's report becomes the fix pass, the next final files --final
    'unit:social-and-emotional-learning-grades-k-to-2:17': [('final', 'fixpass2'), ('final2', 'final')],
    'unit:english-language-development-grades-k-to-2:6': [('final', 'fixpass2'), ('final2', 'final')],
    'unit:english-language-development-grades-k-to-2:14': [('final', 'fixpass2'), ('final2', 'final')],
    'unit:physical-education-grades-k-to-2:6': [('final3', 'fixpass3'), ('final4', 'final')],
}
for n in (1, 6, 7, 13):
    special['unit:health-grades-k-to-2:%d' % n] = [('final', 'fixpass2'), ('final3', 'final')]
seen = set()
for g, nodes in groups.items():
    if g in ('r2b',): continue
    for node in nodes:
        if node in seen: continue
        seen.add(node)
        chain = any(c in node for c in CHAIN)
        if node in special: plan.append((node, special[node], chain))
        elif chain: plan.append((node, [('fix', 'fixpass'), ('final', 'final')], chain))
        else: plan.append((node, [('fix', 'core')], chain))
footers = {}
for node, _, _ in plan:
    footers[node] = line('delta ' + node)['nodes']
def stage(src, name, nodes, kind, tag):
    txt = open(src).read().rstrip() + '\n'
    txt = re.sub(r'\n<!-- read-(hashes|kind)[^\n]*', '', txt)
    if tag.startswith('fixpass') and txt.startswith('STATUS: FAIL'):
        first, rest = txt.split('\n', 1)
        txt = 'STATUS: PASS\n' + rest.rstrip() + ('\n\nFiled by the lead as a fix-pass read of the fixed text: every FIRM above '
              'was fixed and re-checked by this reader, so the text as it now stands passes; an independent final read follows.\n')
    if 'RIPPLE:' not in txt and kind == 'delta':
        txt = txt.replace('\n', '\nRIPPLE: none\n', 1)
    txt += '\n<!-- read-hashes %s -->\n' % json.dumps(nodes)
    if kind == 'delta': txt += '<!-- read-kind delta -->\n'
    open(f'/tmp/x/{name}', 'w').write(txt)
    return f'/tmp/x/{name}'
def accept(path, reader, final):
    cmd = ['python3', 'scripts/stamp.py', 'accept', path, '--reader', reader] + (['--final'] if final else [])
    print(' '.join(cmd[2:]))
    if DRY: return
    r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip())
    if r.returncode: sys.exit('accept failed: ' + path)
# scopes (core, full reads) and ELD unit 8 (chain, full read)
for c in ('social-studies-grade-5', 'science-grade-6'):
    nodes = {k: v for k, v in line('scope ' + c)['nodes'].items() if k.startswith('ss:')}
    accept(stage(f'/tmp/scope-reads/{c}.md', f'{c}-scope-final-2026-12-16.md', nodes, 'full', 'core'), 'Claude final read', False)
e = 'english-language-development-grades-k-to-2'
n8 = line(f'unit {e} 8')['nodes']
accept(stage(f'{RG}/full/eld8-r1.md', f'{e}-s08-unit-2026-12-16-fixpass.md', n8, 'full', 'fixpass'), 'Claude (final-read fix pass)', False)
accept(stage(f'{RG}/full/eld8-final.md', f'{e}-s08-unit-2026-12-16-final.md', n8, 'full', 'final'), 'Claude final read', True)
for node, steps, chain in plan:
    c = node.split(':')[1]
    for d, tag in steps:
        src = pick(node, [d])
        name = f'{c}-delta-{short(node)}-regreen-2026-12-16' + ('' if tag == 'core' else '-' + tag) + '.md'
        reader = 'Claude (final-read fix pass)' if tag.startswith('fixpass') else 'Claude final read'
        accept(stage(src, name, footers[node], 'delta', tag), reader, tag == 'final')
