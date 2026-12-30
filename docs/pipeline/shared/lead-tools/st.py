import sys;sys.path.insert(0,'scripts')
import stamp,chain
C=sys.argv[1]
for n in sys.argv[2:]:
    n=n if ':' in n and n.split(':')[0] in('day','section','unit','ss') else 'day:%s:%s'%(C,n)
    print(n,stamp.state(n),chain.chain_state(n),bool(stamp.held_row(n)))
