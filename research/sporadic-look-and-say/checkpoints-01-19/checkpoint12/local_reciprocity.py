"""Solve the centralizer-invariant cubic by local description reciprocity only.
Six affine parameters (s,a,c,d,k,t) are unknown. No global J or Griess table
is called to define the test or solve the equations.
"""
import sys
from pathlib import Path
from itertools import combinations,combinations_with_replacement,product
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
import numpy as np
from sympy import Matrix, Rational
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint04'))
from mixing import Algebra,frame_adapt,A,L,T,MASK,weight
PAR=('s','a','c','d','k','t')
ZERO=(F(0),)*6
def eps(b,x):return 1-2*((b&x).bit_count()%2)
def cv(v):return Matrix([Rational(x.numerator,x.denominator) for x in v]).T
class Model:
    def __init__(self,B):
        self.B=B
        self.frame={}
        self.odd={}
        for p,v in B.shell.items():
            a=p&MASK
            if not a:
                j,k=[j for j,t in enumerate(v) if t]
                self.frame[j,k,1 if v[j]*v[k]>0 else -1]=p
            elif a==1:
                j=next(j for j,t in enumerate(v) if abs(t)==3)
                self.odd[j]=p
        assert len(self.frame)==552 and len(self.odd)==24
        assert all(eps(p>>12,1)==-s for (j,k,s),p in self.frame.items())
    @lru_cache(None)
    def mat2(self,k):
        i,j=k[1:];A=np.zeros((24,24),np.int64);A[i,j]+=1;A[j,i]+=1
        return A
    def inner(self,k,l):return weight(self.B,k) if k==l else 0
    @staticmethod
    def alpha(k):return F(1,6) if k[0]==0 and k[1]==k[2] else F(0)
    def spin(self,u,v,w):
        a,b,c=map(self.alpha,(u,v,w))
        return a*self.inner(v,w)+b*self.inner(u,w)+c*self.inner(u,v)-6*a*b*c
    @lru_cache(None)
    def cubic(self,u,v,w):
        # constant and 6 linear coefficients of complete invariant cubic
        u,v,w=sorted([u,v,w]);types=(u[0],v[0],w[0])
        b0=F(0);d=[F(0)]*6
        if types==(0,0,0):
            U,V,W=map(self.mat2,(u,v,w));b0=self.spin(u,v,w)
            d[5]=F(int(np.trace((U@V+V@U)@W)),2)-b0
        elif types==(0,1,1) and v==w:
            U=self.mat2(u);p=np.array(self.B.shell[v[1]],np.int64)
            b0=F(int(np.trace(U)),6)
            d[0]=F(int(p@U@p),8)-b0
        elif types==(0,2,2) and v[2]==w[2]:
            U=self.mat2(u);i,j=v[1],w[1]
            b0=F(int(np.trace(U)),6)*(i==j)
            d[1]=F(int(U[i,j]))-F(int(np.trace(U)),24)*(i==j)
            # 2 b tr(A) = b tr(U), b=1/6-a/24
        elif types==(1,1,1) and len({u,v,w})==3 and u[1]^v[1]==w[1]:
            p,q=u[1],v[1]
            assert abs(sum(i*j for i,j in zip(self.B.shell[p],self.B.shell[q])))==16
            d[4]=2*eps(p>>12,q&MASK)
        elif types==(1,2,2):
            p=u[1];i,x=v[1:];j,y=w[1:]
            if x^y==(p&MASK):
                vec=self.B.shell[p];s=eps(p>>12,y)
                d[2]=2*s*(i==j);d[3]=F(s*vec[i]*vec[j],4)
        assert b0==self.spin(u,v,w)
        return (b0,*d)
    def f(self,j,k,s):return L(self.frame[j,k,s])
    def e(self,i):return L(self.odd[i])
    def r(self,i):return T(i,1)
    def local(self,indices):
        J={A(i,i):{A(i,i):F(1)} for i in indices}
        for i,j in combinations(indices,2):
            off=A(i,j);m,p=self.f(i,j,-1),self.f(i,j,1)
            J[off]={m:F(1,2),p:F(-1,2)}
            J[m]={off:F(1),m:F(1,2),p:F(1,2)}
            J[p]={off:F(-1),m:F(1,2),p:F(1,2)}
        for i in indices:
            e,r=self.e(i),self.r(i);J[e]={r:F(1)};J[r]={e:F(1)}
        return J
    def residual(self,J,triple):
        orig=self.cubic(*triple)
        u=[F(0)]*7
        for x,y,z in product(*(J[k].items() for k in triple)):
            for i,b in enumerate(self.cubic(x[0],y[0],z[0])):
                u[i]+=x[1]*y[1]*z[1]*b
        res=tuple(a-b for a,b in zip(orig,u));assert res[0]==0
        return res[1:]
    def tests(self):
        J=self.local([0,1]);D=A(0,0);off=A(0,1);f=self.f(0,1,-1)
        e0,e1=self.e(0),self.e(1);r0,r1=self.r(0),self.r(1)
        return J,[
            ('nonincident diagonal probe',(D,e1,e1)),
            ('offdiagonal square probe',(off,e0,e0)),
            ('offdiagonal cross probe',(off,r0,r1)),
            ('triangle interaction probe',(f,e0,e1)),
            ('matrix/frame square probe',(off,off,D))]
def audit(B):
    frame_adapt(B);M=Model(B);J,tests=M.tests()
    rows=[]
    for name,tr in tests:
        row=M.residual(J,tr);rows.append(list(cv(row)))
        print(name,'residual',row,flush=True)
    R=Matrix(rows);assert R.rank()==5
    ns=R.nullspace();assert len(ns)==1 and ns[0][0]!=0
    g=ns[0]/ns[0][0]
    assert R*g==Matrix.zeros(5,1) and g==Matrix([1,1,Rational(1,8),Rational(-1,4),1,1])
    print('five-equation rank',R.rank(),'unique direction',list(g),'parameters',PAR,flush=True)
    for n in (1,2,3):
        Lc=M.local(list(range(n)));rows=[]
        for tr in combinations_with_replacement(sorted(Lc),3):
            rows.append(list(cv(M.residual(Lc,tr))))
        Q=Matrix(rows);rank=Q.rank()
        assert Q*g==Matrix.zeros(len(rows),1)
        print('local patch coordinates',n,'dimension',len(Lc),'cubic contractions',len(rows),'rank',rank,flush=True)
        if n==1:assert rank==1
        else:assert rank==5
    for i,(name,_) in enumerate(tests):
        # Omit one equality: impose s=1 and choose an exact perturbation
        # of Griess in the resulting 1-dimensional space of differences.
        A0=R.copy();A0.row_del(i);assert A0.rank()==4
        B0=A0.col_join(Matrix([[1,0,0,0,0,0]]))
        assert B0.rank()==5
        z=B0.nullspace()[0];h=g+z/8
        assert A0*h==Matrix.zeros(4,1) and (R*h)[i]!=0
        print('omit',i+1,name,'counterexample',list(h),'failed residual',(R*h)[i],flush=True)
    # Do not tune the signs of the local metric swaps. Enumerate every signed
    # involution of the displayed three pairs fixing the diagonal, and allowing
    # the one complementary frame direction to change sign.
    survivors=[];signed={}
    for sig,e0,e1,beta in product((-1,1),repeat=4):
        Jx=M.local([0,1]);off=A(0,1);fm,fp=M.f(0,1,-1),M.f(0,1,1)
        Jx[off]={fm:F(sig,2),fp:F(-sig,2)}
        Jx[fm]={off:F(sig),fm:F(beta,2),fp:F(beta,2)}
        Jx[fp]={off:F(-sig),fm:F(beta,2),fp:F(beta,2)}
        for i,e in enumerate((e0,e1)):
            Jx[M.e(i)]={M.r(i):F(e)};Jx[M.r(i)]={M.e(i):F(e)}
        V=Matrix([list(cv(M.residual(Jx,tr))) for tr in combinations_with_replacement(sorted(Jx),3)])
        ns=V.nullspace()
        anis=[x/x[0] for x in ns if x[0]]
        print('signed local choice',sig,e0,e1,beta,'rank',V.rank(),'anisotropic directions',[list(x) for x in anis],flush=True)
        if anis:
            assert len(anis)==1
            survivors.append((sig,e0,e1,beta,anis));signed[(sig,e0,e1,beta)]=tuple(anis[0])
    print('signed local choices permitting anisotropy',len(survivors),'of 16',flush=True)
    # All 512 independent sign choices on three coordinates.  Each of the
    # three pairs must pass the 9-D contraction test with the SAME product.
    pairs=list(combinations(range(3),2));good=[]
    for choices in product((-1,1),repeat=9):
        e=choices[:3];sig=choices[3:6];beta=choices[6:9]
        dirs=[signed.get((sig[k],e[i],e[j],beta[k])) for k,(i,j) in enumerate(pairs)]
        if dirs[0] is None or not all(x==dirs[0] for x in dirs):continue
        J3=M.local([0,1,2])
        for k,(i,j) in enumerate(pairs):
            off=A(i,j);fm,fp=M.f(i,j,-1),M.f(i,j,1);u,v=sig[k],beta[k]
            J3[off]={fm:F(u,2),fp:F(-u,2)}
            J3[fm]={off:F(u),fm:F(v,2),fp:F(v,2)}
            J3[fp]={off:F(-u),fm:F(v,2),fp:F(v,2)}
        for i,u in enumerate(e):
            J3[M.e(i)]={M.r(i):F(u)};J3[M.r(i)]={M.e(i):F(u)}
        V=Matrix([list(cv(M.residual(J3,tr))) for tr in combinations_with_replacement(sorted(J3),3)])
        assert V.rank()==5 and V*Matrix(dirs[0])==Matrix.zeros(V.rows,1)
        good.append(choices)
        print('3-coordinate surviving signs',choices,'direction',list(dirs[0]),flush=True)
    assert len(good)==4
    assert all(len(set(x[:3]))==1 and len(set(x[3:6]))==1 and x[6:]==(1,1,1) for x in good)
    print('3-coordinate sign test: exactly 4 of 512 choices admit anisotropy, all shell/global sign gauges',flush=True)
    # Independent comparison with actual prior product on the 9-D window.
    from mixing import scaled_prod
    for tr in combinations_with_replacement(sorted(J),3):
        a,b,c=tr;coeff=M.cubic(*tr)
        lhs=coeff[0]+sum(coeff[i+1]*F(g[i]) for i in range(6))
        direct=F(scaled_prod(B,a,b).get(c,0)*weight(B,c),64)
        assert lhs==direct,(tr,lhs,direct)
    print('all 165 local cubic contractions match the previously identified product',flush=True)
if __name__=='__main__':
    if '--greedy' in sys.argv:
        sys.path.insert(0,str(ROOT/'checkpoint10'))
        from greedy_bridge import discover,shell,algebra
        N,C=discover();data=shell(N,C);algebra.build=lambda:data
    audit(Algebra())
