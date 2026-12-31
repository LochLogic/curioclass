import sys; sys.path.insert(0,'scripts'); import keyread
c=sys.argv[1]
for u in sys.argv[2:]:
    u=int(u); r=keyread.unread(c,u); x=keyread.context(c,u); print(' ',c[:12],u,len(r),r[:9],'pages',sum(len(v) for v in x.values()) if hasattr(x,'values') else x)
