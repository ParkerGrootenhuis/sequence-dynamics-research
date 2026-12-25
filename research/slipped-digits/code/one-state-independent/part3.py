# My own implementation of ONE_STATE parts 2-3, from the text and my derivation. No repository code.
import numpy as np, sys, time
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack, hstack, identity, coo_matrix
from tabcheck import load, pairs
class T:
    def __init__(s,K):
        s.K,s.nc,s.nd,s.nc1,L,E,s.x,s.x1,s.wc,s.wd,s.w1=load(K); s.N=N=s.nc+s.nd; nc=s.nc
        s.g=L[nc:].sum(0)@s.x/2; gam=L[nc:].sum(0); s.gam=gam
        A=(L-np.outer(s.x,gam))/s.g; I=np.eye(N); G=np.linalg.inv(I-A); s.resG=np.abs(G@(I-A)-I).sum(0).max(); s.G=G
        s.R=G[:,:nc]@E/s.g; s.E=E/s.g; s.A=A
        s.pre=np.searchsorted(s.wc,s.w1//3); s.suf=np.searchsorted(s.wc,s.w1%3**K); n1=s.nc1; j=np.arange(n1)
        s.Pp=csr_matrix((np.ones(n1),(s.pre,j)),shape=(nc,n1)); s.Ps=csr_matrix((np.ones(n1),(s.suf,j)),shape=(nc,n1))
        s.S1=vstack([s.Pp-s.Ps,csr_matrix(np.ones((1,n1)))]).toarray(); s.S2=s.Pp.toarray()-s.R[:nc]
        s.pair=pairs(K,s.nd,n1)
        s.w2=np.unique(s.w1//27); s.npos=[np.searchsorted(s.w2,(s.w1//3**(3-i))%3**(K-2)) for i in range(4)]   # the four K-2 windows
        s.C2=np.bincount(s.npos[0],s.x1,len(s.w2))
    def target(s,kind,n):
        # rows of Pi on the N-vector: counts prefix n or digits prefix n
        K=s.K
        if kind=='a': w=s.wc//3**(K-n); u=np.unique(w); P=np.zeros((len(u),s.N)); P[np.searchsorted(u,w),np.arange(s.nc)]=1
        else: w=s.wd//3**(K-n); u=np.unique(w); P=np.zeros((len(u),s.N)); P[np.searchsorted(u,w),s.nc+np.arange(s.nd)]=1
        return P
    def choose(s,P,mu=1e-3,it=6,use2=True):
        # weighted least squares for H, reweighted by column so that the average |column|_1 becomes small
        PR=P@s.R; S=np.vstack([s.S1,s.S2]) if use2 else s.S1; w=np.sqrt(s.x1+1e-9); n1a=s.S1.shape[0]; reg=np.r_[np.full(n1a,1e-9),np.full(S.shape[0]-n1a,mu)]
        wt=w.copy()
        for k in range(it):
            SW=S*wt; M=SW@SW.T; M[np.diag_indices_from(M)]+=reg**2; H=np.linalg.solve(M,SW@(PR*wt).T).T; m=PR-H@S; d=np.abs(m).sum(0); wt=np.sqrt((s.x1+1e-9)/np.maximum(d,1e-3*d.max()+1e-15)); wt*=w.mean()/wt.mean()
        Z=P@s.G+(H[:,n1a:]@s.G[:s.nc] if use2 else 0); return m,d,Z
    def sup(s,f,a):
        # largest average of f over stationary laws on S_{K+1} whose K-2 shares are within a of the stored ones
        n=s.nc1; m=len(s.w2); 
        A=vstack([hstack([csr_matrix(s.Pp-s.Ps),csr_matrix((s.nc,2*m))]),hstack([csr_matrix(np.ones((1,n))),csr_matrix((1,2*m))]),hstack([csr_matrix((np.ones(n),(s.npos[0],np.arange(n))),shape=(m,n)),-identity(m),identity(m)])]).tocsr()
        b=np.r_[np.zeros(s.nc),1,s.C2]; Au=csr_matrix(np.r_[np.zeros(n),np.ones(2*m)][None]); r=linprog(-np.r_[f,np.zeros(2*m)],A_ub=Au,b_ub=[a],A_eq=A,b_eq=b,bounds=(0,None),method='highs'); assert r.status==0,r.message; return -r.fun
    def two(s,f,a): return f@s.x1+s.sup(f,a)
    def Tcol(s,Z,j):
        # columns T(.;c,v_j) for all c
        Ac,Ad,Bc,Bd=[s.pair[i][j] for i in range(4)]; Zc,Zd=Z[:,:s.nc],Z[:,s.nc:]; t=Zc[:,Ac]+Zd[:,Ad]; k=np.flatnonzero(Bc>=0); t[:,k]+=Zc[:,Bc[k]]+Zd[:,Bd[k]]-(Z@s.x)[:,None]; return t/s.g
    def split_setup(s,floor=1e-7):
        # functions of c that, against stationary dC, depend on K-2 windows only (four positions) + those that vanish
        n=s.nc1; m=len(s.w2); D=np.hstack([csr_matrix((np.ones(n),(np.arange(n),s.npos[i])),shape=(n,m)).toarray() for i in range(4)]+[s.S1[:-1].T]); w=np.sqrt(s.x1+floor)
        Q,Rr=np.linalg.qr((D*w[:,None])); 
        U,sv,Vt=np.linalg.svd(D*w[:,None],full_matrices=False); r=(sv>1e-10*sv[0]).sum(); s.U=U[:,:r]; s.V=Vt[:r]/sv[:r,None]; s.w=w; s.m2=m
    def blocks(s):
        # digit words v=(x,m,y): four words for every middle word
        K=s.K; mid=(s.wd//3)%3**(K-2); u=np.unique(mid); out=[]
        for t in u:
            j=np.flatnonzero(mid==t); xs=sorted({s.wd[i]//3**(K-1) for i in j}); ys=sorted({s.wd[i]%3 for i in j}); M=[[None]*2 for _ in range(2)]
            for i in j: M[xs.index(s.wd[i]//3**(K-1))][ys.index(s.wd[i]%3)]=i
            out.append((t,xs,ys,M))
        return out
    def nnkn(s,Z,a2,verbose=False):
        # returns nn, kn, nk, kk (all already divided by the growth)
        K=s.K; nn=kn=0; wk1=np.unique(s.wd//3); F1={}; F0={}; m=s.m2; nout=Z.shape[0]; cand=[]
        for t,xs,ys,M in s.blocks():
            X=[[s.Tcol(Z,M[a][b]) for b in range(2)] for a in range(2)]
            mu=(X[0][0]+X[0][1]+X[1][0]+X[1][1])/4; al=[(X[a][0]+X[a][1])/2-mu for a in range(2)]; be=[(X[0][b]+X[1][b])/2-mu for b in range(2)]; alt=(X[0][0]-X[0][1]-X[1][0]+X[1][1])/4
            def proj(Y): c=(Y*s.w)@s.U; return Y-(c@s.U.T)/s.w, c@s.V   # remainder, coefficients of D
            r,co=proj(alt); f=np.abs(r).sum(0); cand.append((f@s.x1,f))
            g=sum(co[:,i*m:(i+1)*m] for i in range(4)); kn=max(kn,np.abs(g-np.median(g,axis=1,keepdims=True)).sum(0).max())
            for a in range(2):
                key=xs[a]*3**(K-2)+t; r,co=proj(al[a]+mu/2); F1[key]=F1.get(key,0)+r; F0[key]=F0.get(key,0)+sum(co[:,i*m:(i+1)*m] for i in range(4))
            for b in range(2):
                key=t*3+ys[b]; r,co=proj(be[b]+mu/2); F1[key]=F1.get(key,0)+r; F0[key]=F0.get(key,0)+sum(co[:,i*m:(i+1)*m] for i in range(4))
        nn=max(s.two(f,a2) for _,f in cand); mean=sum(F1.values())/len(F1); nk=max(s.two(np.abs(v-mean).sum(0),a2) for v in F1.values())
        me0=sum(F0.values())/len(F0); kk=max(np.abs((v-me0)-np.median(v-me0,axis=1,keepdims=True)).sum(0).max() for v in F0.values()); return nn,kn,nk,kk
if __name__=='__main__':
    a2={4:.0464}
    for K in [int(z) for z in sys.argv[1:]]:
        t0=time.time(); t=T(K); t.split_setup(); P=t.target('b',K); print(f'K={K} residual of the inverse {t.resG:.1e}',flush=True)
        for mu in (1e9,1e-1,3e-2,1e-2,3e-3,1e-3):
            m,d,Z=t.choose(P,mu,use2=mu<1e8); a=a2.get(K,0.05); lin=t.two(d,a); nn,kn,nk,kk=t.nnkn(Z,a); print(f'   mu={mu:7.0e}: linear two-sided average {lin:.4f} (stored law only {d@t.x1:.4f}, largest column {d.max():.4f})  nn={nn:.4f} kn={kn:.3f} nk={nk:.3f} kk={kk:.3f}   |Z| {np.abs(Z).sum(0).max():.2f}  {time.time()-t0:.0f}s',flush=True)
