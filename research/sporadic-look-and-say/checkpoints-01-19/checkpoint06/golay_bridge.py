"""Find and verify an explicit coordinate isomorphism between the two generated
Golay codes, without using an imported code, isomorphism, or M24 permutation."""
from collections import Counter,defaultdict
from delta import code
from difference_parity import select,generators,span

def iso(C,D,n=24):
    # Octad incidence is sufficient because the octads span both codes.
    B=sorted(c for c in C if c.bit_count()==8);F=sorted(c for c in D if c.bit_count()==8)
    incB=[[b>>i&1 for b in B] for i in range(n)]
    incF=[[b>>i&1 for b in F] for i in range(n)]
    calls=0
    def rec(pairs,pa,pb):
        nonlocal calls
        calls+=1
        if Counter(pa)!=Counter(pb):return None
        if len(pairs)==n:return dict(pairs)
        useda={a for a,b in pairs};usedb={b for a,b in pairs}
        # Signature records the number of blocks with each intersection pattern
        # on the already mapped coordinates that also contain this point.
        def sig(inc,pat,i):return tuple(sorted(Counter(q for q,v in zip(pat,inc[i]) if v).items()))
        aa=defaultdict(list);bb=defaultdict(list)
        for i in range(n):
            if i not in useda:aa[sig(incB,pa,i)].append(i)
            if i not in usedb:bb[sig(incF,pb,i)].append(i)
        if set(aa)!=set(bb) or any(len(aa[k])!=len(bb[k]) for k in aa):return None
        k=min(aa,key=lambda s:(len(aa[s]),aa[s][0]));i=aa[k][0]
        t=1<<len(pairs);a=[q+t*v for q,v in zip(pa,incB[i])]
        for j in bb[k]:
            z=rec(pairs+[(i,j)],a,[q+t*v for q,v in zip(pb,incF[j])])
            if z is not None:return z
        return None
    p=rec([], [0]*len(B),[0]*len(F));assert p is not None and len(p)==n
    ps=[p[i] for i in range(n)]
    def apply(c):return sum(1<<ps[i] for i in range(n) if c>>i&1)
    assert {apply(c) for c in C}==D
    print('delta-code coordinates -> original-code coordinates',ps)
    print('individualization/refinement calls',calls,'complete permutation verified on',len(C),'codewords')
    return ps
if __name__=='__main__':
    C=code(379,12);D=span(generators(select(23)[0][0],23))
    iso(C,D)
