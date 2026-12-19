"""Negative control: parity alone as the join rule, merged by initial adjacency."""
from completion import tripod,paths,bits
from functools import reduce
from operator import xor
def parity(m):
    a=tripod(m)
    ids=[1<<i for i in range(len(a))]
    counts=[len(a)]
    # Benchmark only the first three applications.
    for t in range(3):
        sig=[reduce(xor,(a[i] for i in bits(x)),0) for x in ids]
        b=[sum(((s&v).bit_count()%2)<<i for i,v in enumerate(ids)) for s in sig]
        new={}
        for p in paths(b,2*m+1):
            x=reduce(xor,(ids[i] for i in p))
            s=reduce(xor,(a[i] for i in bits(x)),0)
            if s not in sig:new[s]=x
        ids+=list(new.values());counts.append(len(ids))
        if not new:break
    return counts
if __name__=='__main__':
    for m in [2,3,5]:print('arm',m,'parity-only sizes',parity(m))
