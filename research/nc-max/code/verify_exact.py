from stable import build,advance,split
from explore import runs,step
import csv,json
from pathlib import Path
from collections import Counter
import sympy as S
D=Path(__file__).parent
states,edges=build();n=len(states)
# Verify each state obeys inductive cut boundary conditions.
for i,(a,R) in enumerate(states):
 assert a and R in (0,3)
 assert max(k for v,k in runs(a))<=3
 if R:assert a[-1]!=3
 # initial exterior fragments have no requirement; every noninitial interior begins 333 followed by non3.
 for b,r in advance((a,R)):
  assert b and r in (0,3)
  if r: assert b[-1]!=3
 assert sum(edges[i].values())==len(advance((a,R)))
# Verify full word equality in early generations using ordered fragments, not just counts.
a=(1,);fragments=[(b'\x01',0)]
for t in range(81):
 assert bytes(a)==b''.join(b for b,R in fragments)
 assert all(b.startswith(b'\x03\x03\x03') and len(b)>3 and b[3]!=3 for b,R in fragments[1:])
 a=step(a,2);fragments=[x for z in fragments for x in advance(z)]
# Exact counts through 1000
c=Counter({0:1});seq=[]
for t in range(1001):
 seq.append(sum(v*len(states[i][0]) for i,v in c.items()))
 d=Counter()
 for i,v in c.items():
  for j,m in edges[i].items():d[j]+=v*m
 c=d
old=[int(r['population']) for r in csv.DictReader(open(D/'prior_maximum.csv'))]
assert seq[:len(old)]==old
x=S.symbols('x');P=(x-1)**4*S.prod(S.cyclotomic_poly(i,x) for i in [2,3,4,5,7,11]);P=S.Poly(P,x)
coef=[int(v) for v in P.all_coeffs()];d=P.degree();res=[sum(coef[j]*seq[i-j] for j in range(d+1)) for i in range(d,len(seq))]
print('last nonzero residual output generation',max(i+d for i,v in enumerate(res) if v));assert all(v==0 for v in res[49-d:49-d+n])
# CH guarantees residual zero for all later t, since 64 consecutive zero residuals.
# Rational generating function from reversed denominator, numerator includes initial transient.
q=sum(c*x**j for j,c in enumerate(coef));num=sum(sum(coef[j]*seq[i-j] for j in range(min(i,d)+1))*x**i for i in range(49))
gcd=S.gcd(num,q);print('gcd',gcd);print('numerator degree',S.degree(num,x));print('numerator',S.expand(num));print('denominator',S.factor(q));print('leading cubic',S.cancel(num*(1-x)**4/q).subs(x,1)/6)
print('minimal recurrence from seed',max(S.degree(num,x)+1,S.degree(q,x)), 'eventual',d)
print('N500',seq[500],'N1000',seq[1000]);print('N100',seq[100]);print('N479',seq[479])
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
M=sp.lil_matrix((n,n),dtype=int)
for i,row in enumerate(edges):
 for j,m in row.items():M[i,j]=m
_,labels=connected_components(M.tocsr(),directed=True,connection='strong');groups=Counter(labels);print('SCC sizes',Counter(groups.values()))
print('matrix charpoly',S.factor(S.Matrix(M.toarray()).charpoly(x).as_expr()))
with open(D/'population.csv','w') as f:
 w=csv.writer(f);w.writerow(['generation','population']);w.writerows(enumerate(seq))
with open(D/'polynomial.csv','w') as f:
 w=csv.writer(f);w.writerow(['power','coefficient']);w.writerows(zip(range(d,-1,-1),coef))
(D/'generating_function.txt').write_text('G(z) = A(z)/B(z)\nA(z) = '+str(S.expand(num)).replace('x','z')+'\nB(z) = '+str(S.factor(q)).replace('x','z')+'\n')
