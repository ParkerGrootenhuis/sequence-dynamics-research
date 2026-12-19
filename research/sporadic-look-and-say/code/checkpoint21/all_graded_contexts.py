"""All maximal commuting contexts, arbitrary norm-tag pooled probes.
Use verified subgroup orbits from stabilizer.py to compute exact upper bounds.
"""
from pathlib import Path
import sys,json
from collections import Counter,deque
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
R=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19'),str(R/'checkpoint21')]
from geometry_collisions import native
from all_contexts import contexts,hyperbolic,spans,plateau
from linear_context import full_rank
from companion_balance import code

def run():
    arr,labels,G,J,den,m,label,det=native(4,3,5);X,Y,co,inv=hyperbolic(G)
    D=json.loads((Path(__file__).parent/'stabilizer_spaces.json').read_text())
    T=np.array(D['generators'],np.int64)
    spaces={int(k,16):np.array(v,np.int64) for k,v in D['fixed_spaces'].items()}
    field,B,C=code(4,3,5);bits=lambda b:tuple(v for x in b for v in (x&1,x>>1))
    gs=[bits(field.scale(a,b)) for b in B for a in (1,2)]
    H=np.array(hermite_normal_form(Matrix.hstack(2*Matrix.eye(12),Matrix(gs).T)),np.int64)
    L=np.arange(4096,dtype=np.int64)
    maps=[]
    for g in T:
        cs=[label(g@H[:,i]) for i in range(12)]
        a=np.zeros(4096,np.int64)
        for i,c in enumerate(cs):a^=((L>>i)&1)*c
        assert len(set(a))==len(a);maps.append(a.astype(np.uint16))
    maps=np.array(maps)
    # Native coordinates encoded in sorted uint16 byte strings, one per context.
    total={np.sort(inv[spans(B)].astype(np.uint16)).tobytes() for _,B in contexts(6)}
    assert len(total)==151470
    unseen=set(total);hist=Counter();orphist=Counter();res=[];maxr=0
    # Pairing matrix in native basis for plateau test of representatives.
    par=(L[:,None]>>np.arange(12))&1
    pairing=(par@G@par[labels].T)%2
    while unseen:
        k=unseen.pop();todo=deque([k]);size=1
        F=np.frombuffer(k,np.uint16)
        r=full_rank(np.vstack([spaces[int(x)] for x in F]))
        # independent character labels by a basis selected from F
        basis=[];W={0}
        for x in map(int,F):
            if x not in W:W|={x^z for z in W};basis.append(x)
        assert len(basis)==6
        chars=pairing[basis].T@(1<<np.arange(6))
        p=plateau(np.bincount(chars,minlength=64))
        # Orbit calculation with all validated generators.
        while todo:
            a=np.frombuffer(todo.popleft(),np.uint16)
            for row in np.sort(maps[:,a],axis=1):
                b=row.tobytes()
                if b in unseen:unseen.remove(b);todo.append(b);size+=1
                elif b not in total:raise AssertionError('noncontext image')
        hist[(r,bool(p))]+=size;orphist[(r,bool(p))]+=1
        res.append(dict(rank_upper_bound=r,positive_plateau=bool(p),orbit_size=size,basis=list(map(hex,basis))))
        if r>maxr:
            maxr=r;print('new highest upper bound',r,'plateau',p,'orbit size',size,flush=True)
        if len(res)%20==0:print('orbits processed',len(res),'contexts remaining',len(unseen),flush=True)
    assert sum(hist.values())==151470
    assert sum(n for (r,p),n in hist.items() if p)==46170
    print('all contexts rank upper bound / plateau histogram',dict(sorted(hist.items())),flush=True)
    print('number of subgroup orbits in each stratum',dict(sorted(orphist.items())),flush=True)
    (Path(__file__).parent/'all_graded_contexts.json').write_text(json.dumps(dict(orbits=res),indent=2)+'\n')
if __name__=='__main__':run()
