"""Strengthen symmetry obstruction with verified complex-line reflections.
Work in integral lattice coordinates rather than native Eisenstein coordinates.
Compute exact fixed spaces, then measure orbit bounds for every context.
"""
from pathlib import Path
from itertools import combinations_with_replacement,combinations
from collections import Counter,deque
from math import lcm
import sys,json
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
R=Path(__file__).resolve().parents[1];S=Path(__file__).parent
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19'),str(S)]
from geometry_collisions import native,catalog,independent_w
from all_contexts import spans,hyperbolic,contexts,plateau
from linear_context import full_rank
from compound import pivots
from companion_balance import code

def run():
    arr,labels,G,J,den,m,label,det=native(4,3,5)
    cls,_=catalog(arr,labels,J)
    field,BB,CC=code(4,3,5);bits=lambda b:tuple(v for x in b for v in (x&1,x>>1))
    gs=[bits(field.scale(a,b)) for b in BB for a in (1,2)]
    H=hermite_normal_form(Matrix.hstack(2*Matrix.eye(12),Matrix(gs).T));Hi=H.inv()
    hn=np.array(H,np.int64);Jm=Matrix(J.tolist());Gm=Matrix(G.tolist())
    old=json.loads((S/'stabilizer_spaces.json').read_text())['generators']
    gens=[np.array(Hi*Matrix(T)*H,np.int64) for T in old]
    W=np.kron(np.eye(6,dtype=np.int64),np.array([[0,-1],[1,-1]],np.int64))
    eligible=[];n=12
    for v in arr:
        B=Matrix(np.array([v,W@v]).T.tolist())
        P=B*(B.T*Jm*B).inv()*B.T*Jm
        T=Matrix.eye(12)-2*P
        U=Hi*T*H
        if not all(x.q==1 for x in U):continue
        assert U*U==Matrix.eye(12) and U.T*Gm*U==Gm
        # a nonintegral native transform is necessarily nonmonomial here
        if any(x.q!=1 for x in T):eligible.append(np.array(U,np.int64))
    print('verified nonmonomial integral-lattice reflections',len(eligible),flush=True)
    rng=np.random.default_rng(2121)
    gens.extend(eligible[i] for i in rng.choice(len(eligible),size=min(6,len(eligible)),replace=False))
    I=np.eye(12,dtype=np.int64);inv=[np.array(Matrix(T.tolist()).inv(),np.int64) for T in gens]
    L=np.arange(4096,dtype=np.int64);bits=(L[:,None]>>np.arange(12))&1
    maps=np.array(((bits[None,:,:]@np.array(gens).transpose(0,2,1))%2)@(1<<np.arange(12)),np.uint16)
    for T in gens:assert np.array_equal(T.T@G@T,G)
    ij=list(combinations_with_replacement(range(12),2));ix=np.array([i for i,j in ij]);jx=np.array([j for i,j in ij])
    E=np.zeros((78,12,12),np.int64)
    for k,(i,j) in enumerate(ij):E[k,i,j]=E[k,j,i]=1
    EI=np.eye(78,dtype=np.int64)
    def act(T):return (T@E@T.T)[:,ix,jx].T
    todo={0}|set(map(int,labels))|set(cls);spaces={};orb={}
    while todo:
        base=min(todo);reps={base:(I,I)};queue=deque([base])
        while queue:
            a=queue.popleft();A,Ai=reps[a]
            for T,Ti,d in zip(gens,inv,maps):
                b=int(d[a])
                if b not in reps:reps[b]=(T@A,Ai@Ti);queue.append(b)
        todo.difference_update(reps);orbit=sorted(reps);orb[hex(base)]=list(map(hex,orbit))
        # Accumulate independent rational constraint rows; use a modular
        # rank lower certificate, then verify exact nullspace against *every*
        # Schreier generator. Recompute if a previously missed exact
        # constraint is encountered.
        rows=np.zeros((0,78),np.int64);Z=np.eye(78,dtype=np.int64);seen=set()
        for a,(A,Ai) in reps.items():
            for T,d in zip(gens,maps):
                b=int(d[a]);K=reps[b][1]@T@A
                key=K.tobytes()
                if key in seen:continue
                seen.add(key);C=act(K)-EI
                if np.any(C@Z):
                    U=np.vstack([rows,C]);rows=U[pivots(U)]
                    null=Matrix(rows.tolist()).nullspace()
                    Z=np.array([[int(y*lcm(*[int(x.q) for x in col])) for y in col] for col in null],np.int64).T
                    assert np.all(C@Z==0)
        for a,(A,Ai) in reps.items():
            spaces[a]=(act(A)@Z).T
        print('residue orbit',hex(base),'size',len(reps),'fixed dimension',Z.shape[1],'stabilizer matrices',len(seen),flush=True)
    assert len(spaces)==2080
    # all context orbit bounds
    X,Y,co,iv=hyperbolic(G)
    total={np.sort(iv[spans(B)].astype(np.uint16)).tobytes() for _,B in contexts(6)}
    unseen=set(total);hist=Counter();cert=[]
    pair=(bits@G@bits[labels].T)%2
    while unseen:
        k=unseen.pop();queue=deque([k]);size=1
        F=np.frombuffer(k,np.uint16);rank=full_rank(np.vstack([spaces[int(a)] for a in F]))
        B=[];U={0}
        for a in map(int,F):
            if a not in U:U|={a^b for b in U};B.append(a)
        p=plateau(np.bincount(pair[B].T@(1<<np.arange(6)),minlength=64))
        while queue:
            a=np.frombuffer(queue.popleft(),np.uint16)
            for row in np.sort(maps[:,a],axis=1):
                b=row.tobytes()
                if b in unseen:unseen.remove(b);queue.append(b);size+=1
                else:assert b in total
        hist[rank,bool(p)]+=size
        rec=dict(rank=rank,plateau=bool(p),size=size,basis=list(map(hex,B)),shortest=int(np.count_nonzero(np.isin(labels,F))))
        cert.append(rec)
        print('context orbit',rec,flush=True)
    assert sum(hist.values())==151470 and sum(c for (r,p),c in hist.items() if p)==46170
    print('reflection-enhanced histogram',dict(sorted(hist.items())),'orbit count',len(cert),flush=True)
    (S/'reflection_bound.json').write_text(json.dumps(dict(generators=[T.tolist() for T in gens],residue_orbits=orb,spaces={hex(k):v.tolist() for k,v in spaces.items()},context_orbits=cert),separators=(',',':'))+'\n')
if __name__=='__main__':run()
