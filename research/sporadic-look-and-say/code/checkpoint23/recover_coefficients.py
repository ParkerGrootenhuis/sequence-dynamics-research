"""Recover the local product parameters by comparing repeated descriptions."""
from collections import defaultdict
from functools import lru_cache
from sympy import Rational,groebner,solve_poly_system,solve,expand,sympify
from constructor import A,L,T
from griess_family import scaled_prod,weight,PARAM,a,c,d,K,t

def signature(B,k,params):
    return _signature(B,k,tuple(params.items()))

@lru_cache(None)
def _signature(B,k,items):
    params=dict(items);out=[]
    for i in range(B.H.shape[0]):
        v=scaled_prod(B,A(i,i),k,params)
        assert set(v)<={k}
        out.append(v.get(k,0))
    return tuple(out)

def group(B,v,params):
    out=defaultdict(dict)
    for k,m in v.items():out[signature(B,k,params)][k]=m
    return out

def recover_local(B,x):
    """Use diagonal signatures and repeated squares; no target numbers."""
    P={}
    n=B.H.shape[0];cert={}
    # Try all possible matches of one coordinate channel. Solve the
    # polynomial comparisons of its diagonal action with each line.
    v=signature(B,T(0,x),P)
    answers=[]
    for p in B.byshift[x]:
        w=signature(B,L(p),P)
        sol=solve([i-j for i,j in zip(v,w)],[a],dict=True)
        for z in sol:
            answers.append((p,z[a]))
    assert len(answers)==1
    P[a]=answers[0][1]
    # A square on an odd line has nonzero off-diagonal symmetric part.
    # Its swapped square has only fixed diagonal and frame-line components.
    # Thus at least one off-diagonal signature must occur among frame lines.
    # All off-diagonal pairs have the same signature pattern up to coordinates.
    v=signature(B,A(0,1),P)
    options={signature(B,L(p),P) for p in B.byshift[0]}
    roots=set()
    for w in options:
        roots.update(z[t] for z in solve([i-j for i,j in zip(v,w)],[t],dict=True))
    assert len(roots)==1
    P[t]=roots.pop()
    # The squares are identical descriptions of the same matrix directions.
    # Recover every candidate image symbolically and compare across all i.
    base=None;relations=[];norms=[];num=0
    for i in range(n):
        r=T(i,x);sig=signature(B,r,P)
        match=[L(p) for p in B.byshift[x] if signature(B,L(p),P)==sig]
        assert len(match)==1
        p=match[0]
        U=group(B,scaled_prod(B,p,p,P),P)
        V=group(B,scaled_prod(B,r,r,P),P)
        assert set(U)==set(V)
        cur={}
        for s,terms in U.items():
            assert len(terms)==1
            k,f=next(iter(terms.items()))
            cur[k]={l:sympify(n0)/sympify(f) for l,n0 in V[s].items()}
        if base is None:base=cur
        else:
            for k in cur:
                for l in base[k].keys()|cur[k].keys():
                    relations.append(expand(cur[k].get(l,0)-base[k].get(l,0)))
                    num+=1
        for k,v in cur.items():
            norms.append(expand(sum(w*w*weight(B,l) for l,w in v.items())-weight(B,k)))
    equations=set(relations+norms)-{0}
    G=groebner(sorted(equations,key=str),c,d)
    assert G.is_zero_dimensional
    roots=solve_poly_system(list(G),c,d)
    real=[r for r in roots if all(q.is_real for q in r)]
    assert len(real)==2 and set(real)=={real[0],tuple(-q for q in real[0])}
    # Reversing every shell sign conjugates the algebra; orient c positively.
    chosen=next(r for r in real if r[0]>0)
    P[c],P[d]=chosen
    cert={'a':str(P[a]),'t':str(P[t]),'frame_signatures':len(options),'signature_match':answers[0][0],'square_comparisons':num,'norm_comparisons':len(norms),'distinct_equations':len(equations),'square_ideal':list(map(str,G)),'real_roots':[list(map(str,r)) for r in real],'selected':[str(P[c]),str(P[d])]}
    return P,cert
