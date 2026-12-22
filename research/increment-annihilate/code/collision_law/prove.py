"""Automaton proof that the next collision after state i is the claimed one, for ALL H=2^m >= H0.
Enumerates every (j,k) with  F_j = 1 on [k,k+H+1]  and  F_{j+1}(k+H+2)=1,  by reading bits of (J,k)
least significant first.  Decimation: X^s-parity parts of p(X,Y)(1+X)^bit, Y=X^H untouched."""
import sys,json
from functools import lru_cache
from fractions import Fraction as Fr
W=40      # window for exact tracking of low parts
D0=7      # depth to which low parts are tracked exactly (2^D0 > 2W)
HT=8
def evenodd(x):
    e=o=0;i=0
    while x:
        e|=(x&1)<<i;o|=(x>>1&1)<<i;x>>=2;i+=1
    return e,o
evenodd=lru_cache(None)(evenodd)
@lru_cache(None)
def split(p,rho):
    q=tuple(c^(c<<1) for c in p) if rho else p
    E=tuple(evenodd(c)[0] for c in q);O=tuple(evenodd(c)[1] for c in q)
    out=[]
    for z in(E,O):
        m=0
        for c in z:m|=c
        if not m:out.append(None);continue
        s=(m&-m).bit_length()-1
        out.append((tuple(c>>s for c in z),s))
    return tuple(out)
def step(obl,rho,kap):
    """obl: frozenset of (p,h1,d1,h2,d2): p(X,X^H)(1+X)^J is all ones on [k+h1H+d1, k+h2H+d2]"""
    long={};pt=set()
    for p,h1,d1,h2,d2 in obl:
        sp=split(p,rho)
        for s in(0,1):
            a=-((-(kap+d1-s))//2);b=(kap+d2-s)//2
            if h1==h2 and a>b:continue
            if sp[s] is None:return None
            q,sh=sp[s];a-=sh;b-=sh
            if h1==h2:pt.add((q,h1,a,h2,b))
            else:
                assert b-a>-HT                       # long window nonempty at every remaining level
                if q in long:
                    u=long[q];assert max(a,u[0])<=min(b,u[1])+HT+1   # windows overlap or touch
                    long[q]=(min(a,u[0]),max(b,u[1]))
                else:long[q]=(a,b)
    for q,(a,b) in long.items():pt.add((q,0,a,1,b))
    return frozenset(pt)
def low(t,depth,bit):
    """tracker: exact int while depth<D0, then ('s',v) small / ('t',v) = 2^n-v / 'm' """
    if depth<D0-1:return t|(bit<<depth)
    if depth==D0-1:
        v=t|(bit<<depth);n=1<<D0
        return ('s',v) if v<=W else ('t',n-v) if n-v<=W else 'm'
    if t=='m':return t
    if bit==0:return t if t[0]=='s' else 'm'
    return t if t[0]=='t' else 'm'
def closure(init):
    levels=[{(init,0,0)}];cur=levels[0];n=0
    while n<D0:
        nxt=set()
        for o,a,b in cur:
            for r in(0,1):
                for k in(0,1):
                    q=step(o,r,k)
                    if q is not None:nxt.add((q,low(a,n,r),low(b,n,k)))
        levels.append(nxt);cur=nxt;n+=1
    allst=set(cur);todo=cur
    while todo:
        nxt=set()
        for o,a,b in todo:
            for r in(0,1):
                for k in(0,1):
                    q=step(o,r,k)
                    if q is not None:nxt.add((q,low(a,D0,r),low(b,D0,k)))
        todo=nxt-allst;allst|=nxt
    return levels[:D0],allst
def rowsat(obl,jmax,kmax):
    """all (J',k') with obligations true at H'=HT"""
    L=(kmax+3*HT+200)
    cur=None;M=(1<<L)-1
    polys=[]
    for p,h1,d1,h2,d2 in obl:
        assert kmax+h2*HT+d2<L
        x=0
        for a,c in enumerate(p):x^=c<<(a*HT)
        polys.append([x&M,h1*HT+d1,h2*HT+d2])
    full=(1<<(kmax+1))-1
    for J in range(jmax+1):
        ok=full
        for x,lo,hi in polys:
            n=hi-lo+1
            if n<=0:continue
            r=x
            # r bit i = ones on i..i+n-1
            m=1
            while m*2<=n:r&=r>>m;m*=2
            if n>m:r&=r>>(n-m)
            ok&=(r>>lo) if lo>=0 else ((r<<-lo))
            if not ok:break
        while ok:
            b=ok&-ok;yield J,b.bit_length()-1;ok^=b
        for q in polys:q[0]=(q[0]^(q[0]<<1))&M
class Q:      # quadratic in H
    def __init__(s,a,b,c):s.v=(Fr(a),Fr(b),Fr(c))
    def __call__(s,H):return s.v[0]*H*H+s.v[1]*H+s.v[2]
def positive_from(q,H1):
    a,b,c=q
    return a>=0 and 2*a*H1+b>=0 and a*H1*H1+b*H1+c>0
def prove(S,i,H0=HT,verbose=True):
    s,t=S[i],S[i+1];rho=s['rho'];dr=t['rho']-rho
    cells=max(t['rho'],max(a for a,c in s['pts']))+4
    Qs=1
    while (Qs*H0)<cells+4:Qs+=1
    # P*(1+Y)^(-Qs) truncated, J = j-rho H + Qs H >= 0
    Cm=-min(c for a,c in s['pts']) if min(c for a,c in s['pts'])<0 else 0
    mc=max(abs(c) for a,c in s['pts']);p=[0]*(cells+4+(mc+7)//8)
    for a,c in s['pts']:p[a]^=1<<(c+Cm)
    for _ in range(Qs):
        for a in range(1,len(p)):p[a]^=p[a-1]
    m=0
    for c in p:m|=c
    sh=(m&-m).bit_length()-1;p=tuple(c>>sh for c in p);off=Cm-sh
    p1=tuple(c^(c<<1) for c in p)
    init=frozenset([(p,0,off,1,off+1),(p1,1,off+2,1,off+2)])
    levels,st=closure(init)
    jcells=dr+Qs+3+cells//H0;kcells=cells
    if verbose:print(f'  transition {i}->{i+1}: finite states',[len(x) for x in levels],len(st),flush=True)
    claim_seen=0;fams=set();T0=s['T'];T1=t['T']
    def judge_exact(H,J,k):
        nonlocal claim_seen
        j=J+(rho-Qs)*H;b=H+2;tm=H-1-k+j*b+1
        a=T0[0]*H*H+T0[1]*H+T0[2];z=T1[0]*H*H+T1[1]*H+T1[2]
        if tm<=a or tm>z:return
        assert tm==z and j==t['j'][0]*H+t['j'][1] and k==t['k'][0]*H+t['k'][1],('EXTRA exact',H,j,k,tm,a,z)
        claim_seen+=1
    for n,lev in enumerate(levels):
        H=HT<<n
        if H<H0:continue
        for o,a,b in lev:
            for J,k in rowsat(o,jcells*HT,kcells*HT):judge_exact(H,(J<<n)|a,(k<<n)|b)
    exact_n=claim_seen
    H1=HT<<D0
    generic=0
    for o,a,b in st:
        for J,k in rowsat(o,jcells*HT,kcells*HT):
            # J in al*H + [jl,jh], forms (coef of H, const)
            def rng(x,tr):
                if tr=='m':return (Fr(x,HT),W+1),(Fr(x+1,HT),-W-1)
                if tr[0]=='s':return (Fr(x,HT),tr[1]),(Fr(x,HT),tr[1])
                return (Fr(x+1,HT),-tr[1]),(Fr(x+1,HT),-tr[1])
            (jl,jc),(ju,jd)=rng(J,a);(kl,kc),(ku,kd)=rng(k,b)
            jl+=rho-Qs;ju+=rho-Qs
            tm=lambda jj,kk:(jj[0],2*jj[0]+jj[1]+1-kk[0],2*jj[1]-kk[1])
            tmin=tm((jl,jc),(ku,kd));tmax=tm((ju,jd),(kl,kc))
            if tmin==tmax==tuple(T1):
                assert (jl,jc)==tuple(t['j']) and (kl,kc)==tuple(t['k']);generic+=1;continue
            late=tuple(x-y for x,y in zip(tmin,T1));early=tuple(y-x for x,y in zip(tmax,T0))
            if positive_from(late,H1):continue
            if tmax==tuple(T0) or positive_from(early,H1):continue
            raise AssertionError(('UNRESOLVED',a,b,Fr(J,HT),Fr(k,HT),tmin,tmax))
    need=sum(1 for n in range(D0) if (HT<<n)>=H0)
    assert exact_n==need and generic>=1,(exact_n,need,generic)
    return len(st)+sum(map(len,levels))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    S=json.load(open('states.json'));import time
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    from verify_state import check
    for i in range(lo,hi):
        t0=time.time()
        for H0 in(8,16,32,64):
            try:
                n=prove(S,i,H0);check(S,i,H0);print(f'PROVED collision {i+1}: T={S[i+1]["T"]} for all H=2^m >= {H0}; states {n}; {time.time()-t0:.1f}s',flush=True);break
            except AssertionError as e:print('   fails at H0',H0,str(e)[:300],flush=True)
