"""Rungs of the ladder with guaranteed error bounds. See ../LADDER.md.

  python3 limit_ladder.py ROUNDS n [n ...]     e.g. 25 3 4 5 6 7  (a minute), 14 8 (40 s), 5 9 (3 min, 5 GB)
ROUNDS is the number of tries at a good correction H; any H is valid, more rounds give smaller bounds.
Memory grows about sixfold per n: expect some 30 GB for n = 10. Written for this repository.

Claim for one n: let X, Y be two steady states whose laws of n+1 counts and n digits, and growths, have an average within
ETA (l1 distance) of the stored numbers. Then  max(|dC_n|, |dV_n|) <= c * |dC_(n+1)|  for their differences.
Exact identity used:  g*d + dg*X = B(dC, V) + B(C, dV)   with g, X=(C,V) the averages of the two states.
All floating-point errors are bounded: a product of k terms has error at most 1.1*k*2^-53*(sum of absolute values).
"""
import sys,time
import numpy as np,slip_limit as sl
U=2.0**-53
gam=lambda k:1.1*k*U
def possible(n):
    """A set of n-words of counts that contains every n-word any steady state can have (exact, combinatorial)."""
    ok=np.ones(9,bool)                          # words of length 2
    for m in range(2,n+1):
        w=np.arange(3**m);S=ok if m==2 else ok[w//3]&ok[w%3**(m-1)]
        e=np.arange(3**(m+1));cand=np.nonzero(S[e//3]&S[e%3**m])[0]
        a=np.unique(sl.transitions(cand[:,None]//sl.code(m+1)%3,m)[2]) if m<=7 else None
        if a is not None:
            T=np.zeros(3**m,bool);T[a]=True;S&=T
        ok=S
    return np.nonzero(ok)[0]
def need_counts(c,v,ins,n):
    N=len(c);size=np.zeros(N,int);need=np.zeros(N,int)
    for j in range(n):
        if not(ins and j==0):
            size+=1;need[(size==n)&(need==0)]=j+2
        if j<n-1:
            e=(c[:,j+1]!=v[:,j])&(c[:,j+1]!=v[:,j+1]);size=size+e;need[(size==n)&(need==0)&e]=j+2
    return need
def build(n):
    K=8;C,V,L=sl.steady(K);k=K;d=np.zeros(3**k);d[(sl.digit_words(k)*sl.code(k)).sum(1)]=V
    while k<n+1:C=sl.extend(C);d=sl.extend(d);k+=1
    C=C.reshape(3**(n+1),-1).sum(1);W=sl.digit_words(n);wk=(W*sl.code(n)).sum(1);V=d.reshape(3**n,-1).sum(1)[wk]
    s1=possible(n+1);s0=np.unique(np.r_[s1//3,s1%3**n]);Cs=C[s1];lost=C.sum()-Cs.sum()
    nC,nV=len(s0),len(V);N=nC+nV;p0=np.searchsorted(s0,s1//3);rep=np.zeros(len(s1),bool);rep[np.unique(p0,return_index=True)[1]]=True
    c=s1[:,None]//sl.code(n+1)%3;A=np.zeros((N,N));E=np.zeros((N,len(s1)));terms=0
    out=set()
    for a0 in range(0,len(c),max(1,250000//nV)):
        part=c[a0:a0+max(1,250000//nV)];cc=np.repeat(part,nV,0);vv=np.tile(W,(len(part),1));ii=np.arange(len(cc))
        for ins in(0,1):
            ok,cn,dg=sl.runs(cc,vv,ins,n);full=(need_counts(cc,vv,ins,n)==n+1)[ok];ci=a0+ii[ok]//nV;vi=ii[ok]%nV
            key=(cn[ok]*sl.code(n)).sum(1);a=np.searchsorted(s0,key).clip(max=nC-1);good=s0[a]==key
            b=nC+np.searchsorted(wk,(dg[ok]*sl.code(n)).sum(1))
            # an output word outside the possible set carries no difference: leave it out of the C part (counted in the mass below)
            for t,m in((a,good),(b,np.ones(len(b),bool))):
                np.add.at(A,(t[m],nC+vi[m]),Cs[ci[m]]/L)
                q=m&full;np.add.at(E,(t[q],ci[q]),V[vi[q]]/L)
                q=m&~full&rep[ci];np.add.at(A,(t[q],p0[ci[q]]),V[vi[q]]/L)
    # mass of the output, read from the digit part (every start gives one digit word)
    X=np.r_[np.bincount(p0,Cs,nC),V];ma=A[nC:].sum(0);me=E[nC:].sum(0)
    A-=np.outer(X,ma);E-=np.outer(X,me)
    return A,E,nC,nV,L,lost,s0,s1
one=lambda M:np.abs(M).sum(0).max()
def rung(n):
    t=time.time();A,E,nC,nV,L,lost,s0,s1=build(n);N=nC+nV
    nA,nE=one(A)*(1+1e-9),one(E)*(1+1e-9)
    # entries are sums of at most 3^(n+1)*2 products, plus one outer product: entrywise error (col sum) below
    kterms=2*3**(n+1);eA=gam(kterms+4)*(3*nA+12);eE=gam(kterms+4)*(3*nE+12)
    M=-A;del A;M[np.arange(N),np.arange(N)]+=1
    Q=np.linalg.inv(M);nQ=one(Q)*(1+1e-9);nM=1+nA
    F=Q@M;F[np.arange(N),np.arange(N)]-=1;eps=one(F)+gam(N+2)*nQ*nM;del F
    assert eps<.5;inv=nQ/(1-eps)                                  # |(1-A)^-1| for the stored A
    R=Q@E;Res=M@R;Res-=E;res=one(Res)+gam(N+2)*nM*one(R)*(1+1e-9);del Res,E,M,Q
    # A difference of stationary laws has equal sums over words with the same first n and the same last n letters, and total 0.
    # So subtracting H*S from R changes nothing, for ANY stored matrix H. Choose H by reweighted least squares to make columns small.
    nR=one(R)*(1+1e-9);pr=np.searchsorted(s0,s1//3);su=np.searchsorted(s0,s1%3**n);raw=max(np.abs(R[:nC]).sum(0).max(),np.abs(R[nC:]).sum(0).max())
    import scipy.sparse as sp,scipy.linalg as sla
    k1=len(s1);r1=np.arange(k1);S=sp.csr_matrix((np.r_[np.ones(k1),-np.ones(k1),np.ones(k1)],(np.r_[pr,su,np.full(k1,nC)],np.r_[r1,r1,r1])),(nC+1,k1))
    w=np.ones(len(s1));best=None
    for it in range(ITER):
        G=((S.multiply(w))@S.T).toarray();G[np.arange(len(G)),np.arange(len(G))]+=1e-9;H=sla.solve(G,S@(R*w).T,assume_a='pos',overwrite_a=True,overwrite_b=True).T
        D=R-(S.T@H.T).T;cs=np.maximum(np.abs(D[:nC]).sum(0),np.abs(D[nC:]).sum(0));m=cs.max()
        if best is None or m<best[0]:best=(m,H)
        w*=(cs/m)**1.0;w/=w.mean()
    H=best[1];del D;D=R-H[:,pr];D+=H[:,su];D-=H[:,-1:];rH=4*U*(nR+3*one(H))*1.01;R=D;del D
    cC=np.abs(R[:nC]).sum(0).max();cV=np.abs(R[nC:]).sum(0).max();c0=max(cC,cV)*(1+1e-9)+rH
    # stored -> exact stored formula -> true averages within ETA
    def bound(eta):
        lam=L-eta;gA=(12*eta)/lam+eta/lam*nA*1.01+eA;gE=(12*eta)/lam+eta/lam*nE*1.01+eE
        k=inv*gA
        if k>=.9:return 9.
        inv2=inv/(1-k);return c0+inv*res+inv2*(gA*(nR+inv*res)+gE)
    lo,hi=0.,1.
    for _ in range(60):
        m=(lo+hi)/2
        if bound(m)<1:lo=m
        else:hi=m
    print('n',n,'size',N,'inputs',len(s1),'| without balance %.3f'%raw,'| counts %.4f digits %.4f'%(cC,cV),'| proved bound %.6f'%bound(0.),'| |inverse| <= %.2f'%inv,'residual %.0e eps %.0e'%(res,eps),'| below 1 for all pairs within %.2e'%lo if bound(0.)<1 else '| not below 1','| %ds'%(time.time()-t),flush=True)
    return bound(0.)<1
if __name__=='__main__':
    ITER=int(sys.argv.pop(1));bad=[n for n in map(int,sys.argv[1:]) if not rung(n)]
    print('all rungs proved below 1' if not bad else 'NOT below 1: %s'%bad);sys.exit(bool(bad))
