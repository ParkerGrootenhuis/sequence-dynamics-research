"""Independent exact arithmetic for the delta-description rule and count theorem."""
from collections import Counter
from itertools import combinations
from math import gcd
from sympy import Poly, symbols
from difference_parity import rotate,span,select,generators

def accept(f,p):
    return f.bit_count()%2==1 and all((f&rotate(f,k,p)).bit_count()%2==0 for k in range(1,p))
def basis(f,p):
    return [(1<<i)|(rotate(f,i,p)<<p) for i in range(p)]
def cw_iter(f,p):
    rows=[rotate(f,i,p) for i in range(p)];b=0
    yield 0
    for k in range(1,1<<p):
        b ^= rows[(k&-k).bit_length()-1]
        yield (k^(k>>1))|(b<<p)
def code(f,p):
    g=basis(f,p);assert accept(f,p)
    assert all((a&b).bit_count()%2==0 for a in g for b in g)
    C=span(g)
    assert len(C)==1<<p and C==frozenset(cw_iter(f,p))
    return C
def mod2_poly_mask(poly):
    return sum((int(c)%2)<<e[0] for e,c in poly.terms())
def recip(m):return int(bin(m)[2:][::-1],2)
def odd_count(p):
    x=symbols('x')
    fac=[mod2_poly_mask(f) for f,k in Poly(x**p+1,x,modulus=2).factor_list()[1] for _ in range(k)]
    assert len(fac)==len(set(fac)) and 3 in fac
    fs=set(fac)-{3};n=1
    while fs:
        f=min(fs);fs.remove(f);d=f.bit_length()-1;g=recip(f)
        if f==g:
            assert d%2==0;n*=2**(d//2)+1
        else:
            assert g in fs;fs.remove(g);n*=2**d-1
    return n
def count(p):
    if p%2:return odd_count(p)
    q=p//2
    if q%2:return count(q)*2**((q+1)//2)
    if q%4==2:return count(q)*2**(q//2+1)
    return count(q)*2**(q//2)

def main():
    import csv
    table=list(csv.DictReader(open('delta_orbits.tsv'),delimiter='\t'))
    print('p  formula  enumerated  TypeII')
    for p in range(1,21):
        rows=[r for r in table if int(r['p'])==p]
        n=sum(int(r['orbit_size']) for r in rows)
        nt=sum(int(r['orbit_size']) for r in rows if int(r['typeII']))
        assert count(p)==n and nt==(n//2 if p%4==0 else 0)
        # independent checking of every recorded orbit, and exact enumeration
        # of all accepted masks at p<=16.
        covered=set()
        for r in rows:
            f=int(r['mask']);assert accept(f,p)
            orbit=set()
            for m in range(p):
                if gcd(m,p)==1:
                    u=sum(1<<((i*m)%p) for i in range(p) if f>>i&1)
                    orbit.update(rotate(u,j,p) for j in range(p))
            assert len(orbit)==int(r['orbit_size']) and not covered&orbit
            covered|=orbit
            if p<=16:
                W=Counter(c.bit_count() for c in cw_iter(f,p))
                assert W=={int(k):int(v) for k,v in (x.split(':') for x in r['weight_enumerator'].strip(',').split(','))}
        if p<=16:assert covered=={f for f in range(1<<p) if accept(f,p)}
        print(p,n,len(covered),nt)
    # Exact double-cyclic code design theorem at length 24; compare to
    # original SLS01 code without importing either Golay table.
    C=code(379,12);octads=[c for c in C if c.bit_count()==8]
    cover=Counter(t for b in octads for t in combinations([i for i in range(24) if b>>i&1],5))
    assert len(cover)==42504 and set(cover.values())=={1}
    original=span(generators(select(23)[0][0],23))
    assert Counter(c.bit_count() for c in C)==Counter(c.bit_count() for c in original)
    print('independent length24 code: Steiner pentads',len(cover),'octads',len(octads))
    print('all checks passed')
if __name__=='__main__':main()
