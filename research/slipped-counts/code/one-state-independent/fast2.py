# fast.py + the self-consistency condition: (P - mu_C) d_{K+1} = (G' nu)_C  with mu = G'E(1-Lam P).
#   tau = (Pi mu - H1 S1 - H2 S2) d_{K+1} + (Pi G' + H2 G'_C) nu
# One set of weights serves all targets; two variants: 'max' (small largest column) and 'avg' (small stored average).
import numpy as np, sys, pickle, time, os
from scipy.linalg import cho_factor, cho_solve
from scipy.sparse import diags
from fast import F
def run(K,targets,modes=('avg','max'),its=12,reg=1e-3,stem='t',tag='g'):
    t0=time.time(); s=F(K,stem); nc,n1=s.nc,s.nc1
    GE=(s.Es.T@s.G[:nc,:nc].T).T if False else None
    mu_C=(s.Es.T@s.G[:nc,:nc].T).T; mu_C=np.asarray(mu_C-((s.P.T@(s.Lam.T@mu_C.T)).T))          # counts part of G'E(1-Lam P)
    S2=-mu_C; S2[s.pre[K+1],np.arange(n1)]+=1; del mu_C; S1=s.stat; m1=S1.shape[0]; print(f'K={K} loaded, S2 ready {time.time()-t0:.0f}s',flush=True)
    M0={}; Z0={}
    for tg in targets:
        kind,n=tg[0],int(tg[1:]); Z=np.ascontiguousarray(s.rows(kind,n)@s.G); Y=(s.Es.T@Z[:,:nc].T).T; M0[tg]=np.asarray(Y-((s.P.T@(s.Lam.T@Y.T)).T)); Z0[tg]=Z
    for mode in modes:
        d={tg:np.abs(M0[tg]).sum(0) for tg in targets}; w=np.ones(n1) if mode=='max' else s.x1/np.maximum(sum(d[t]/d[t].mean() for t in targets),1e-3); best={tg:(np.inf,None,None) for tg in targets}
        for it in range(its):
            w=w/w.mean(); A=np.empty((m1+nc,m1+nc)); SW1=(S1@diags(w)).tocsr(); A[:m1,:m1]=(SW1@S1.T).toarray(); X=np.asarray((SW1@S2.T)); A[:m1,m1:]=X; A[m1:,:m1]=X.T; S2w=S2*np.sqrt(w); A[m1:,m1:]=S2w@S2w.T; del S2w
            dg=A.diagonal().copy(); A[np.arange(m1),np.arange(m1)]+=1e-9*dg[:m1].mean(); A[np.arange(m1,m1+nc),np.arange(m1,m1+nc)]+=reg**2*dg[m1:].mean(); cf=cho_factor(A,overwrite_a=True,check_finite=False,lower=True); tot=0
            for tg in targets:
                B=np.empty((m1+nc,M0[tg].shape[0])); Mw=M0[tg]*w; B[:m1]=SW1@M0[tg].T; B[m1:]=S2@Mw.T; H=cho_solve(cf,B,overwrite_b=True,check_finite=False); H1,H2=H[:m1],H[m1:]; R=M0[tg]-(S1.T@H1).T-H2.T@S2; dd=np.abs(R).sum(0); v=dd.max() if mode=='max' else dd@s.x1
                if v<best[tg][0]: best[tg]=(v,dd,H2.T.copy())
                tot=np.maximum(tot,dd/dd.max()) if mode=='max' else tot+dd/(dd@s.x1)
            w=w*np.maximum(tot,1e-3) if mode=='max' else s.x1/np.maximum(tot,1e-3*tot.max()); del A,cf
            if it in (0,its-1): print(f'  {mode} round {it+1}:',' '.join(f'{t}:{best[t][0]:.5f}' for t in targets),f'{time.time()-t0:.0f}s',flush=True)
        for tg in targets:
            v,dd,H2=best[tg]; Z=np.ascontiguousarray(Z0[tg]+H2@s.G[:nc]); f,kn,f1,kk=s.quad(Z,want_nk=True); zc=np.abs(Z[:,:nc]).sum(0); zd=np.abs(Z[:,nc:]).sum(0).max(); Tm=0
            for j in range(s.nd): Tm=max(Tm,np.abs(s.T4(Z,[j],[1.])).sum(0).max())
            o=dict(K=K,kind=tg[0],n=int(tg[1:]),d=dd,f=f,kn=kn,f1=f1,kk=kk,zc=zc[s.pre[K+1]],zcmax=zc.max(),zd=zd,Tmax=Tm); pickle.dump(o,open(f'{tag}t_{K}_{tg}_{mode}.pkl','wb'))
            print(f'K={K} {tg} {mode}: dmax {dd.max():.5f} stored average {dd@s.x1:.6f} |H2| {np.abs(H2).sum(0).max():.2f} nn(stored) {2*(f@s.x1).max():.4f} kn {kn:.3f} nk(stored) {2*(f1@s.x1).max():.3f} kk {kk:.3f} zc {zc.max():.2f} zd {zd:.2f} Tmax {Tm:.2f} ({time.time()-t0:.0f}s)',flush=True)
if __name__=='__main__': run(int(sys.argv[1]),sys.argv[3].split(','),reg=float(sys.argv[2]),its=int(sys.argv[4]) if len(sys.argv)>4 else 12)
