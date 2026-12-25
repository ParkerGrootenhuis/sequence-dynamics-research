"""Geometry-only formula for frame exchange. Spectral code used ONLY as comparison."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'checkpoint04'))
from mixing import Algebra,frame_adapt,axis128,walsh_coefficients,tau_block,A,L,T,MASK,weight
from itertools import combinations_with_replacement
from collections import Counter
import numpy as np

class Triality:
    def __init__(self,B,i=0):
        self.B=B;self.special=i
        self.frame={}
        self.odd={}
        for p,v in B.shell.items():
            a=p&MASK
            if a==0:
                j,k=[j for j,x in enumerate(v) if x]
                self.frame[j,k,1 if v[j]*v[k]>0 else -1]=p
            elif a&1:
                j=next(j for j,x in enumerate(v) if abs(x)==3)
                assert (a,j) not in self.odd
                self.odd[a,j]=p
        assert len(self.frame)==552 and len(self.odd)==49152
        self.even_codes={}
        for x in range(0,4096,2):
            c=sum(1<<j for j in range(24) if j!=i and ((self.frame[min(i,j),max(i,j),-1]>>12)&x).bit_count()%2)
            assert c in B.C
            self.even_codes[x]=c
        assert len(set(self.even_codes.values()))==2048
    def sparse(self,k):
        """Return 8 times image, using only geometry and residue labels."""
        B=self.B;i=self.special
        if k[0]==0:
            j,l=k[1:]
            if j==l:return {k:8}
            return {L(self.frame[j,l,-1]):4,L(self.frame[j,l,1]):-4}
        if k[0]==1:
            p=k[1];x=p&MASK;v=B.shell[p]
            if x==0:
                j,l=[j for j,y in enumerate(v) if y]
                return {A(j,l):-8 if v[j]*v[l]>0 else 8,L(self.frame[j,l,-1]):4,L(self.frame[j,l,1]):4}
            if x&1:
                j=next(j for j,y in enumerate(v) if abs(y)==3)
                return {T(j,x):8*(-1 if j==i or v[i]*v[j]<0 else 1)}
            # All sign patterns on the same octad modulo global negation.
            return {L(q):(-1 if ((i in [j for j,a in enumerate(v) if a])+sum(a*b<0 for a,b in zip(v,B.shell[q]))//2)%2 else 1) for q in B.byshift[x]}
        j,x=k[1:]
        if x&1:
            p=self.odd[x,j];v=B.shell[p]
            return {L(p):8*(-1 if j==i or v[i]*v[j]<0 else 1)}
        c=self.even_codes[x]
        return {k:8*(-1 if ((c.bit_count()//4)+(c>>j&1))%2 else 1)}
    def block(self,x):
        B=self.B
        kk=([A(j,l) for j,l in combinations_with_replacement(range(24),2)] if x==0 else [])+[L(p) for p in sorted(B.byshift[x])]+[T(j,x) for j in range(24)]
        pos={k:j for j,k in enumerate(kk)}
        M=np.zeros((len(kk),len(kk)),dtype=np.int64)
        for j,k in enumerate(kk):
            for u,c in self.sparse(k).items():M[pos[u],j]=c
        return kk,M

def audit():
    B=Algebra();frame_adapt(B);S=Triality(B);e=axis128(B);W=walsh_coefficients(B,e,0)
    print('even representative weights',Counter(c.bit_count() for c in S.even_codes.values()),flush=True)
    n=0;hist=Counter();neg=0
    for x in range(4096):
        K,M=S.block(x);J,Q,d=tau_block(B,e,W,x)
        assert K==J
        if not np.array_equal(M*d,Q*8):
            errs=np.argwhere(M*d!=Q*8);j,k=map(int,errs[0]);print('MISMATCH',x,len(K),K[j],K[k],M[j,k],Q[j,k],d,'count',len(errs),flush=True);raise AssertionError
        assert np.array_equal(M@M,np.eye(len(K),dtype=np.int64)*64)
        w=np.array([weight(B,k) for k in K])
        assert np.array_equal(w[:,None]*M,M.T*w[None,:])
        hist[len(K)]+=1;n+=len(K);neg+=(8*len(K)-int(np.trace(M)))//16
        if x%512==0:print('block',x,'verified',n,'dimensions',flush=True)
    print('all formula matches',n,'dimensions; block histogram',dict(hist),'negative eigenspace',neg,flush=True)
if __name__=='__main__':audit()
