"""Find all quadratic square maps consistent with reversible shortest descriptions.

No hyperbolic pairs or Clifford matrices are computed to find the kernel.
Run with --greedy to regenerate the code from the length-free search.
"""
import sys,json
from collections import Counter
from itertools import combinations
from pathlib import Path
from functools import reduce
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint03'))
from lattice_rewrite import build, odd

def insert(piv,row):
    while row:
        j=row.bit_length()-1
        if j in piv: row^=piv[j]
        else: piv[j]=row;return True
    return False

def rank(rows):
    p={}
    for r in rows:insert(p,r)
    return len(p)

def kernel(piv,n):
    result=[]
    for i in range(n):
        if i in piv:continue
        v=1<<i
        for j,row in sorted(piv.items()):
            if (row&v).bit_count()&1:v|=1<<j
        assert all(not ((row&v).bit_count()&1) for row in piv.values())
        result.append(v)
    return result

def raw_lattice(C,V):
    p={}
    for c in sorted(C):insert(p,c)
    n=len(next(iter(V)))
    gs=[tuple(4 if j==i else -4 if j==n-1 else 0 for j in range(n)) for i in range(n-1)]
    gs+=[tuple(8 if j==n-1 else 0 for j in range(n))]
    gs += [tuple(2*((c>>i)&1) for i in range(n)) for c in p.values()]
    gs += [odd(0,0)]
    H=hermite_normal_form(Matrix(gs).T)
    assert abs(H.det())==2**36
    I=H.inv();den=int(__import__('math').lcm(*(int(x.q) for x in I)))
    HI=np.array(I*den,dtype=np.int64)
    arr=np.array(sorted(v for v in V if v>tuple(-x for x in v)),dtype=np.int64)
    raw=arr@HI.T
    assert np.all(raw%den==0)
    labels=((raw//den)%2)@(1<<np.arange(n,dtype=np.int64))
    assert len(set(labels))==len(arr) and np.all(labels)
    def label(v):
        y=HI@np.asarray(v,np.int64)
        assert np.all(y%den==0)
        return int((y//den%2)@(1<<np.arange(n,dtype=np.int64)))
    gram=H.T*H/8
    assert all(x.q==1 for x in gram)
    return H,np.array(gram,dtype=np.int64),arr,labels,label

def build_data(greedy):
    if greedy:
        sys.path.insert(0,str(ROOT/'checkpoint10'))
        from greedy_bridge import discover,shell
        N,C=discover()
        return shell(N,C)
    return build()

def audit(C,V,greedy):
    H,G,arr,labels,label=raw_lattice(C,V)
    n=len(G);pairs=list(combinations(range(n),2));dim=n+len(pairs)
    # Use no norm form in constructing this evaluation matrix.
    # Precompute monomial masks per coordinate.
    masks={}
    for j,(a,b) in enumerate(pairs,n):masks[a,b]=1<<j
    def evaluation(x):
        inds=[i for i in range(n) if x>>i&1]
        return x|sum(masks[i,j] for i,j in combinations(inds,2))
    shapes=np.max(np.abs(arr),axis=1)
    P={};by={s:{} for s in sorted(set(map(int,shapes)))};witness=[];witness_vectors=[]
    es=[]
    for x,s,v in zip(labels,shapes,arr):
        x=int(x);e=evaluation(x);es.append(e)
        insert(by[int(s)],e)
        if insert(P,e):witness.append(x);witness_vectors.append([int(y) for y in v])
    K=kernel(P,dim)
    print('raw basis determinant',H.det(),'labels',len(labels),'linear rank',rank(map(int,labels)),'quadratic unknowns',dim,flush=True)
    print('shape ranks by max absolute coordinate',[(s,len(P0)) for s,P0 in by.items()],flush=True)
    for a,b in combinations(sorted(by),2):
        print('combined shapes',a,b,'rank',rank(list(by[a].values())+list(by[b].values())),flush=True)
    q=sum((int(G[i,i])//2%2)<<i for i in range(n))|sum((int(G[i,j])%2)<<(k+n) for k,(i,j) in enumerate(pairs))
    assert K==[q]
    assert rank(es)==dim-1==len(witness)
    assert rank(evaluation(x) for x in witness)==dim-1
    assert all(not ((e&q).bit_count()&1) for e in es)
    G_rows=[sum((int(x)%2)<<j for j,x in enumerate(row)) for row in G]
    print('full evaluation rank',len(P),'nullity',len(K),'unique nonzero square map = norm/2',hex(q),'polar rank',rank(G_rows),flush=True)
    assert rank(G_rows)==n
    # Each omitted basis test in an independent 299-row system introduces
    # one extra free square coefficient; this is a rank lower bound only.
    assert all(rank(evaluation(x) for j,x in enumerate(witness) if j!=i)==dim-2 for i in range(len(witness)))
    out=Path(__file__).parent/('square_witness_greedy.json' if greedy else 'square_witness.json')
    out.write_text(json.dumps(dict(raw_hnf=H.tolist(),variable_order=[(i,) for i in range(n)]+pairs,independent_shell_labels=[hex(x) for x in witness],integer_shortest_vectors=witness_vectors,kernel=[hex(x) for x in K]),indent=2,default=int)+'\n')
    print('saved independent reversible-description certificate',len(witness),'rows; all deletions lower rank',flush=True)
    return H,G,arr,labels,label

if __name__=='__main__':
    greedy='--greedy' in sys.argv
    C,V,*_=build_data(greedy);audit(C,V,greedy)
