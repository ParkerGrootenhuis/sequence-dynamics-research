"""Recover an exchange from coarse grading + Gram constraints, using shell geometry.
The old Triality is imported ONLY in the audit comparison after construction.
Integer arrays store eight times the recovered exchange.
"""
from pathlib import Path
import sys
from fractions import Fraction as F
from collections import Counter
from itertools import combinations,combinations_with_replacement
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint04'))
from mixing import Algebra,frame_adapt,A,L,T,MASK,weight
I=np.eye(24,dtype=np.int64)
def phase(b,x): return 1-2*((b&x).bit_count()%2)

def constants():
    # Unknowns h^2 and c^2 from the equal-pair norm and one octad difference.
    from sympy import Matrix,Rational
    v=Matrix([[23,253],[7,13]]).inv()*Matrix([Rational(115,16),Rational(19,16)])
    assert list(v)==[Rational(9,64),Rational(1,64)]
    choices=[(h,c) for h in (F(3,8),F(-3,8)) for c in (F(1,8),F(-1,8)) if (h-c)**2==F(1,4)]
    assert choices==[(F(3,8),F(-1,8)),(F(-3,8),F(1,8))]
    # Global shell convention c>0.
    h,c=choices[1]; d=(h-c)/2
    assert (c,d)==(F(1,8),F(-1,4))
    print('Gram constraints: h^2,c^2',list(v),'gauged h,c,d',h,c,d,flush=True)
    return c,d

class Recover:
    def __init__(self,B):
        self.B=B
        self.frame={}
        self.p=np.zeros((4096,24),np.int64)
        for p,v in B.shell.items():
            a=p&MASK
            if not a:
                j,k=[j for j,t in enumerate(v) if t]
                self.frame[j,k,1 if v[j]*v[k]>0 else -1]=p
            elif a&1:
                j=next(j for j,t in enumerate(v) if abs(t)==3)
                self.p[a,j]=p
        assert len(self.frame)==552 and np.all(self.p[1::2])
        # Frame characters give the sign mask relative to x=1.
        self.code={}
        for a in range(0,4096,2):
            c=sum(1<<j for j in range(1,24) if phase(self.frame[0,j,-1]>>12,a)==-1)
            assert c in B.C; self.code[a]=c
        assert len(set(self.code.values()))==2048
        self.sign=np.zeros((4096,24),np.int64)
        # Fix affine-character gauge by choosing all coordinate-0 swap signs -1.
        for x in range(1,4096,2):
            c=self.code[x^1]
            for j in range(24):
                self.sign[x,j]=-phase(c,1<<j)
                v=B.shell[int(self.p[x,j])]
                # Odd template, up to antipode.
                w=tuple((-3 if i==j else 1)*phase(c,1<<i) for i in range(24))
                assert v==w or v==tuple(-t for t in w)
        # Check the frame character identity used in the square comparison.
        for (j,k,s),p in self.frame.items():
            assert phase(p>>12,1)==-s
            for a in (0,2,4,8,16,32,64,128,256,512,1024,2048):
                assert phase(p>>12,a)==phase(self.code[a],(1<<j)|(1<<k))
        self.c,self.d=constants()
        # Verify the three actual Gram witness pairs in scaled integer coordinates.
        a=next(a for a,c in self.code.items() if c.bit_count()==8)
        refs=[(0,1),(0,1^a),(1,1)]
        P=[];U=[]
        for j,x in refs:
            p=int(self.p[x,j]);v=np.array(B.shell[p]);P.append(np.outer(v,v))
            uv=np.concatenate([(I[j]*8+1),[int(8*(self.c+self.d*F(B.shell[f][j]**2,8)))*phase(f>>12,x) for f in self.frame.values()]])
            U.append(uv)
        pg=np.array([[int(np.sum(v*w))*2 for w in P] for v in P])
        ug=np.array([[int(v@w)*2 for w in U] for v in U])
        assert np.array_equal(pg,ug)
        print('square Gram witness matrix times 64:',pg.tolist(),flush=True)
    def even_R(self,a):
        # J(E_i,x R_j,y) = J(E_i,x) J(R_j,y) for i=0,x=1,y=1^a.
        # M=64 times mixed coefficient; invert rank-one matrix exactly.
        x=1;y=x^a;i=0
        p=int(self.p[x,i]);v=np.array(self.B.shell[p],np.int64)
        N=np.empty((24,24),np.int64)
        for j in range(24):
            q=int(self.p[y,j]);w=np.array(self.B.shell[q],np.int64)
            N[:,j]=self.sign[x,i]*self.sign[y,j]*phase(q>>12,x)*(8*I[:,i]-2*w*w[i])
        U=phase(p>>12,y)*N@(28*I-np.outer(v,v))
        assert not np.any(U%28)
        return U//28
    def octad_E(self,a,pp):
        # Represent each octad line as difference of two odd lines, same j outside O.
        # Covariance J(E_p E_q)=J(E_p)J(E_q) determines one entire column.
        B=self.B;j=next(j for j,t in enumerate(B.shell[pp[0]]) if not t)
        xs=np.arange(1,4096,2)
        zs=self.p[xs,j]^self.p[xs^a,j]
        witness={}
        target=set(pp)
        for x,z in zip(xs,zs):
            if int(z) in target: witness.setdefault(int(z),int(x))
            if len(witness)==len(pp):break
        assert set(witness)==target
        U=np.empty((len(pp),len(pp)),np.int64)
        for k,z in enumerate(pp):
            x=witness[z];y=x^a;p,q=int(self.p[x,j]),int(self.p[y,j])
            assert abs(sum(v*w for v,w in zip(B.shell[p],B.shell[q])))==16
            cocycle=phase(p>>12,y)
            # 64 R_j,x R_j,y coefficient is 8 times phase for j outside O.
            U[:,k]=self.sign[x,j]*self.sign[y,j]*cocycle*np.array([phase(t>>12,y) for t in pp],np.int64)
        return U
    def block(self,a):
        B=self.B;pp=sorted(B.byshift[a])
        aa=[A(j,k) for j,k in combinations_with_replacement(range(24),2)] if a==0 else []
        keys=aa+[L(p) for p in pp]+[T(j,a) for j in range(24)]
        pos={k:i for i,k in enumerate(keys)}
        U=np.zeros((len(keys),len(keys)),np.int64)
        if not a:
            for j in range(24):U[pos[A(j,j)],pos[A(j,j)]]=8
            for j,k in combinations(range(24),2):
                l,m,n=pos[A(j,k)],pos[L(self.frame[j,k,-1])],pos[L(self.frame[j,k,1])]
                U[np.ix_([l,m,n],[l,m,n])]=[[0,8,-8],[4,4,4],[-4,4,4]]
        if a&1:
            for j in range(24):
                u,v=pos[L(int(self.p[a,j]))],pos[T(j,a)]
                U[u,v]=U[v,u]=8*self.sign[a,j]
        else:
            U[-24:,-24:]=self.even_R(a)
            if a and pp:U[:-24,:-24]=self.octad_E(a,pp)
        return keys,U

def audit(B):
    frame_adapt(B);R=Recover(B)
    # Only now import the SLS10 comparison formula.
    sys.path.insert(0,str(ROOT/'checkpoint10'))
    from direct_triality import Triality
    old=Triality(B);count=Counter();dim=neg=entries=0
    for a in range(4096):
        K,M=R.block(a);K0,M0=old.block(a)
        assert K==K0
        assert np.array_equal(M,M0),(a,np.sum(M!=M0),np.argwhere(M!=M0)[:5])
        assert np.array_equal(M@M,64*np.eye(len(K),dtype=np.int64))
        w=np.array([weight(B,k) for k in K])
        assert np.array_equal(w[:,None]*M,M.T*w[None,:])
        dim+=len(K);count[len(K)]+=1;entries+=len(K)**2;neg+=(8*len(K)-int(np.trace(M)))//16
        if a%512==0:print('recovered block',a,'dimensions',dim,flush=True)
    print('recovered all',dim,'dimensions;',entries,'matrix entries;',dict(count),'negative eigenspace',neg,flush=True)
if __name__=='__main__':
    if '--greedy' in sys.argv:
        sys.path.insert(0,str(ROOT/'checkpoint10'))
        from greedy_bridge import discover,shell,algebra
        N,C=discover();data=shell(N,C);algebra.build=lambda:data
    audit(Algebra())
