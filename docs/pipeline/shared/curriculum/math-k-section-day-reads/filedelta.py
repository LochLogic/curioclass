import json,subprocess,sys
from pathlib import Path
rep=Path(sys.argv[1]).read_text(); name=sys.argv[2]; reader=sys.argv[3]
for node in sys.argv[4:]:
    o=subprocess.run([sys.executable,'-X','utf8','scripts/stamp.py','line','delta '+node],capture_output=True,text=True).stdout
    d=json.loads(o)
    f=Path('/tmp/mk/file')/(name+'-'+node.split(':',1)[1].replace(':','-')+'.md')
    f.write_text(rep.rstrip()+'\n\nNode filed: %s\n\n%s\n<!-- read-hashes %s -->\n'%(node,d['footer'],json.dumps(d['nodes'])))
    r=subprocess.run([sys.executable,'-X','utf8','scripts/stamp.py','accept',str(f),'--reader',reader],capture_output=True,text=True)
    print(node,r.returncode,(r.stdout+r.stderr)[-90:])
