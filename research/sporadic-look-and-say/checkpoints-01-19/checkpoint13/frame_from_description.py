"""Recover a coordinate cross by describing a sum through all minimal pairs.
No coordinate axes, frame labels, or target shell shape used in extraction.
"""
from pathlib import Path
import sys
from itertools import combinations,product
from random import Random
from collections import Counter
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint04'))
from mixing import Algebra,MASK
from extraspecial import gf_basis
from algebra import canon
def audit(B):
    # Work in original lattice coordinates/residues, before frame_adapt.
    keys=list(B.shell);arr=np.array([B.shell[p] for p in keys],np.int64)
    lookup={tuple(v):p for p,v in B.shell.items()}
    assert len(keys)==len(lookup)==98280
    rng=Random(20261217);seen=set();counts=Counter()
    for rep in range(12):
        i=rng.randrange(len(keys));v=arr[i]
        candidates=np.flatnonzero(arr@v==0);j=int(candidates[rng.randrange(len(candidates))]);w=arr[j]
        h=v+w;assert h@h==64
        dots=arr@h;inds=np.flatnonzero(np.abs(dots)==32)
        cross={tuple(h),tuple(-h)}
        for l in inds:
            u=arr[l] if dots[l]>0 else -arr[l]
            z=h-u;assert canon(z) in lookup
            e=u-z;assert e@h==0 and e@e==64
            cross.add(tuple(e));cross.add(tuple(-e))
        lines=sorted({canon(x) for x in cross});E=np.array(lines,np.int64)
        assert E.shape==(24,24) and np.array_equal(E@E.T,64*np.eye(24,dtype=np.int64))
        assert len(inds)==46
        # From any cross, recover the 2-coordinate shell lines as half sums.
        labels=set()
        for u,v in combinations(E,2):
            for sg in (1,-1):
                z=u+sg*v;assert not np.any(z%2)
                labels.add(lookup[canon(z//2)])
        assert len(labels)==552
        basis=gf_basis(labels);assert len(basis)==12
        U={0}
        for p in basis:U|={p^z for z in U}
        assert len(U)==4096 and all(((p&MASK)&(p>>12)).bit_count()%2==0 for p in U)
        assert U&set(lookup.values())==labels
        hlabel=B.label(tuple(map(int,h)))
        assert hlabel!=0 and hlabel in U and all(B.label(tuple(map(int,x)))==hlabel for x in E)
        seen.add(hlabel);counts[len(inds)]+=1
        print('seed',rep,'sum residue',hex(hlabel),'ordered decompositions',len(inds),
              'orthogonal lines',len(lines),'short frame lines',len(labels),'span rank',len(basis),flush=True)
    print('independent recovered crosses',len(seen),'decomposition counts',dict(counts),flush=True)
if __name__=='__main__':
    if '--greedy' in sys.argv:
        sys.path.insert(0,str(ROOT/'checkpoint10'))
        from greedy_bridge import discover,shell,algebra
        N,C=discover();data=shell(N,C);algebra.build=lambda:data
    audit(Algebra())
