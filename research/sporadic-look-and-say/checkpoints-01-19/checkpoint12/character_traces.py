"""Exact witnesses for K-character normalizer reduction; no global exchange input."""
import sys
from pathlib import Path
from itertools import combinations
from collections import Counter
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint04'))
from mixing import Algebra,frame_adapt,MASK
from extraspecial import gf_basis
def phase(b,x):return 1-2*((b&x).bit_count()%2)
def audit(B):
    frame_adapt(B);m=np.zeros(8192,dtype=np.int64);m[0]=300;m[4096:]=24
    frame={};odd={}
    for p,v in B.shell.items():
        a=p&MASK;m[a]+=1
        if not a:
            j,k=[j for j,t in enumerate(v) if t];frame[j,k,1 if v[j]*v[k]>0 else -1]=p
        if a&1:odd[a,next(j for j,t in enumerate(v) if abs(t)==3)]=v
    print('K character multiplicities',dict(sorted(Counter(map(int,m)).items())),flush=True)
    assert Counter(map(int,m))=={852:1,64:759,24:6144,0:1288}
    U={int(x) for x in np.flatnonzero(m==64)}
    assert len(gf_basis(U))==11 and all(not(x&1 or x>>12) for x in U)
    assert set(np.flatnonzero(m==24))=={x for x in range(8192) if x&1 or x>>12}
    # Restrict frame phase labels to U, whose even a values are bits 1..11.
    pairs={(i,j):(frame[i,j,-1]>>13) for i,j in combinations(range(24),2)}
    inv={x:k for k,x in pairs.items()};assert len(inv)==276 and 0 not in inv
    for (p,u),(q,v) in combinations(pairs.items(),2):
        assert ((u^v) in inv)==bool(set(p)&set(q))
    print('276 pair characters recover line graph of K24; all',276*275//2,'adjacencies checked',flush=True)
    n=0
    for a in range(1,4096,2):
        arr=np.array([odd[a,i] for i in range(24)],np.int64)
        mask=sum(1<<i for i in range(1,24) if phase(frame[0,i,-1]>>12,a)<0)
        signs=np.array([phase(mask,1<<i) for i in range(24)],np.int64)
        assert mask in B.C and np.array_equal(arr.T@arr,16*np.eye(24,dtype=np.int64)+16*np.outer(signs,signs))
        n+=1
    print('trace of shell squares verified for all',n,'odd character classes; projector sum = 2I+2ss^T',flush=True)
    u={sum((1<<j) for j in range(1,24) if phase(frame[0,j,-1]>>12,a)<0):a^1 for a in range(1,4096,2)}
    assert len(u)==2048 and len(gf_basis(u.values()))==11
    # Code sign flips realize all translations on E_odd; Pauli X_even
    # translation independently covers R_even. Pair bits span U*.
    assert len(gf_basis(pairs.values()))==11
    print('code sign masks modulo complement realize all',len(u),'E-odd translations, rank',len(gf_basis(u.values())),flush=True)
if __name__=='__main__':
    if '--greedy' in sys.argv:
        sys.path.insert(0,str(ROOT/'checkpoint10'))
        from greedy_bridge import discover,shell,algebra
        N,C=discover();data=shell(N,C);algebra.build=lambda:data
    audit(Algebra())
