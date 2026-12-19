"""Audit only. The direct CP22 formula is used here, never in construction."""
from closure_exchange import *
from constructor import Triality,descriptors,Six,canon
from griess import inner,product,scaled_prod as reference_product
from griess_family import product as constructed_product, PARAM
from random import Random
from fractions import Fraction as Q
import json,time

def make_gauge(J,old):
    # Match only the seed directions to determine the unique gauge.
    constraints=[]
    for x,p,j,s in J.seed:
        k=T(j,x);a=J.sparse(k);b=old.sparse(k)
        assert a.keys()==b.keys() and len(a)==1
        constraints.append((x,int(next(iter(a.values()))!=next(iter(b.values())))))
    solutions=[b for b in J.labels if all(parity(b&x)==v for x,v in constraints)]
    assert len(solutions)==1
    return solutions[0]

def char(k):
    return 0 if k[0]==0 else (k[1]&MASK if k[0]==1 else k[2])

def audit(J,old,full=True):
    B=J.B;g=make_gauge(J,old)
    cnt=Counter();nonzero=0;steps=0
    for k in B.keys:
        got=J.sparse(k);phase=(-1)**parity(g&char(k))
        assert got=={l:c*phase for l,c in old.sparse(k).items()},(k,got,phase)
        assert all(char(l)==char(k) for l in got)
        cnt[k[0]]+=1;nonzero+=len(got)
    print('ALL columns',dict(cnt),'nonzero entries',nonzero,'gauge',hex(g),flush=True)
    # Explicit blockwise metric and involution; no old formula in this check.
    if full:
        total=0;negative=0
        for x in J.labels:
            K=([A(i,j) for i in range(J.n) for j in range(i,J.n)] if x==0 else [])+[L(p) for p in B.byshift.get(x,[])]+[T(i,x) for i in range(J.n)]
            pos={k:i for i,k in enumerate(K)}
            M=np.zeros((len(K),len(K)),np.int64)
            for j,k in enumerate(K):
                for l,c in J.sparse(k).items():M[pos[l],j]=c
            assert np.array_equal(M@M,64*np.eye(len(K),dtype=np.int64))
            w=np.array([inner(B,{k:1},{k:1}) for k in K],np.int64)
            assert np.array_equal(w[:,None]*M,M.T*w[None,:])
            total+=len(K);negative+=(8*len(K)-int(np.trace(M)))//16
        print('metric and involution exactly verified for',total,'columns; negative rank',negative,flush=True)
    return g,dict(cnt),nonzero

def independent_pairs(J):
    B=J.B;count=0;bad=0
    for x in J.labels:
        if not J.odd(x):continue
        a={describe(B,L(p),J.n):p for p in B.byshift[x]}
        b={describe(B,T(i,x),J.n):i for i in range(J.n)}
        assert len(a)==len(b)==J.n and a.keys()==b.keys()
        count+=len(a);bad+=J.n*(J.n-1)
    print('diagonal descriptions bijective for',count,'odd pairs; incorrect candidate pairings rejected',bad,flush=True)
    return count,bad

def alternate_witnesses(J,limit=2):
    """Recover an additional distinct product witness for each final shell line."""
    B=J.B
    odd_lines=[p for x,_,_,_ in J.seed for p in B.byshift[x]]
    S={x for x,_,_,_ in J.seed}
    odd_lines += [p for x in J.labels if J.odd(x) and x not in S for p in B.byshift[x]]
    tested=0;fallback=0
    for p,(q,r) in J.shell_witness.items():
        k=L(p);base=J.sparse(k)
        for other in odd_lines:
            rr=other^p
            if other not in (q,r) and rr in B.shell and abs(sum(a*b for a,b in zip(B.shell[other],B.shell[rr])))==16:
                a,b=J.compared_product(L(other),L(rr))
                assert set(a)=={k} and divide(b,a[k])==base
                tested+=1
                break
        else:fallback+=1
    assert fallback==0
    print('independent second product witnesses agree for',tested,'shell lines',flush=True)
    return tested

def sampled_products(J):
    R=Random(23);B=J.B
    def image(v):
        d=defaultdict(Q)
        for k,c in v.items():
            for l,b in J.sparse(k).items():d[l]+=Q(c*b,8)
        return {k:c for k,c in d.items() if c}
    pools=[[k for k in B.keys if k[0]==i] for i in range(3)]
    total=nonzero=0
    for i in range(3):
        for j in range(i,3):
            for trial in range(60):
                k=R.choice(pools[i]);l=R.choice(pools[j])
                if i==j==1 and trial<30:
                    v=B.shell[k[1]]
                    while abs(sum(a*b for a,b in zip(v,B.shell[l[1]])))!=16:l=R.choice(pools[j])
                a,b={k:1},{l:1}
                orig=product(B,a,b);assert orig==constructed_product(B,a,b)
                assert image(orig)==constructed_product(B,image(a),image(b))==product(B,image(a),image(b))
                total+=1;nonzero+=bool(orig)
    print('product checks',total,'nonzero',nonzero,flush=True)
    return total,nonzero

def wrong_triangle(J):
    # Incorrect triangle sign passes backtracking but fails the comparison
    # of two paths arriving at the same endpoint. No reference formula used.
    from sympy import sympify
    r=[str(sympify(f).subs(K,-1)) for _,f in J.triangle_certificate['witnesses']]
    assert r[0]=='0' and r[1]!='0'
    print('wrong triangle residuals',r,flush=True)
    return r

def wrong_dependent_sign(J):
    # An independent sign may be chosen freely; one dependent sign may not.
    B=J.B
    x=J.seed[0][0];u=J.seed[1][0];v=J.seed[2][0]
    y=x^u;z=y^v
    assert z not in {s[0] for s in J.seed} and J.odd(z)
    p=L(J.seed[2][1]);k=T(0,y)
    a,b=J.compared_product(p,k)
    expected=defaultdict(int)
    for m,c in a.items():
        for l,d in J.sparse(m).items():expected[l]+=c*d
    assert clean(expected)==b and b and all(char(m)==z for m in a)
    # Reverse the sign at z alone; both sides cannot then be equal.
    residual={k:2*c for k,c in b.items()}
    print('dependent sign reversal at',z,'breaks product of',p,k,'nonzero residual entries',len(residual),flush=True)
    return {'label':z,'input':[p,k],'first_residual':next(iter(residual.items())),'nonzero_entries':len(residual)}

if __name__=='__main__':
    t=time.perf_counter();B=Algebra();old=Triality(B)
    J=ClosureExchange(B,verbose=True)
    g,cnt,nz=audit(J,old)
    pairs,bad=independent_pairs(J)
    witnesses=alternate_witnesses(J)
    samples=sampled_products(J)
    dep=wrong_dependent_sign(J)
    stats={'seed':J.seed,'trace':J.trace,'local_coefficients':J.local_certificate,'triangle':J.triangle_certificate,'normalized_parameters':{str(k):str(B.parameters[k]) for k in PARAM},'inverse_relations':[[list(k),v] for k,v in J.inverse_relations.items()],'plateau':[J.h,J.m],'image_counts':cnt,'nonzero_entries':nz,'search_checks':J.search_checks,'max_search':J.max_search,'inverse_degrees':dict(J.inverse_degrees),'default_gauge':g,'pairs':pairs,'wrong_pairs':bad,'second_witnesses':witnesses,'sampled_products':samples,'dependent_sign_failure':dep}
    # Nonconstant sign choice, freshly reconstruct every output.
    J2=ClosureExchange(B,seed_signs=[(-1)**(i.bit_count()%2) for i in range(len(J.seed))])
    g2,_,_=audit(J2,old,False)
    assert g2!=g
    stats['second_gauge']=g2
    stats['wrong_triangle_failure']=wrong_triangle(J)
    stats['elapsed_seconds']=time.perf_counter()-t
    (Path(__file__).parent/'closure_certificate.json').write_text(json.dumps(stats,indent=2)+'\n')
    print('all verification completed',stats['elapsed_seconds'],'seconds',flush=True)
