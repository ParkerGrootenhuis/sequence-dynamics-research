"""Exact sample root-shell controls of the rank-24 neighbor rejection proof.
One singular residue for each retained codeword weight, plus the untreated parent.
No assertion of exhaustive enumeration: the general theorem covers all.
"""
import sys
from pathlib import Path
from itertools import combinations,product
from collections import Counter
from math import lcm
import numpy as np
from geometry_collisions import canon,catalog,inspect
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'checkpoint16'))
from neighbor_completion import H_A,candidate,events,bits
def norm16(c,n):
    # Integer vectors of squared norm 16 with parity mask c, up to sign.
    ones=[i for i in range(n) if c>>i&1];zeros=[i for i in range(n) if not(c>>i&1)]
    rem=16-len(ones);opts=[]
    if rem<0:return np.empty((0,n),np.int64)
    mods=[]
    if rem%4==0 and rem//4<=len(zeros):
        for s in combinations(zeros,rem//4):mods.append({i:2 for i in s})
    if c==0 and rem==16:mods += [{i:4} for i in zeros]
    if rem>=8 and (rem-8)%4==0:
        for j in ones:
            for s in combinations(zeros,(rem-8)//4):
                mods.append({j:3,**{i:2 for i in s}})
    for a in mods:
        v={i:1 for i in ones};v.update(a)
        I=sorted(v)
        for signs in product((-1,1),repeat=len(I)-1):
            t=[0]*n
            for i,sg in zip(I,(1,*signs)):t[i]=v[i]*sg
            opts.append(tuple(t))
    A=np.array(opts,np.int64);assert np.all(np.einsum('ij,ij->i',A,A)==16)
    return A
def audit(arr,H,G,name):
    n=G.shape[0];J=np.eye(n,dtype=np.int64)
    assert np.array_equal(24*(arr.T@arr),16*len(arr)*J)
    inv=H.inv();den=lcm(*(int(x.q) for x in inv));K=np.array(inv*den,np.int64)
    def label(v):
        y=K@np.asarray(v,np.int64);assert np.all(y%den==0)
        return int((y//den%2)@(1<<np.arange(n,dtype=np.int64)))
    L=arr@K.T;assert not np.any(L%den)
    labels=((L//den)%2)@(1<<np.arange(n,dtype=np.int64))
    groups,_=catalog(arr,labels,J);hist=Counter()
    for w,Fr in sorted(groups.items()):
        row=inspect(arr,labels,J,np.array(G,np.int64),label,w,np.array(sorted(Fr),np.int64))
        k=row[0];zeros=row[5];plateau=row[-1];assert (k<=8 and zeros>=2) or (k>=9 and not plateau)
        hist[(k,zeros,len(plateau))]+=1
    print(name,'root lines',len(arr),'isotropic',True,'cross results (k,zero projections,number plateau counts)',hist,flush=True)
def main():
    for n,d,H,R,C in events():
        if n==24:break
    H,Q=H_A(set(C),n);C=set(C);E=norm16(0,n)
    parent=np.eye(n,dtype=np.int64)*4
    audit(parent,2*H,H.T*H/2,'unmodified parent')
    pows=1<<np.arange(n,dtype=np.int64)
    for wt in sorted({c.bit_count() for c in C if c.bit_count()<n}):
        c=min(c for c in C if c.bit_count()==wt)
        for b in Q:
            a=np.array(bits(c,n),np.int64)+2*np.array(bits(b,n),np.int64)
            if np.any(a) and int(a@a)%8==0:break
        else:raise AssertionError('no singular')
        HH,ap,G=candidate(a,H)
        def in_M(y):
            return np.isin((y%2)@pows,list(C))&((y@a)%4==0)
        O=norm16(c,n)
        roots=set(map(tuple,E[in_M(E//2)]))|set(map(tuple,O[in_M((O-ap)//2)]))
        A=np.array(sorted(roots),np.int64)
        audit(A,HH,G,'neighbor residue weight '+str(wt))
if __name__=='__main__':main()
