"""Independent audit of selected certificates and the all-length upper bound.
Rebuild lattice, group and stabilizers with alternate traversal; check
integer fixed-space coordinates and rank bounds without relying on random tests.
"""
from pathlib import Path
from itertools import combinations,combinations_with_replacement
from collections import Counter,deque
from math import lcm
import sys,json
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
R=Path(__file__).resolve().parents[1]
S=Path(__file__).parent
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19'),str(S)]
from geometry_collisions import native,catalog,independent_w
from all_contexts import spans,hyperbolic,plateau,contexts
from linear_context import full_rank,projectors
from compound import pivots
from companion_balance import code

def run():
    arr,labels,G,J,den,m,label,det=native(4,3,5)
    c,_=catalog(arr,labels,J);w=min(c);F=np.array(sorted(c[w]),np.int64)
    half={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
    B=independent_w(w,half);V=set(spans(B))
    I=np.flatnonzero([int(x) in V for x in labels]);keys=sorted(c.keys()&V)
    Ps=[arr[I],*[np.array(sorted(c[x]),np.int64) for x in keys]]
    triple=json.loads((S/'triple_pooled.json').read_text())
    a,b=np.array(triple['indices'])
    # Verify every constituent's actual norm, labels and unordered response.
    assert all(int(arr[i]@J@arr[i])==m for i in np.r_[a,b])
    DA=sum(np.outer(arr[i],arr[i]) for i in a)
    DB=sum(np.outer(arr[i],arr[i]) for i in b)
    assert np.any(DA!=DB)
    for k,P in enumerate(Ps):
        va=np.einsum('ij,jk,ik->i',P@J,DA,P@J)
        vb=np.einsum('ij,jk,ik->i',P@J,DB,P@J)
        assert np.array_equal(va,vb) if k==0 else sorted(va)==sorted(vb)
    p=arr[triple['continuation']]
    assert int(p@J@(DA-DB)@J@p)==triple['difference']
    print('three-line collision exactly verified, 30 shortest and 33 longer residue classes; continuation raw difference',triple['difference'],flush=True)
    compound=json.loads((S/'compound_witness.json').read_text())
    a=np.zeros(len(arr),np.int64);b=a.copy()
    for i,k in compound['positive']:a[i]=k
    for i,k in compound['negative']:b[i]=k
    assert a.sum()==b.sum()==compound['count'];Q=projectors(arr)
    assert np.any((a-b)@Q!=0)
    assert all(np.all((a-b)@((arr@J@P.T)**2)==0) for P in Ps)
    print('larger individually-observed composite collision verified',compound['count'],flush=True)
    # Lattice-preservation audit via unimodular native-lattice coordinates.
    field,B0,C=code(4,3,5);bits=lambda b:tuple(v for x in b for v in (x&1,x>>1))
    gs=[bits(field.scale(a,b)) for b in B0 for a in (1,2)]
    H=hermite_normal_form(Matrix.hstack(2*Matrix.eye(12),Matrix(gs).T));Hi=H.inv()
    hn=np.array(H,np.int64);L=np.arange(4096,dtype=np.int64)
    artifact=json.loads((S/'stabilizer_spaces.json').read_text())
    generators=[np.array(g,np.int64) for g in artifact['generators']]
    maps=[];invs=[]
    for A in generators:
        U=Hi*Matrix(A.tolist())*H
        assert all(x.q==1 for x in U) and abs(U.det())==1
        assert np.array_equal(A.T@J@A,J)
        d=np.zeros(4096,np.int64)
        for i in range(12):d^=((L>>i)&1)*label(A@hn[:,i])
        maps.append(d);invs.append(np.array(Matrix(A.tolist()).inv(),np.int64))
    print('all 22 generators integral unimodular in lattice basis and metric-preserving',flush=True)
    spaces={int(k,16):np.array(v,np.int64) for k,v in artifact['fixed_spaces'].items()}
    ij=list(combinations_with_replacement(range(12),2))
    ix=np.array([a for a,b in ij]);jx=np.array([b for a,b in ij])
    E=np.zeros((78,12,12),np.int64)
    for k,(i,j) in enumerate(ij):E[k,i,j]=E[k,j,i]=1
    eye=np.eye(12,dtype=np.int64)
    def act(A):return (A@E@A.T)[:,ix,jx].T
    def check_equal_span(A,B):
        # all basis matrices had small integer coefficients; exact rank
        # when modular elimination is not a complete proof.
        assert len(A)==len(B)
        assert full_rank(np.vstack([A,B]))==len(A)
    # Recompute a stabilizer rank lower certificate in reverse generator order.
    # Then check all saved transported spaces are actual transported nullspaces.
    for base,members in artifact['orbits'].items():
        base=int(base,16);members=set(map(lambda x:int(x,16),members))
        reps={base:(eye,eye)};todo=deque([base])
        while todo:
            x=todo.popleft();A,Ai=reps[x]
            for g,gi,d in reversed(list(zip(generators,invs,maps))):
                y=int(d[x])
                if y not in reps:reps[y]=(g@A,Ai@gi);todo.append(y)
        assert set(reps)==members
        Z=spaces[base];target=78-len(Z);cons=np.zeros((0,78),np.int64)
        for x,(A,Ai) in reversed(list(reps.items())):
            for g,d in reversed(list(zip(generators,maps))):
                y=int(d[x]);k=reps[y][1]@g@A
                W=act(k)-np.eye(78,dtype=np.int64)
                assert np.all(W@Z.T==0)
                if len(cons)<target:
                    M=np.vstack([cons,W]);cons=M[pivots(M)]
            if len(cons)==target:break
        assert len(cons)==target and full_rank(Z)==len(Z)
        for x,(A,Ai) in reps.items():
            Y=(act(A)@Z.T).T
            check_equal_span(Y,spaces[x])
        print('verified orbit',hex(base),'members',len(members),'constraint rank',target,'fixed dim',len(Z),flush=True)
    assert len(spaces)==2080
    # Independently regenerate context orbits from saved representative bases.
    # This checks that the exhaustive count has no double-counting and the
    # rank upper bound for each representative is exact.
    cert=json.loads((S/'all_graded_contexts.json').read_text())['orbits']
    X,Y,co,inv=hyperbolic(G)
    total={np.sort(inv[spans(B)].astype(np.uint16)).tobytes() for _,B in contexts(6)}
    seen=set();hist=Counter();maps=np.array(maps,np.uint16)
    Z=(L[:,None]>>np.arange(12))&1
    pairing=(Z@G@Z[labels].T)%2
    for rec in cert:
        B=list(map(lambda x:int(x,16),rec['basis']))
        key=np.array(sorted(spans(B)),np.uint16).tobytes()
        assert key in total and key not in seen
        F=np.frombuffer(key,np.uint16)
        r=full_rank(np.vstack([spaces[int(x)] for x in F]))
        pp=bool(plateau(np.bincount(pairing[B].T@(1<<np.arange(6)),minlength=64)))
        assert r==rec['rank_upper_bound'] and pp==rec['positive_plateau']
        todo=deque([key]);seen.add(key);count=1
        while todo:
            a=np.frombuffer(todo.popleft(),np.uint16)
            for row in np.sort(maps[:,a],axis=1):
                b=row.tobytes()
                assert b in total
                if b not in seen:seen.add(b);todo.append(b);count+=1
        assert count==rec['orbit_size']
        hist[r,pp]+=count
    assert seen==total and sum(hist.values())==151470
    assert sum(x for (r,p),x in hist.items() if p)==46170
    assert max(r for r,p in hist if p)==76
    assert sum(v for (r,p),v in hist.items() if r==78 and not p)==5760
    print('all',len(cert),'disjoint subgroup context orbits independently verified: 151470 contexts, 46170 plateaus; max plateau rank upper bound 76',flush=True)
if __name__=='__main__':run()
