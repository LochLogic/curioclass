import json, re, subprocess, sys, pathlib
src = pathlib.Path('/tmp/rr6-r'); out = pathlib.Path('/tmp/rr6-f')
for f in sorted(src.glob('*.md')):
    t = f.read_text(encoding='utf-8')
    m = re.search(r'^\W*Line:\s*(.+)$', t, re.M)
    line = m.group(1).strip().strip('`*')
    r = subprocess.run([sys.executable, '-X', 'utf8', 'scripts/stamp.py', 'line', line], capture_output=True, text=True)
    if r.returncode: print('LINE FAIL', f.name, line, r.stderr.strip()); continue
    nodes = json.loads(r.stdout)['nodes']
    dest = out / (f.stem + '-retrofit-final.md')
    dest.write_text(t.rstrip() + '\n\n<!-- read-hashes %s -->\n' % json.dumps(nodes, sort_keys=True), encoding='utf-8')
    a = subprocess.run([sys.executable, '-X', 'utf8', 'scripts/stamp.py', 'accept', '--reader', 'Claude final read', str(dest)], capture_output=True, text=True)
    print(f.name, '|', line, '|', (a.stdout.strip() or a.stderr.strip())[-120:])
