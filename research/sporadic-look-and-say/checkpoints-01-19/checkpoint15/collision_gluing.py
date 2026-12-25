"""Collision-avoidance from exactly the same sum-over-matched-description rule.

Find admissible new labels by matching the old <=t count tensor with the shifted
old <=t-1 count tensor. No set of forbidden (2t-1)-sums used in the update.
Compute all possible joins by an XOR convolution. Compare SLS08 AFTER growth.
"""
import sys
from pathlib import Path
from math import comb
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint08'))
from greedy_syndrome import grow,check

def fwht(v):
    v=v.copy()
    h=1
    while h<len(v):
        q=v.reshape(-1,2*h)
        a=q[:,:h].copy();b=q[:,h:].copy()
        q[:,:h]=a+b;q[:,h:]=a-b
        h*=2
    return v

def blocked_join(A,B):
    # J(h)=sum_x A(x)B(x xor h) via character orthogonality.
    # Integer transforms are exact; bound intermediate by N*(sumA*sumB).
    N=len(A);assert N*int(A.sum())*int(B.sum())<2**63
    w=fwht(fwht(A)*fwht(B))
    assert not np.any(w%N)
    return w//N

def recurrence(t,steps):
    C=np.zeros((t+1,1),np.int64);C[0,0]=1;H=[];events=[];audited=0
    for n in range(1,steps+1):
        A=C.sum(axis=0);B=C[:-1,:].sum(axis=0)
        assert np.all((A==0)|(A==1))
        J=blocked_join(A,B)
        # Independent direct check for all labels at small ranks, then
        # seeded evenly spread labels at larger ranks.
        N=len(A);x=np.arange(N,dtype=np.int64)
        probes=x if N<=128 else np.linspace(0,N-1,17,dtype=np.int64)
        for h in probes:assert J[h]==A@B[x^h];audited+=1
        opts=np.flatnonzero(J==0)
        if len(opts):h=int(opts[0])
        else:
            h=N;C=np.pad(C,((0,0),(0,N)))
        # append-and-join: a new subset either omits or includes the column.
        idx=np.arange(C.shape[1],dtype=np.int64)^h
        C[1:,:]+=C[:-1,idx].copy()
        H.append(h);A=C.sum(axis=0)
        count=int(A.sum());energy=int(A@A);holes=int((A-1)@(A-1))
        assert count==sum(comb(n,j) for j in range(min(n,t)+1))
        assert energy==count and holes==len(A)-count
        if holes==0:
            row=check(H,2*t+1,True)
            trivial=row['k']<=1
            events.append((n,len(A),row['k'],trivial,row['extended_doubly_even'],row['extended_self_dual']))
    return H,events,audited

if __name__=='__main__':
    for t in range(1,5):
        H,events,audited=recurrence(t,32)
        old,_=grow(2*t+1,len(H),cap=float('inf'))
        assert H==old
        print('budget',t,'32 prefixes match prior column rule; direct overlap checks',audited)
        print('all exactly filled description spaces (n,syndrome size,code dim,trivial,Type-II,self-dual):',events)
        print('nontrivial perfect self-dual Type-II events',[e for e in events if not e[3] and e[4] and e[5]],flush=True)
