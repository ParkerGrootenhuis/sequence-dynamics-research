"""Exact finite linear checks supporting the SLS05 one-axis rigidity theorem.
The accompanying proof establishes the representation-theoretic reductions.
No Griess multiplication or Monster tables are used as inputs.
"""
from itertools import combinations,product
from fractions import Fraction as F
from sympy import Matrix, symbols, solve, Rational
from lattice_rewrite import build, sextet, transform, shape, bits
from collections import Counter

def main():
    C,V,*_=build()
    T=sextet(C)
    i,j=T[0][:2]
    # Distinct coordinate characters and stabilizer off-diagonal pattern.
    cols=[sum(((c>>k)&1)<<n for n,c in enumerate(sorted(C))) for k in range(24)]
    pairchars={(a,b):cols[a]^cols[b] for a,b in combinations(range(24),2)}
    assert len(set(pairchars.values()))==276 and 0 not in pairchars.values()
    restrict=(1<<len(C))-1 ^ pairchars[tuple(sorted((i,j)))]
    surviving=[p for p,ch in pairchars.items() if not ch&restrict]
    assert surviving==[tuple(sorted((i,j)))]
    print('pair characters',len(pairchars),'surviving off-diagonal on the frame-line stabilizer',surviving)
    alpha=[0]*24;alpha[i]=4;alpha[j]=-4
    beta=[0]*24;beta[i]=4;beta[j]=4
    a=tuple(alpha);b=tuple(beta)
    ta=transform(a,T);tb=transform(b,T)
    assert ta==a or ta==tuple(-x for x in a)
    assert not tb[i] and not tb[j] and sum(x*x for x in tb)==32
    print('sextet stabilizes alpha line; moves orthogonal beta to complement',[(k,v) for k,v in enumerate(tb) if v])
    # Prove mixing between matrix diagonals/offdiagonals by a rational matrix column.
    col=[0]*24;col[i]=2;d=transform(tuple(col),T)
    assert len([x for x in d if x])==4
    # This vector is twice a column of the sextet map, so H D_i H^T has off-diagonal entries.
    print('diagonal projector mapped to support',[(k,v) for k,v in enumerate(d) if v])
    # Check the prior exact shell permutation and orbit connections independently.
    transitions=Counter()
    for v in V:
        w=transform(v,T)
        assert w in V
        transitions[(shape(v),shape(w))]+=1
    print('sextet shape transitions',sorted(transitions.items()))
    # E^2=rI+sP forced by unit and idempotence.
    r,s=symbols('r s')
    sol=solve([24*r+4*s-4,4*r+16*s-16],[r,s]);assert sol=={r:0,s:1}
    print('even line square coefficients',sol)
    # Difference of invariant cubic forms: six monomial orbits.
    # c1 sum d_i^3; c2 sum_i!=j d_i^2 d_j; c3 sum_i<j<k d_i d_j d_k
    # c4 sum_{i<j}(d_i+d_j)o_ij^2; c5 sum_{i<j;k not i,j}d_k o_ij^2
    # c6 sum_{i<j<k}o_ij o_jk o_ki.
    n=24
    # Unit derivative constraints (3); gradients at pair P (3); triangle derivative at octad P (1).
    rows=[[3,n-1,0,0,0,0],[0,4,n-2,0,0,0],[0,0,0,2,n-2,0],
          [0,0,0,16,0,0],[12,12,0,4,0,0],[0,8,4,0,4,0],
          [0,0,0,0,0,Rational(3,2)]]
    M=Matrix(rows)
    assert M.rank()==6 and M.nullspace()==[]
    print('even cubic coefficient constraints rank',M.rank(),'of',M.cols)
    # Primitive spectrum and unit alone constrain odd transverse and longitudinal eigenvalues.
    spec=[F(0),F(1,16),F(1,2)]
    survivors=[]
    for xp,xm,yp,ym in product(spec,repeat=4):
        b=2*(xp+xm); c=2*(xp-xm)
        a=4-n*b
        if yp+ym!=F(a+b,2):continue
        d=(2*(yp-ym)-c)/4
        survivors.append((a,b,c,d,xp,xm,yp,ym))
    assert len(survivors)==4
    print('unit and primitive-spectrum parameter candidates')
    for z in survivors:print(' ',tuple(str(x) for x in z[:4]),'eigenvalues',tuple(str(x) for x in z[4:]))
    # Fusion of an even cross-matrix (1/2) with an odd parallel 1/2 vector
    # forces the transverse eigenspace at that same Pauli sign to have eigenvalue 0.
    final=[]
    for a,b,c,d,xp,xm,yp,ym in survivors:
        if (yp==F(1,2) and xp==0) or (ym==F(1,2) and xm==0):
            final.append((a,b,c,d))
    assert set(final)=={(F(1),F(1,8),F(1,8),-F(1,4)),(F(1),F(1,8),-F(1,8),F(1,4))}
    print('fusion survivors (global E-sign gauge)',[tuple(str(x) for x in z) for z in final])
    print('all assertions passed')

if __name__=='__main__':main()
