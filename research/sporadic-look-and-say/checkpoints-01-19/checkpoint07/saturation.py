"""Maximal local-uniformity and tetrad partition tests. Exact symbolic proof checks."""
from collections import Counter
from itertools import combinations
from math import comb
from sympy import symbols, factor, simplify
from delta import cw_iter,basis
from code_symmetry import cyclic31,Code
from difference_parity import span
import csv

def moments():
    m,n=symbols('m n',positive=True)
    # Steiner S(m+1,2m,n); relation from moments m and m-1.
    lam=lambda k: __import__('sympy').prod((n-m+k-j)/(m+k-j) for j in range(k+1))
    z=factor(m*(m+1)*(lam(1)-1-(m+1)*(lam(0)-1)))
    assert simplify(z-(n-2*m)*(n-m*(m+2)))==0
    print('top moment identity',z,'=0',flush=True)
    # For m>=4, even intersections mean only m and m-2 enter next two moments.
    L=[factor(lam(k).subs(n,m*(m+2))) for k in range(4)]
    # Normalize each moment by binom(2m,m).
    r2=m*(m-1)/((m+1)*(m+2));r3=r2*(m-2)/(m+3)
    Nm=L[0]-1
    Nm2=factor(r2*(L[2]-1)-m*(m-1)*Nm/2)
    residual=factor((m-2)*Nm2+m*(m-1)*(m-2)*Nm/6-r3*(L[3]-1))
    expected=-m**4*(m-4)*(m-2)*(m-1)**2/(3*(m+2)**2*(m+3)**2)
    assert simplify(residual-expected)==0
    print('next moment residual',residual,'=0',flush=True)
    # Verify small-weight obstruction in dual of a Steiner S(5,8,24).
    for s in range(1,8):
        # Exact integer system for intersection counts with a subset of size s;
        # only even sizes allowed. Test via rational linear constraints.
        js=list(range(0,s+1,2))
        from sympy import Matrix
        rows=[[comb(j,i) if j>=i else 0 for j in js] for i in range(min(s,5)+1)]
        rhs=[comb(s,i)*comb(24-i,5-i)//comb(8-i,5-i) for i in range(min(s,5)+1)]
        A=Matrix(rows);b=Matrix(rhs)
        if A.rank()!=A.row_join(b).rank():print('dual weight',s,'inconsistent moments')
        else:
            sol=A.gauss_jordan_solve(b)[0]
            assert any(x.q!=1 or x<0 for x in sol)
            print('dual weight',s,'nonintegral/negative counts',sol.T)
    assert 2**24//sum(comb(24,k) for k in range(4))<2**13
    print('Hamming bound forces dual dimension <=12; selforthogonality forces equality')

def incidence(blocks,n,t):
    count=Counter(q for b in blocks for q in combinations([i for i in range(n) if b>>i&1],t))
    h=Counter(count.values());h[0]+=comb(n,t)-len(count)
    return {k:v for k,v in h.items() if v}
def audit_code(name,n,d,B):
    strength=0;target=d//2+1
    for t in range(1,target+1):
        h=incidence(B,n,t)
        if len(h)==1 and 0 not in h:strength=t
        else:break
    print('code',name,'n',n,'distance',d,'blocks',len(B),'strength up to cap',strength,'saturation target',target,flush=True)
    if d==8:
        h=incidence(B,n,4);cap=n//4-1
        assert max(h)<=cap
        complete=h.get(cap,0)
        assert complete%(n//4)==0
        print('  complete tetrads',complete,'partitions',complete//(n//4),'quad max',max(h),flush=True)
        if complete:
            bsets=set(B);tetrads=Counter(t for b in B for t in combinations([i for i in range(n) if b>>i&1],4))
            all_t={sum(1<<i for i in t) for t,k in tetrads.items() if k==cap}
            partitions=set()
            for t in all_t:
                parts=tuple(sorted([t]+[b^t for b in B if b&t==t]))
                assert len(parts)==n//4 and sum(parts)==(1<<n)-1 and all(a|b in bsets for a,b in combinations(parts,2))
                partitions.add(parts)
            assert len(partitions)==complete//(n//4)
            return strength,partitions
    return strength,set()

def main():
    moments();saturated=[]
    for r in csv.DictReader(open('delta_orbits.tsv'),delimiter='\t'):
        if not int(r['typeII']):continue
        p=int(r['p']);f=int(r['mask']);d=int(r['min_distance'])
        B=[c for c in cw_iter(f,p) if c.bit_count()==d]
        strength,parts=audit_code('delta'+str(f),2*p,d,B)
        if strength==d//2+1:saturated.append((2*p,f,d))
    print('saturated Type-II delta representatives',saturated,flush=True)
    assert set((n,d) for n,f,d in saturated)=={(8,4),(24,8)}
    C=span(cyclic31()['cyc001']);B=[c for c in C if c.bit_count()==8]
    strength,parts=audit_code('cyc001/RM',32,8,B)
    print('RM partition example',list(min(parts)),flush=True)
    assert len(parts)==155
    print('all assertions passed')
if __name__=='__main__':main()
