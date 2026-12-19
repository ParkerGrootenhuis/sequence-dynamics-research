"""Construct fallback conditional probabilities for the edge approximation."""
import numpy as np
import sys
for k in map(int,sys.argv[1:]):
    d=np.load(f'law{k}.npz')
    prob=d['prob'];pi=d['pi']
    weights=pi*prob;mass=pi.copy();levels={}
    for j in range(k,0,-1):
        levels[j]=np.divide(weights,mass,out=np.full_like(weights,-1.),where=mass>1e-25)
        weights=weights.reshape(2,-1).sum(0)
        mass=mass.reshape(2,-1).sum(0)
    p=np.full(2**k,weights[0]/mass[0])
    idx=np.arange(2**k)
    for j in range(1,k+1):
        q=levels[j][idx%(2**j)]
        p=np.where(q>=0,q,p)
    assert (p>=0).all() and (p<=1).all()
    p.astype('<f8').tofile(f'tail{k}.bin')
