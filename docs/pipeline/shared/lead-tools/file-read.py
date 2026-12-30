# file-read.py <slug> <Line text> "<text>" <node>... : files a contributor full read of the named nodes at their current files
import sys,json,os;sys.path.insert(0,'scripts');import stamp
slug,line,text,*ns=sys.argv[1:]
h={n:{f:stamp.file_hash(f) for f in stamp.files_of(n)} for n in ns}
os.makedirs('_scratch',exist_ok=True)
open(f'_scratch/{slug}.md','w',encoding='utf-8',newline='\n').write(f"STATUS: PASS\nRIPPLE: none\nLine: {line}\n\n{text}\n\n<!-- read-hashes {json.dumps(h)} -->\n")
