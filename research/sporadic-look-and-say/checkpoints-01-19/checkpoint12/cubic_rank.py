"""Exact matrix cubic orbit-space reduction using only code/coordinate/sextet symmetries."""
from pathlib import Path
import sys
from itertools import combinations
from fractions import Fraction as F
from random import Random
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint04'))
from lattice_rewrite import build,sextet,transform
import numpy as np
from sympy import Matrix
N=24
def orbit(A):
    # A physical matrix entries, not coefficients in A_ij basis.
    d=np.diag(A).tolist(); O=A-np.diag(d)
    e=list(combinations(range(N),2))
    return np.array([sum(x**3 for x in d),
       sum(d[i]**2*d[j] for i in range(N) for j in range(N) if i!=j),
       sum(d[i]*d[j]*d[k] for i,j,k in combinations(range(N),3)),
       sum((d[i]+d[j])*int(O[i,j])**2 for i,j in e),
       sum((sum(d)-d[i]-d[j])*int(O[i,j])**2 for i,j in e),
       sum(int(O[i,j])*int(O[j,k])*int(O[i,k]) for i,j,k in combinations(range(N),3))],dtype=np.int64)
def audit(C):
    T=sextet(C)
    H=np.array([transform(tuple(2*int(i==j) for i in range(N)),T) for j in range(N)],dtype=np.int64).T
    assert np.array_equal(H@H.T,4*np.eye(N,dtype=np.int64))
    rows=[];ws=[]
    # Prefer simple diagonal/off-diagonal probes before generic ones.
    def trial(A,desc):
        row=orbit(H@A@H.T)-64*orbit(A)
        if Matrix([*rows,row.tolist()]).rank()>len(rows):
            rows.append(row.tolist());ws.append(desc)
    for i in range(N):
        A=np.zeros((N,N),np.int64);A[i,i]=1;trial(A,('D',i))
    for i,j in combinations(range(N),2):
        A=np.zeros((N,N),np.int64);A[i,i]=A[j,j]=1;trial(A,('D+D',i,j))
        A[i,j]=A[j,i]=1;trial(A,('pair block',i,j))
        if len(rows)==3:break
    rng=Random(2026)
    for _ in range(20):
        if len(rows)==3:break
        A=np.array([[rng.randrange(-1,2) for j in range(N)] for i in range(N)],np.int64);A=A+A.T
        trial(A,('seeded probe',_))
    assert len(rows)==3
    print('sextet cubic rank',len(rows),'witnesses',ws,'rows',rows,flush=True)
    # Ordinary trace invariants (tr A)^3, tr A tr A^2, tr A^3
    Q=Matrix([[1,3,6,0,0,0],[1,1,0,2,2,0],[1,0,0,3,0,6]]).T
    assert Q.rank()==3 and Matrix(rows)*Q==Matrix.zeros(3,3)
    U=[[3,23,0,0,0,0],[0,4,22,0,0,0],[0,0,0,2,22,0]]
    M=Matrix(rows+U);assert M.rank()==5
    n=M.nullspace()[0];print('unit-annihilating invariant matrix cubic dimension',len(M.nullspace()),'basis',list(n),flush=True)
    # C(A_ij,A_ij,D_i)= coefficient of d_i o_ij^2 /12 for unit Aij=1/2 on entries? 
    # derivative coefficient = c4/4; in cubic expansion three equal terms -> c4/12.
    assert n[3]!=0
    print('one incident offdiag-diagonal contraction kills remaining matrix parameter',flush=True)
if __name__=='__main__':
    if '--greedy' in sys.argv:
        sys.path.insert(0,str(ROOT/'checkpoint10'))
        from greedy_bridge import discover
        _,C=discover()
    else:C=build()[0]
    audit(C)
