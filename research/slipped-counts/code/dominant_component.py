"""Restrict a graph written by slip_verify to its dominant strongly connected component.

Usage: python3 dominant_component.py IN OUT   (needs numpy, scipy)
Prints the component sizes and the growth constant (power iteration). Written for this repository."""
import sys,collections,numpy as np,scipy.sparse as sp; from scipy.sparse.csgraph import connected_components
f=open(sys.argv[1]); n,m=map(int,f.readline().split()); T=np.loadtxt([f.readline() for _ in range(m)],dtype=np.int64); w=np.array(f.readline().split(),dtype=np.int64)
M=sp.csr_matrix((T[:,2].astype(float),(T[:,0],T[:,1])),shape=(n,n)); _,lab=connected_components(M,directed=True,connection='strong'); C=collections.Counter(lab.tolist()); print('components',[s for _,s in C.most_common(8) if s>1])
best=None
for L,s in C.most_common(30):
    if s<2: break
    ix=np.where(lab==L)[0];B=M[ix][:,ix]; v=np.ones(s)
    for it in range(20000):
        u=B@v+v;r=u.max();u/=r
        if abs(u-v).max()<1e-14: break
        v=u
    if best is None or r-1>best[0]: best=(r-1,ix)
rho,ix=best; g=np.full(n,-1); g[ix]=np.arange(len(ix)); k=(g[T[:,0]]>=0)&(g[T[:,1]]>=0)
print('rho %.12f component %d'%(rho,len(ix)))
with open(sys.argv[2],'w') as o:
    o.write(f'{len(ix)} {k.sum()}\n'+''.join(f'{g[a]} {g[b]} {c}\n' for a,b,c in T[k])+' '.join(map(str,w[ix]))+'\n0\n')
