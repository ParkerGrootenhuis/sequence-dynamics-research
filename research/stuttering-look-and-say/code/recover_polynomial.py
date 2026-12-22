"""Recover seed length recurrence by modular BM, then verify exactly on 714 consecutive terms.
The known 714-state matrix implies that 714 zero residuals force all later residuals zero.
Requires numpy and sympy for discovery; exact verification in verify_stutter.py uses standard library.
"""
from pathlib import Path
import numpy as np
import sympy as sp
import csv
R=Path(__file__).resolve().parent
s=list(map(int,(R/'lengths.txt').read_text().split()))[1:]
def bm(s,p):
    s=np.array([x%p for x in s],dtype=np.int64); N=len(s)
    C=np.zeros(N+1,dtype=np.int64); B=C.copy(); C[0]=B[0]=1
    L=0; m=1; b=1
    for n in range(N):
        d=int((s[n]+np.dot(C[1:L+1],s[n-L:n][::-1]))%p)
        if not d: m+=1; continue
        T=C.copy(); c=d*pow(b,-1,p)%p
        C[m:]=(C[m:]-c*B[:N+1-m])%p
        if 2*L<=n: L=n+1-L; B=T; b=d; m=1
        else: m+=1
    return list(map(int,C[:L+1]))
P=1; coeff=None; prime=1000000
for _ in range(8):
    prime=int(sp.nextprime(prime)); c=bm(s,prime)
    print('prime',prime,'degree',len(c)-1,flush=True)
    if coeff is None: coeff=c; P=prime
    else:
        assert len(c)==len(coeff)
        coeff=[a+P*((b-a)*pow(P,-1,prime)%prime) for a,b in zip(coeff,c)]; P*=prime
    q=[x if x<=P//2 else x-P for x in coeff]; d=len(q)-1
    if all(sum(a*b for a,b in zip(q,s[n-d:n+1][::-1]))==0 for n in range(d,len(s))):
        print('exact recurrence verified',d, 'max coeff',max(map(abs,q)))
        break
else: raise RuntimeError('not reconstructed')
x=sp.symbols('x'); poly=sp.Poly.from_list(q,x); other=sp.Poly(1,x)
for f in [x,x-1,x+1,x*x+1,x**4+1,x**8+1]:
    f=sp.Poly(f,x); k=0
    while True:
        a,b=poly.div(f)
        if not b.is_zero: break
        poly=a; k+=1
    print(f.as_expr(),k); other*=f**k
assert poly.degree()==415 and poly.LC()==1
for name,vals in [('recurrence.csv',q),('Stuttering_look_and_say.csv',poly.all_coeffs())]:
    with (R/name).open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['degree','coefficient']); w.writerows(zip(range(len(vals)-1,-1,-1),vals))
print('degree',poly.degree(),'leading',poly.all_coeffs()[:10],'trailing',poly.all_coeffs()[-10:])
