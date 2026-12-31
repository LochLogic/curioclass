import json,sys
T="<this session's temporary folder>/tasks/"   # set before use
for a in sys.argv[1:]:
    out=None;txt=None;ts=None
    for l in open(T+a+".output",encoding="utf8",errors="replace"):
        try:d=json.loads(l)
        except Exception:continue
        m=d.get("message") or {}
        c=m.get("content")
        if m.get("role")!="assistant" or not isinstance(c,list):continue
        for b in c:
            if b.get("type")=="tool_use" and "andback" in b.get("name",""):out=json.dumps(b["input"],ensure_ascii=False).replace("\\n","\n");ts=d.get("timestamp")
            if b.get("type")=="text" and b["text"].strip():txt=b["text"];tt=d.get("timestamp")
    print("=====",a,ts,"\n",(out or "")[:5000],"\n--- last text",tt,"\n",(txt or "")[:1500])
