"""Stationary Markov approximations of temporal pulse law. Not certified
limits or bounds for the deterministic sequence. Requires NumPy/SciPy.
Run python3 bulk.py 18. Each row: order, iterations, pulse density,
mean run length, fraction of digits 2, max word-marginal residual.
"""
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix,vstack
import sys
T=[[(0,1),(3,0)],[(0,0),(2,1)],[(3,0),(1,0)],[(2,1),(0,1)]]

def transform(prob,k,pi):
    n=2**k;ii=np.arange(4*n);st=ii//n;cx=ii%n
    matrices=[[],[]]
    for bit in [0,1]:
        ns,out=np.array(T)[st,bit].T
        j=ns*n+((cx*2+bit)%n)
        wt=prob[cx] if bit else 1-prob[cx]
        for b in [0,1]:
            select=(out==b)&(wt>0)
            matrices[b].append(coo_matrix((wt[select],(ii[select],j[select])),shape=(4*n,4*n)).tocsr())
    d=[sum(mm) for mm in matrices];M=d[0]+d[1]
    dist=np.tile(pi/4,4)
    for _ in range(1200):
        v=dist@M
        if np.max(np.abs(v-dist))<1e-16:break
        dist=v
    a=csr_matrix(dist[None,:])
    for l in range(k+1):
        a=vstack([a@d[0],a@d[1]],format='csr')[np.column_stack([np.arange(2**l),np.arange(2**l)+2**l]).ravel()]
        a.eliminate_zeros()
    freq=np.asarray(a.sum(1)).ravel()
    pi_next=freq.reshape(-1,2).sum(1)
    prob_next=np.divide(freq[1::2],pi_next,out=np.zeros(n),where=pi_next>0)
    p=pi@prob;q=(1-p)/2
    return prob_next,pi_next,p,q

if __name__=='__main__':
    prev=None
    for k in range(1,1+int(sys.argv[1]) if len(sys.argv)>1 else 19):
        N=2**k
        if prev is None:prob=np.full(N,.5);pi=np.full(N,1/N)
        else:
            old,oldpi=prev
            prob=np.tile(old,2)
            pi=np.column_stack([oldpi*(1-old),oldpi*old]).ravel()
        for j in range(100):
            q,z,p,d=transform(prob,k,pi)
            err=max(np.max(abs(pi*prob-z*q)),np.max(abs(pi*(1-prob)-z*(1-q))))
            prob=q;pi=z
            if err<1e-12:break
        g=11/6+(p-2*d)/12
        print(k,j,p,g,3-9/(2*g),err,flush=True)
        np.savez(f"law{k}.npz",prob=prob,pi=pi)
        prev=prob,pi
