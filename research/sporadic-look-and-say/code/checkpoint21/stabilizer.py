"""Derive all-length pooled-rank upper bounds from verified lattice symmetries.
No external automorphism group data. A subgroup suffices for an upper bound.
"""
from pathlib import Path
from itertools import combinations,combinations_with_replacement,permutations,product
from collections import deque,Counter
import sys,json
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
R=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19'),str(R/'checkpoint21')]
from geometry_collisions import native,catalog,independent_w
from all_contexts import spans
from linear_context import full_rank,projectors
from compound import pivots
from companion_balance import code

def main():
    arr,labels,G,J,den,m,label,det=native(4,3,5)
    cls,_=catalog(arr,labels,J);w=min(cls);F=np.array(sorted(cls[w]),np.int64)
    half={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
    B=independent_w(w,half);V=set(spans(B))
    field,BB,CC=code(4,3,5);C=set(CC);B0=np.array(BB,np.int64);n=6
    # Determine GF4 multiplication and its actual Eisenstein lifts.
    print('code generators',BB,flush=True)
    mult=np.array([[field.mul(a,b) for b in range(4)] for a in range(4)])
    print('mult table',mult.tolist(),flush=True)
    def bits(b):return tuple(v for x in b for v in (x&1,x>>1))
    gs=[bits(field.scale(a,b)) for b in BB for a in (1,2)]
    H=np.array(hermite_normal_form(Matrix.hstack(2*Matrix.eye(2*n),Matrix(gs).T)),np.int64)
    Id=np.eye(2*n,dtype=np.int64)
    O=np.array([[0,-1],[1,-1]],np.int64);conj=np.array([[1,-1],[0,-1]],np.int64)
    U=[np.eye(2,dtype=np.int64),O,O@O]
    assert np.array_equal(O@O@O,U[0])
    # Multiplications 1,ω,ω² correspond to 1,2,3.
    Ctab=np.array([0,1,3,2],np.int64)
    # Search all monomial maps preserving code; choose 1 per permutation/conjugation.
    # All are checked on a basis; they are invertible F4-semilinear.
    phases=np.array(list(product((1,2,3),repeat=n)),np.int64)
    powindex={1:0,2:1,3:2}
    codewords=np.array(sorted(C),np.int64)@(4**np.arange(n,dtype=np.int64))
    good=np.zeros(4**n,dtype=bool);good[codewords]=True
    gens=[];maps=[]
    for i in range(n):
        T=Id.copy();T[2*i:2*i+2,2*i:2*i+2]*=-1;gens.append(T)
    for s in (0,1):
        source=Ctab[B0] if s else B0
        for perm in permutations(range(n)):
            A=source[:,perm]
            test=mult[phases[:,None,:],A[None,:,:]]@(4**np.arange(n,dtype=np.int64))
            ok=np.flatnonzero(np.all(good[test],axis=1))
            if len(ok)==0:continue
            # include all identity-permutation maps and one representative
            # for other perms. Keep a compact generating set later.
            for v in (ok if perm==tuple(range(n)) else ok[:1]):
                m=phases[v];T=np.zeros_like(Id)
                for i,j in enumerate(perm):T[2*i:2*i+2,2*j:2*j+2]=U[powindex[int(m[i])]]@(conj if s else U[0])
                assert np.array_equal(T.T@J@T,J)
                assert all(tuple(x) in C for x in mult[m[None,:],np.array(sorted(C))[:,perm] if not s else Ctab[np.array(sorted(C))[:,perm]]])
                gens.append(T)
    # Reduce generator list by permutation closure on residue labels.
    # Instead use a deterministic small sample across the full list,
    # all verified and sufficient for a valid upper bound.
    rng=np.random.default_rng(21)
    inds=list(range(n))+list(map(int,rng.choice(np.arange(n,len(gens)),size=min(16,len(gens)-n),replace=False)))
    gens=[gens[i] for i in inds]
    lookup=set(map(tuple,arr))
    for T in gens:
        assert all(tuple(max(tuple(x),tuple(-x))) in lookup for x in arr@T.T)
        assert np.array_equal(T.T@J@T,J)
    print('verified subgroup generators',len(gens),flush=True)
    # action on all labels
    parity=np.arange(4096,dtype=np.int64)
    for T in gens:
        cs=[label(T@H[:,i]) for i in range(12)]
        d=np.zeros(4096,np.int64)
        for i,c in enumerate(cs):d^=((parity>>i)&1)*c
        assert len(set(d))==4096;maps.append(d)
    # exact inverses from metric (or SymPy) and pair symmetric basis.
    inverses=[np.array(Matrix(T.tolist()).inv(),np.int64) for T in gens]
    ij=list(combinations_with_replacement(range(12),2));ix=np.array([i for i,j in ij]);jx=np.array([j for i,j in ij])
    def act(T):
        # Row of output coords for input symmetric basis component.
        a=T[ix[:,None],ix[None,:]]*T[jx[:,None],jx[None,:]]
        b=T[ix[:,None],jx[None,:]]*T[jx[:,None],ix[None,:]]
        return a+b*(ix!=jx)
    def orbit(base):
        reps={base:(Id,Id)};todo=deque([base])
        while todo:
            a=todo.popleft();Ta,Ia=reps[a]
            for T,I,d in zip(gens,inverses,maps):
                b=int(d[a])
                if b not in reps:reps[b]=(T@Ta,Ia@I);todo.append(b)
        return reps
    # Use stabilizer constraints for a subset of Schreier generators until
    # the modular rank no longer needs more. Every such constraint is a
    # true constraint, so an upper bound holds even without all generators.
    # Verify the exact nullspace against all Schreier generators regardless.
    todo={0}|set(map(int,labels))|set(cls);allrows=[];summ=[];spaces={};centers={};orbits={}
    EI=np.eye(78,dtype=np.int64)
    while todo:
        base=min(todo);reps=orbit(base);members=sorted(todo&reps.keys())
        cons=np.zeros((0,78),np.int64);seen=set();rank=0;stab=[]
        for a,(Ta,Ia) in reps.items():
            for T,d in zip(gens,maps):
                b=int(d[a]);K=reps[b][1]@T@Ta
                key=K.tobytes()
                if key in seen:continue
                seen.add(key);assert label(K@H@((base>>np.arange(12))&1))==base
                W=act(K)-EI;stab.append(W)
                if rank!=78:
                    A=np.vstack([cons,W]);ixs=pivots(A)
                    if len(ixs)>rank:
                        rank=len(ixs);cons=A[ixs]
        null=Matrix(cons.tolist()).nullspace()
        assert len(null)==78-rank
        # Scale to integer columns. Check all constraints independently.
        from math import lcm
        Z=np.array([[int(y*lcm(*[int(x.q) for x in c])) for y in c] for c in null],np.int64).T
        assert all(np.all(W@Z==0) for W in stab)
        for a in members:
            T,I=reps[a];spaces[a]=(act(T)@Z).T;centers[a]=base
        orbits[base]=members
        todo.difference_update(members)
        summ.append((base,len(reps),len(members),len(null),len(stab)))
        print('orbit',hex(base),'size',len(reps),'singular members',len(members),'fixed dimension',len(null),'stabilizer matrices',len(stab),flush=True)
    print('all singular residue orbits',len(summ),'covered',len(spaces),flush=True)
    def bound(V):
        return full_rank(np.vstack([spaces[x] for x in sorted(V)]))
    assert len(spaces)==2080
    print('first frame bound', bound(V),flush=True)
    # By subgroup covariance, each central residue orbit has the same
    # context rank. All original first-collision frames are complete classes.
    for base,members in orbits.items():
        hit=sorted(set(members)&cls.keys())
        if not hit:continue
        assert len(hit)==len(members)
        w=hit[0];F=np.array(sorted(cls[w]),np.int64)
        Hh={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
        B=independent_w(w,Hh);V1=set(spans(B))
        print('first collision orbit representative',hex(w),'frames',len(hit),'all-length rank upper bound',bound(V1),flush=True)
    # Test the 12 stratum witnesses from the previous exhaustive context
    # enumeration, which need not themselves be first-collision frames.
    records=json.loads((R/'checkpoint20/all_contexts.json').read_text())['rows']
    for rec in records:
        B=[int(x,16) for x in rec['witness']]
        print('arbitrary context stratum',rec['probes'],rec['plateau'],rec['signatures'],'all-length rank upper bound',bound(set(spans(B))),flush=True)
    # Save exact fixed-space spanning vectors for independent audit
    out=dict(generators=[T.tolist() for T in gens],orbits={hex(k):list(map(hex,v)) for k,v in orbits.items()},fixed_spaces={hex(k):v.tolist() for k,v in spaces.items()})
    dest=Path(__file__).parent/'stabilizer_spaces.json'
    dest.write_text(json.dumps(out,separators=(',',':'))+'\n')


if __name__=='__main__':main()
