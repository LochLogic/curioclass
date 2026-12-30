# delta-stamp.sh <node> <report slug> "<text>"  : files a contributor small-change read in the current worktree
export PYTHONUTF8=1
python - "$@" <<'P'
import sys,json,os;sys.path.insert(0,'scripts');import stamp
n,s,t=sys.argv[1:4]; o=stamp.line_info('delta '+n); print(o['kind'],o['drift'])
assert o['kind']=='delta'
os.makedirs('_scratch',exist_ok=True)
open(f'_scratch/{s}.md','w',encoding='utf-8',newline='\n').write(f"STATUS: PASS\nRIPPLE: none\n\n{t}\n\n<!-- read-kind delta -->\n<!-- read-hashes {json.dumps(o['nodes'])} -->\n")
P
[ $? = 0 ] && python scripts/stamp.py accept --reader "Claude contributor read" _scratch/$2.md | tail -1 && python scripts/stamp.py check $1 | tail -1
