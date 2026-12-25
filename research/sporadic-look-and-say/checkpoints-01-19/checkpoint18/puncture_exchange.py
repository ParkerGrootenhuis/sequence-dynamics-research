"""Recover the appended bit from puncture invariance, then test actual exchanges.
The generator's parity_extend helper is not called to discover the tag.
"""
import sys,json
from pathlib import Path
from itertools import combinations
from collections import deque,Counter
from math import comb
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint08'))
from greedy_syndrome import grow,kernel,xor_span,check
sys.path.insert(0,str(ROOT/'checkpoint07'))
from code_symmetry import Code,iso,gf_pivots,permute
def pop(x):return x.bit_count()
def puncture(x,i):return (x&((1<<i)-1))|((x>>(i+1))<<i)
def errors(n,t):
    return [sum(1<<j for j in inds) for l in range(t+1) for inds in combinations(range(n),l)]
def color(C,d):
    # The edges impose tag(u)+tag(v)=1, without preassigning parity.
    C=set(C);start=min(C);untagged=C-{start};tag={start:0};q=deque([start]);edges=0
    while q:
        a=q.popleft()
        nbrs={x for x in untagged if pop(a^x)==d}
        for b in sorted(nbrs):tag[b]=1^tag[a];q.append(b);edges+=1
        untagged-=nbrs
    assert not untagged and edges==len(C)-1
    # Independent all-pairs consistency and minimum distance.
    C=sorted(C)
    assert all(pop(a^b)>=d and (pop(a^b)!=d or tag[a]!=tag[b]) for i,a in enumerate(C) for b in C[:i])
    return tag
def dual_columns(B,n):
    # kernel of the map whose rows are B, then turn that basis into columns
    rows=[sum(((b>>i)&1)<<j for j,b in enumerate(B)) for i in range(n)]
    D,_=kernel(rows)
    return [sum(((b>>i)&1)<<j for j,b in enumerate(D)) for i in range(n)]
def linear_puncture_checks(B,n,t):
    # n is the extended length, every punctured length n-1.
    weights=errors(n-1,t);N=1<<(n-1-len(B))
    for i in range(n):
        P=[puncture(b,i) for b in B]
        assert len(gf_pivots(P))==len(B)
        H=dual_columns(P,n-1)
        def syndrome(e):
            a=0
            while e:
                b=e&-e;e^=b;a^=H[b.bit_length()-1]
            return a
        assert len({syndrome(e) for e in weights})==N==len(weights)
def transitive(A):
    out=[]
    for i in range(A.n):
        p,calls=iso(A,A,[(0,i)])
        assert p is not None and p[0]==i and A.verify(A,p)
        out.append(p)
    return out
def audit(cols,d,witness):
    n=len(cols);B,r=kernel(cols);C=xor_span(B);t=(d-1)//2
    assert 0 in C and len(C)*sum(comb(n,i) for i in range(t+1))==1<<n
    tag=color(C,d)
    assert all(tag[x]==pop(x)%2 for x in C)
    E=[x|(tag[x]<<n) for x in B];assert set(xor_span(E))=={x|(tag[x]<<n) for x in C}
    linear_puncture_checks(E,n+1,t)
    A=Code('old',B,n);AE=Code('extension',E,n+1)
    P=transitive(A)
    p,calls=iso(AE,AE,[(n,0)])
    assert p is not None and p[n]==0 and AE.verify(AE,p)
    for q in P:
        assert AE.verify(AE,q+[n])
    # Two counterexamples to the individual requirements.
    dup={x|((x&1)<<n) for x in C}
    swap=list(range(n+1));swap[0],swap[-1]=swap[-1],swap[0]
    assert {permute(x,swap) for x in dup}==dup
    assert any({permute(x,q+[n]) for x in dup}!=dup for q in P)
    con=set(C)
    assert all({permute(x,q+[n]) for x in con}==con for q in P)
    assert not any(x>>n&1 for x in con) and any(x&1 for x in C)
    # Fourier swap criterion via word/dual-subspace intersection. For linear
    # C, normalized Walsh of the uniform state on C is the uniform state on C^perp.
    dual,_=kernel([sum(((b>>i)&1)<<j for j,b in enumerate(E)) for i in range(n+1)])
    e=set(xor_span(E));f=set(xor_span(dual))
    fixed=e==f;assert fixed==(check(cols,d)['extended_self_dual'])
    print('length',n,'distance',d,'codewords',len(C),'tag graph connected',len(C)-1,
          'perfect deletions',n+1,'old transitive witnesses',len(P),'new exchange verified',
          'Fourier fixed',fixed,'dual intersection',len(e&f),flush=True)
    witness.append(dict(n=n,d=d,old_generators=B,tagged_generators=E,old_transitive_permutations=P,new_exchange=p,dual_generators=dual))
    return C
def nonlinear(C,n):
    d=3;t=1;C=set(C)
    # Construct one switched component from the distance-3 edges
    # whose differences contain the first coordinate.
    B=[x for x in C if pop(x)==3 and x&1]
    U=set(xor_span(list(gf_pivots(B).values())))
    x=next(c for c in sorted(C) if c not in U);part={x^u for u in U}
    D=(C-part)|{v^1 for v in part}
    assert len(D)==len(C) and 0 in D
    # Find a genuine failure of linearity.
    bad=next((a,b) for a in sorted(D) for b in sorted(D) if a^b not in D)
    tag=color(D,d)
    assert all(tag[x]==pop(x)%2 for x in D)
    E=[x|(tag[x]<<n) for x in D]
    for i in range(n+1):
        P={puncture(v,i) for v in E}
        es=errors(n,t)
        assert len(P)==len(D)
        # Exact full coverage for each puncture, no linearity assumed.
        assert len({p^e for p in P for e in es})==len(P)*len(es)==1<<n
    print('nonlinear switched length',n,'component size',len(part),'linearity counterexample',bad,
          'unique tag derived by graph, all',n+1,'punctures perfect',flush=True)
def main():
    records=[]
    for n,d in [(7,3),(15,3),(23,7)]:
        cols,rows=grow(d,n,cap=float('inf'))
        C=audit(cols,d,records)
        if n==15:nonlinear(C,n)
    (Path(__file__).parent/'puncture_witness.json').write_text(json.dumps(records,indent=2)+'\n')
if __name__=='__main__':main()
