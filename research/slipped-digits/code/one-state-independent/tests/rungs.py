# My own rung constants: |d_n|(counts) and |d_n|(digits) <= c*|dC_{n+1}|, stored state, balanced with stationarity and total 0 only (as in LADDER).
import numpy as np
from tabcheck import load
pub={3:.85,4:.88,5:.80,6:.69,7:.60,8:.54}
for K in range(3,9):
    K,nc,nd,nc1,L,E,x,x1,wc,wd,w1=load(K); N=nc+nd; g=L[nc:].sum(0)@x/2; A=(L-np.outer(x,L[nc:].sum(0)))/g; R=np.linalg.solve(np.eye(N)-A,np.vstack([E,np.zeros((nd,nc1))])/g)
    pre=np.searchsorted(wc,w1//3); suf=np.searchsorted(wc,w1%3**K); S=np.zeros((nc+1,nc1)); j=np.arange(nc1); np.add.at(S,(pre,j),1.); np.add.at(S,(suf,j),-1.); S[-1]=1
    raw=(np.abs(R[:nc]).sum(0).max(),np.abs(R[nc:]).sum(0).max()); out=[]
    for part in (slice(0,nc),slice(nc,N)):
        M=R[part]; w=np.ones(nc1); best=np.abs(M).sum(0).max()
        for it in range(60 if K<8 else 15):
            SW=S*w; G=SW@S.T; G[np.diag_indices_from(G)]+=1e-10*np.trace(G)/len(G); D=M-np.linalg.solve(G,SW@M.T).T@S; c=np.abs(D).sum(0); best=min(best,c.max()); w*=np.maximum(c/c.max(),1e-3)**.7; w/=w.mean()
        out.append(best)
    print(f'n={K}: mine, unbalanced counts {raw[0]:.3f} digits {raw[1]:.3f}; balanced counts {out[0]:.3f} digits {out[1]:.3f};  published bound for both {pub[K]}',flush=True)
