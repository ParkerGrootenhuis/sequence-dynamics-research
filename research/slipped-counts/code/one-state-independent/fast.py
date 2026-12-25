# Parts 2-3 again with a different, cheaper choice of H and of the split (both are free choices, so the bounds are equally valid):
#  H   : Markov lift.  d_{K+1} = Lam d_K + pi  =>  d_K = G'(E (d_{K+1} - Lam P d_{K+1}) + nu),  G' = (1 - A - E Lam)^-1
#  split in c: remove, one length at a time, what depends on shorter windows, by conditional averages under the stored law
#  split in v: double alternating difference as before
import numpy as np, sys, time, pickle, os
import numba as nb
nb.set_num_threads(2)
from scipy.sparse import csr_matrix, vstack, hstack, identity
from scipy.optimize import linprog
@nb.njit(parallel=True,fastmath=False)
def cond(F,idx,w,n):
    out=np.zeros((F.shape[0],n))
    for r in nb.prange(F.shape[0]):
        for c in range(F.shape[1]): out[r,idx[c]]+=w[c]*F[r,c]
    return out
@nb.njit(parallel=True)
def pure(F,e0,eK,e0K,suf,pre,mid):
    s=np.zeros((nb.get_num_threads(),F.shape[1]))
    for r in nb.prange(F.shape[0]):
        t=nb.get_thread_id()
        for c in range(F.shape[1]): s[t,c]+=abs(F[r,c]-e0[r,suf[c]]-eK[r,pre[c]]+e0K[r,mid[c]])
    out=np.zeros(F.shape[1])
    for t in range(s.shape[0]): out+=s[t]
    return out
@nb.njit(parallel=True)
def gather(Zc,Zd,zx,Ac,Ad,Bc,Bd,g,out,coef):
    n=Ac.shape[0]
    for r in nb.prange(Zc.shape[0]):
        for c in range(n):
            x=Zc[r,Ac[c]]+Zd[r,Ad[c]]
            if Bc[c]>=0: x+=Zc[r,Bc[c]]+Zd[r,Bd[c]]-zx[r]
            out[r,c]+=coef*x/g
class F:
    def __init__(s,K,stem='t'):
        f=open(f'{stem}{K}.op','rb'); s.K,s.nc,s.nd,s.nc1=[int(x) for x in np.fromfile(f,'i4',4)]; K=s.K; s.N=N=s.nc+s.nd; nc=s.nc
        L=np.fromfile(f,'f8',N*N).reshape(N,N); E=csr_matrix(np.fromfile(f,'f8',nc*s.nc1).reshape(nc,s.nc1)); s.x=np.fromfile(f,'f8',N); s.x1=np.fromfile(f,'f8',s.nc1); s.wc=np.fromfile(f,'i4',nc); s.wd=np.fromfile(f,'i4',s.nd); s.w1=np.fromfile(f,'i4',s.nc1)
        gam=L[nc:].sum(0); s.g=gam@s.x/2; s.Es=E/s.g
        # word lists of counts of length j=K+1..K-3 and their prefix/suffix maps
        s.W={K+1:s.w1,K:s.wc}; s.X={K+1:s.x1,K:s.x[:nc]}
        for j in range(K-1,K-4,-1): u,inv=np.unique(s.W[j+1]//3,return_inverse=True); s.W[j]=u; s.X[j]=np.bincount(inv,s.X[j+1],len(u))
        s.pre={j:np.searchsorted(s.W[j-1],s.W[j]//3) for j in range(K-2,K+2)}; s.suf={j:np.searchsorted(s.W[j-1],s.W[j]%3**(j-1)) for j in range(K-2,K+2)}
        s.rw={j:s.X[j]/s.X[j-1][s.pre[j]] for j in s.pre}; s.lw={j:s.X[j]/s.X[j-1][s.suf[j]] for j in s.pre}
        # lift Lam: S_K -> S_{K+1}
        n1=s.nc1; j=np.arange(n1); k=K+1; mid=s.suf[K][s.pre[k]]; s.mid1=mid
        Pp=csr_matrix((np.ones(n1),(s.pre[k],j)),shape=(nc,n1)); s.P=Pp
        a=csr_matrix((s.rw[k],(j,s.pre[k])),shape=(n1,nc)); b=csr_matrix((s.lw[k],(j,s.suf[k])),shape=(n1,nc)); M1=csr_matrix((np.ones(nc),(s.pre[K],np.arange(nc))),shape=(len(s.W[K-1]),nc)); lm=s.X[K][s.pre[k]]/s.X[K-1][mid]; rm=s.X[K][s.suf[k]]/s.X[K-1][mid]
        cc=csr_matrix((lm*rm,(j,mid)),shape=(n1,len(s.W[K-1])))@M1; s.Lam=a+b-cc
        A=(L-np.outer(s.x,gam))/s.g; del L; EL=(s.Es@s.Lam).toarray(); A[:nc,:nc]+=EL; del EL
        IA=np.eye(N)-A; G=np.linalg.inv(IA); s.resG=np.abs(G@IA-np.eye(N)).sum(0).max(); del IA,A; s.G=G
        f=np.memmap(f'{stem}{K}.pair',dtype='i4',mode='r').reshape(4,s.nd,n1); s.pair=[np.array(f[i]) for i in range(4)]
        s.stat=vstack([csr_matrix((np.ones(n1),(s.pre[k],j)),shape=(nc,n1))-csr_matrix((np.ones(n1),(s.suf[k],j)),shape=(nc,n1)),csr_matrix(np.ones((1,n1)))]).tocsr()
        s.p2=s.pre[K-1][s.pre[K][s.pre[K+1]]] ; m=len(s.W[K-2]); s.Aeq=vstack([hstack([s.stat,csr_matrix((nc+1,2*m))]),hstack([csr_matrix((np.ones(n1),(s.p2,j)),shape=(m,n1)),-identity(m),identity(m)])]).tocsr(); s.beq=np.r_[np.zeros(nc),1,s.X[K-2]]; s.m=m
        s.pos=[(s.w1//3**(3-i))%3**(K-2) for i in range(4)]; s.pos=[np.searchsorted(s.W[K-2],p) for p in s.pos]
    def rows(s,kind,n):
        K=s.K; 
        if kind=='a': w=s.wc//3**(K-n); u,inv=np.unique(w,return_inverse=True); return csr_matrix((np.ones(s.nc),(inv,np.arange(s.nc))),shape=(len(u),s.N))
        w=s.wd//3**(K-n); u,inv=np.unique(w,return_inverse=True); return csr_matrix((np.ones(s.nd),(inv,s.nc+np.arange(s.nd))),shape=(len(u),s.N))
    def lin(s,Z):
        # columns of Z E (1 - Lam P), then average out what vanishes on stationary differences (one balancing step)
        Y=(s.Es.T@Z[:,:s.nc].T).T; M=Y-((s.P.T@(s.Lam.T@Y.T)).T); return np.abs(M).sum(0)
    def splitc(s,Fm):
        """|T11| as a function of the K+1 word, and the part left on K-2 words"""
        tot=0; emb=np.arange(s.nc1); F0=Fm
        for j in range(s.K+1,s.K-2,-1):
            e0=cond(F0,s.suf[j],s.lw[j],len(s.W[j-1])); eK=cond(F0,s.pre[j],s.rw[j],len(s.W[j-1])); e0K=cond(eK,s.suf[j-1],s.lw[j-1],len(s.W[j-2])); mid=s.suf[j-1][s.pre[j]]
            tot=tot+pure(F0,e0,eK,e0K,s.suf[j],s.pre[j],mid)[emb]; F0=e0+eK-0.5*(e0K[:,s.suf[j-1]]+e0K[:,s.pre[j-1]]); emb=s.pre[j][emb]
        return tot,F0
    def T4(s,Z,js,coefs):
        o=np.zeros((Z.shape[0],s.nc1)); zx=Z@s.x
        for j,c in zip(js,coefs): gather(s.Zc,s.Zd,zx,s.pair[0][j],s.pair[1][j],s.pair[2][j],s.pair[3][j],s.g,o,c)
        return o
    def quad(s,Z,want_nk=True):
        K=s.K; s.Zc=np.ascontiguousarray(Z[:,:s.nc]); s.Zd=np.ascontiguousarray(Z[:,s.nc:]); mid=(s.wd//3)%3**(K-2); xl=s.wd//3**(K-1); yl=s.wd%3; blk={t:np.flatnonzero(mid==t) for t in np.unique(mid)}; f=[]; kn=0
        for t,j in blk.items():
            xs=sorted(set(xl[j])); ys=sorted(set(yl[j])); sg=[(1 if xl[i]==xs[0] else -1)*(1 if yl[i]==ys[0] else -1)/4 for i in j]; tot,F0=s.splitc(s.T4(Z,j,sg)); f.append(tot); kn=max(kn,np.abs(F0-np.median(F0,axis=1,keepdims=True)).sum(0).max())
        s_f=np.array(f); f1=[]; kk=0
        if want_nk:
            # mean over digit words is subtracted (a function of c alone vanishes against dV, total 0)
            keys=np.unique(s.wd//3)
            for w in keys:
                co={}
                m=w%3**(K-2); x=w//3**(K-2)            # w as prefix: block m, average over y minus half the block mean
                for i in blk[m]: co[i]=co.get(i,0)+((.5 if xl[i]==x else 0)-.25+.125)
                m=w//3; y=w%3
                for i in blk[m]: co[i]=co.get(i,0)+((.5 if yl[i]==y else 0)-.25+.125)
                tot,F0=s.splitc(s.T4(Z,list(co),list(co.values()))); f1.append(tot); kk=max(kk,np.abs(F0-np.median(F0,axis=1,keepdims=True)).sum(0).max())
        return s_f,kn,np.array(f1),kk
    def sup(s,f,a):
        r=linprog(-np.r_[f,np.zeros(2*s.m)],A_ub=csr_matrix(np.r_[np.zeros(s.nc1),np.ones(2*s.m)][None]),b_ub=[a],A_eq=s.Aeq,b_eq=s.beq,bounds=(0,None),method='highs'); assert r.status==0,r.message; return -r.fun
    def two(s,Fs,a,lp=True):
        """max over rows of  E_C0 f + sup_C E_C f ; lp=False uses only the word-by-word bound"""
        Fs=np.atleast_2d(Fs); a=min(a,2.); ub=[]
        for f in Fs:
            best=f.max()
            for p in s.pos: M=np.full(s.m,-1.); np.maximum.at(M,p,f); best=min(best,M@s.X[s.K-2]+a/2*(M.max()-M.min()))
            ub.append(f@s.x1+best)
        ub=np.array(ub)
        if not lp: return ub.max()
        top=0
        for i in np.argsort(-ub):
            if ub[i]<=top: break
            top=max(top,Fs[i]@s.x1+s.sup(Fs[i],a))
        return top
if __name__=='__main__':
    for K in [int(z) for z in sys.argv[1:]]:
        t0=time.time(); s=F(K); print(f'K={K}: residual of the inverse {s.resG:.1e}  ({time.time()-t0:.0f}s)',flush=True); a={4:.0464,5:.0419,6:.0067,7:.0095,8:.02,9:.02}[K]
        for kind,n in (('b',K),('a',K-1)):
            Z=np.ascontiguousarray(s.rows(kind,n)@s.G); d=s.lin(Z); t1=time.time(); f,kn,f1,kk=s.quad(Z,want_nk=K<8); print(f'   {kind}_{n}: lin two-sided {s.two(d,a):.5f} largest column {d.max():.5f} | nn {s.two(f,a):.4f} (word by word {s.two(f,a,False):.4f}) kn {kn:.3f} nk {s.two(f1,a) if len(f1) else -1:.3f} kk {kk:.3f} | |Z| counts {np.abs(Z[:,:s.nc]).sum(0).max():.2f} digits {np.abs(Z[:,s.nc:]).sum(0).max():.2f}  ({time.time()-t1:.0f}s)',flush=True)
