"""A missing reciprocal join, not an unconditional instruction to extend."""
import sys
from pathlib import Path
from collections import Counter
from itertools import combinations
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint17'))
from symmetry import scan,measure,closure,build_data,raw_lattice,crosses,native,cross_classes,independent_w
from collision_gluing import blocked_join
def test(count):
    N=len(count)
    sols=scan(count)
    if not sols:return ('no eligible plateau',),None
    ms={m for m,v,r in sols};assert len(ms)==1
    m=ms.pop()
    U=closure([int(i) for i in np.flatnonzero(count!=m)])
    A=np.ones(N,np.int64);A[list(U)]=0
    assert np.all(count[A==1]==m)
    J=blocked_join(A,A)
    hist=Counter(map(int,J[A==1]))
    assert hist=={N-2*len(U):N-len(U)}
    result=(m,len(U),N-len(U),N-2*len(U),int(sum(map(int,count))))
    if min(hist)>0:return result,None
    ext=np.r_[count,np.full(N,m)]
    return result,ext
def check_completion(count):
    old,new=test(count)
    if new is None:return (old,)
    done,spurious=test(new)
    assert spurious is None # all eligible labels now possess reciprocal triples
    # Verify all nonzero quotient directions are transported by preserving-count
    # maps fixing U. Here rank increment one and initial codimension one.
    assert done[3]==2*old[1] and done[1]==old[1] and done[2]==3*old[1]
    return old,done
def leech(greedy):
    C,V,*_=build_data(greedy)
    H,G,arr,labels,label=raw_lattice(C,V)
    for w,F in crosses(arr,label):
        counts=measure(labels,G,F);counts[0]+=len(G)*(len(G)+1)//2
        out=check_completion(counts)
        assert out==((24,2048,2048,0,98580),(24,2048,6144,4096,196884))
        print('w',hex(w),'(m,exception span size,eligible labels,ordered partners,states) before/after',out,flush=True)
def companions():
    for args in [(2,3,7),(3,3,4),(3,5,11),(4,3,5)]:
        arr,labels,G,J,den,mn,label,det=native(*args)
        hist=Counter()
        for w,Fr in cross_classes(arr,J,label).items():
            Fr=np.array(sorted(Fr),np.int64)
            half={label((a+sg*b)//2) for a,b in combinations(Fr,2) for sg in (-1,1)}
            F=independent_w(w,half);count=measure(labels,G,F)
            hist[(len(Fr),len(F),check_completion(count))]+=1
        print('companion',args,'rank',len(G),hist,flush=True)
def controls():
    # An eligible class can exist without a missing triple. No extension then.
    for h in (2,3,4,5,6):
        for r in range(h):
            N=1<<h;count=np.full(N,3,dtype=np.int64)
            count[:1<<r]=2
            old,new=test(count)
            assert (new is not None)==(r==h-1)
            if new is not None:assert test(new)[1] is None
    # An isolated zero-label exception is harmless after rank two.
    print('synthetic (rank,exception rank) controls',sum(range(2,7)),flush=True)
if __name__=='__main__':
    if '--companions' in sys.argv:companions()
    elif '--controls' in sys.argv:controls()
    else:leech('--greedy' in sys.argv)
