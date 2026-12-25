"""Verify the exact ideals and stopping certificates from the two runs."""
import json
from pathlib import Path
import sympy as sp
a,c,d,k,t=sp.symbols('a c d k t')
V=(a,c,d,k,t)
folder=Path(__file__).parent
expected=[
 [a-1],
 [a-1,(c+2*d)**2-sp.Rational(9,64),k**2-8*d**2-sp.Rational(1,2)],
 [a-1,t-1,(c+2*d)**2-sp.Rational(9,64),k**2-8*d**2-sp.Rational(1,2)],
 [a-1,t-1,k**2-1,c-k/8,d+k/4]]
for suff in ('','_greedy'):
    changes=json.loads((folder/f'recursive_equations{suff}.json').read_text())
    assert len(changes)==7
    for n,E in enumerate(expected,1):
        G=sp.groebner([sp.sympify(f,locals=dict(zip(map(str,V),V))) for degree,g,p,f in changes if degree<=n],*V,domain=sp.QQ)
        assert G==sp.groebner(E,*V,domain=sp.QQ)
        assert G.is_zero_dimensional==(n==4)
        print(suff or 'original','degree',n,'ideal verified',list(G),flush=True)
    assert set(sp.solve_poly_system(list(G),*V))=={(1,sp.Rational(1,8),sp.Rational(-1,4),1,1),(1,sp.Rational(-1,8),sp.Rational(1,4),-1,1)}
print('both seven-equation certificates verified')
