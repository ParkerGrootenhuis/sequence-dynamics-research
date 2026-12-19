"""Verify the stronger reflection certificate independently from stored spaces."""
from pathlib import Path
from itertools import combinations_with_replacement
from collections import deque,Counter
import json,sys
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
S=Path(__file__).parent;R=S.parent
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19'),str(S)]
from geometry_collisions import native
from all_contexts import hyperbolic,spans,contexts,plateau
from compound import pivots
from linear_context import full_rank
from companion_balance import code

def run():
    arr,labels,G,J,den,m,label,det=native(4,3,5)
    D=json.loads((S/'reflection_bound.json').read_text())
    gens=[np.array(T,np.int64) for T in D['generators']]
    inv=[np.array(Matrix(T.tolist()).inv(),np.int64) for T in gens]
    for T in gens:
        assert abs(Matrix(T.tolist()).det())==1 and np.array_equal(T.T@G@T,G)
    bits=(np.arange(4096,dtype=np.int64)[:,None]>>np.arange(12))&1
    pbits=1<<np.arange(12)
    maps=np.array(((bits[None,:,:]@np.array(gens).transpose(0,2,1))%2)@pbits,np.uint16)
    I=np.eye(12,dtype=np.int64);Zs={int(k,16):np.array(v,np.int64) for k,v in D['spaces'].items()}
    ij=list(combinations_with_replacement(range(12),2));ix=np.array([i for i,j in ij]);jx=np.array([j for i,j in ij])
    def act(T):
        # Independent coordinate formula: T X T^t variables.
        U=T[ix[:,None],ix[None,:]]*T[jx[:,None],jx[None,:]]
        W=T[ix[:,None],jx[None,:]]*T[jx[:,None],ix[None,:]]
        return U+W*(ix!=jx)
    EI=np.eye(78,dtype=np.int64)
    # Prove an upper bound using a subset of exactly verified constraints.
    # No need to assume a known full automorphism group.
    for base,old in D['residue_orbits'].items():
        base=int(base,16);old=set(map(lambda a:int(a,16),old))
        reps={base:(I,I)};todo=deque([base])
        for a in todo:pass
        while todo:
            a=todo.popleft();A,Ai=reps[a]
            for T,Ti,d in reversed(list(zip(gens,inv,maps))):
                b=int(d[a])
                if b not in reps:reps[b]=(T@A,Ai@Ti);todo.append(b)
        assert set(reps)==old
        Z=Zs[base];target=78-len(Z);C=np.zeros((0,78),np.int64)
        for a,(A,Ai) in reversed(list(reps.items())):
            for T,d in reversed(list(zip(gens,maps))):
                b=int(d[a]);K=reps[b][1]@T@A
                assert int(((K@bits[base])%2)@pbits)==base
                M=act(K)-EI
                assert np.all(M@Z.T==0)
                W=np.vstack([C,M]);C=W[pivots(W)]
                if len(C)==target:break
            if len(C)==target:break
        assert len(C)==target and full_rank(Z)==len(Z)
        for a,(A,Ai) in reps.items():
            U=(act(A)@Z.T).T;V=Zs[a]
            assert len(U)==len(V) and full_rank(np.vstack([U,V]))==len(U)
        print('reflection upper bound verified',hex(base),'orbit size',len(reps),'constraint rank',target,'dim',len(Z),flush=True)
    assert len(Zs)==2080
    X,Y,co,iv=hyperbolic(G)
    total={np.sort(iv[spans(B)].astype(np.uint16)).tobytes() for _,B in contexts(6)}
    seen=set();hist=Counter();pair=(bits@G@bits[labels].T)%2
    for rec in D['context_orbits']:
        B=[int(b,16) for b in rec['basis']];F=np.array(sorted(spans(B)),np.uint16)
        key=F.tobytes();assert key in total and key not in seen
        r=full_rank(np.vstack([Zs[int(a)] for a in F]));p=bool(plateau(np.bincount(pair[B].T@(1<<np.arange(6)),minlength=64)))
        assert r==rec['rank'] and p==rec['plateau']
        todo=deque([key]);seen.add(key);count=1
        while todo:
            a=np.frombuffer(todo.popleft(),np.uint16)
            for row in np.sort(maps[:,a],axis=1):
                k=row.tobytes();assert k in total
                if k not in seen:seen.add(k);todo.append(k);count+=1
        assert count==rec['size'];hist[r,p]+=count
    assert seen==total and sum(hist.values())==151470
    assert max(r for r,p in hist)==63 and max(r for r,p in hist if p)==58
    assert sum(c for (r,p),c in hist.items() if p)==46170
    print('all 13 reflection context orbits independently verified, max all-context bound 63, max positive plateau bound 58',flush=True)
    # Verify exact nonlinear collision certificates at *all* norms.
    field,B,C=code(4,3,5);bits2=lambda b:tuple(v for x in b for v in (x&1,x>>1))
    gs=[bits2(field.scale(a,b)) for b in B for a in (1,2)]
    H=hermite_normal_form(Matrix.hstack(2*Matrix.eye(12),Matrix(gs).T));Hi=H.inv()
    W=json.loads((S/'multiset_reflection.json').read_text());a,b=np.array(W['indices'])
    def tensor(i):
        U=Hi*Matrix(arr[i].T.tolist());assert all(x.q==1 for x in U)
        return np.array(U*U.T,np.int64)
    A,B=tensor(a),tensor(b);assert np.any(A!=B)
    def validate(rec):
        F=set(spans([int(a,16) for a in rec['basis']]))
        assert len(F)==64 and F==set(int(a,16) for a in rec['certificates'])
        for k,T in rec['certificates'].items():
            a=int(k,16);T=np.array(T,np.int64)
            assert abs(Matrix(T.tolist()).det())==1 and np.array_equal(T.T@G@T,G)
            assert int(((T@bits[a])%2)@pbits)==a and np.array_equal(T@A@T.T,B)
        return len(F)
    print('all-norm nonlinear collision with',validate(W),'independently verified per-label isometries',flush=True)
    p=S/'multiset_orbits.json'
    if p.exists():
        for rec in json.loads(p.read_text()):
            print('nonlinear supplementary context',rec['type'],'certified labels',validate(rec),'count observed',rec['count'],flush=True)
if __name__=='__main__':run()
