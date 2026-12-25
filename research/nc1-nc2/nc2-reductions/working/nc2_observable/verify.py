import json,csv,collections as C,math
from pathlib import Path
D=Path(__file__).parent
read=lambda p:json.load(open(p))
rows=lambda a:[{int(j):int(k) for j,k in r.items()} for r in a]
def mul(A,B):
 out=[]
 for r in A:
  v=C.Counter()
  for j,k in r.items():
   for l,m in B[j].items():v[l]+=k*m
  out.append({j:k for j,k in v.items() if k})
 return out
def mv(A,x):return [sum(k*x[j] for j,k in r.items()) for r in A]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def step(s,A):return mul([s],A)[0]
def weight(s,w):return sum(k*w[i] for i,k in s.items())
p=read(D.parent/'nc2_next/positive_tail_population.json');A=rows(p['edges']);w=p['weights'];s=rows([p['initial']])[0];n=len(A);sd=[s.get(i,0) for i in range(n)]
# All changes preserve the reachable row vector, not just its scalar output.
g=read(D/'rewritten.json');Ar=[r.copy() for r in A]
for update in g['updates']:
 x=[0]*n
 for i,k in update['direction'].items():x[int(i)]=k
 ax=mv(A,x);assert dot(sd,x)==dot(sd,ax)==0 and mv(A,ax)==ax
 j,k=update['col'],update['scale']
 for i,c in enumerate(x):
  if not c:continue
  v=Ar[i].get(j,0)+k*c;assert v>=0
  if v:Ar[i][j]=v
  else:Ar[i].pop(j,None)
assert Ar==rows(g['edges']);print('verified',len(g['updates']),'positive trajectory-preserving rewrites')
# Reconstruct exact positive factorization chain.
h=read(D/'best_tail.json');B=Ar;v=w.copy();y=s.copy();t=p['start_generation'];prefix=[]
for f in h['factors']:
 U,V=rows(f['U']),rows(f['V']);assert all(k>0 for r in U+V for k in r.values());assert mul(U,V)==B;prefix.append(weight(y,v));y=step(y,U);v=mv(V,v);B=mul(V,U);t+=1
assert (B,v,y,t)==(rows(h['edges']),h['weights'],rows([h['initial']])[0],h['start_generation']);assert all(k>0 for k in v);print('verified',len(h['factors']),'factorizations, positive tail',len(B),'start',t)
json.dump(dict(edges=B,weights=v,initial=y,start_generation=t),open(D/'positive_tail_population.json','w'),separators=(',',':'))
# Exact signed quotient certificate (integer division of stored common denominator).
q=read(D/'signed_quotient.json');d=q['denominator'];P=q['pivots'];R=q['retained'];assert sorted(P+R)==list(range(n));assert all(k%d==0 for r in q['edges'] for k in r.values());assert all(k%d==0 for k in q['weights']);assert all(k%d==0 for r in q['lift'] for k in r)
K=[[k//d for k in r] for r in q['lift']];L=[{i:1,**{j:k for j,k in zip(P,r) if k}} for i,r in zip(R,K)];S=[{int(j):k//d for j,k in r.items()} for r in q['edges']];W=[k//d for k in q['weights']];z=rows([q['initial']])[0];assert step(z,L)==s;assert mv(L,w)==W;assert mul(L,A)==mul(S,L);assert all(k>0 for k in W)
# Check exact seven independent invariant relations, and identify annihilated spectral factors.
X=q['relations'];assert len(X)==7
for i,x in enumerate(X):
 ax=mv(A,x);assert dot(sd,x)==0 and dot(sd,ax)==0
 if i<3:assert ax==x
 else:assert all(a+b+c==0 for a,b,c in zip(mv(A,ax),ax,x))
from sympy import Matrix
assert Matrix([[X[j][i] for j in range(7)] for i in P]).det()!=0
print('verified exact integer signed quotient',len(S),'negative entries',sum(k<0 for r in S for k in r.values()),'all weights positive')
json.dump(dict(edges=S,weights=W,initial=z,start_generation=p['start_generation'],pivots=P,retained=R,lift=K,relations=X),open(D/'signed_integer_quotient.json','w'),separators=(',',':'))
# Independent exact sequence checks on all three models.
x=s.copy();a=z.copy();b=y.copy();result=[]
for g0 in range(p['start_generation'],601):
 m=weight(x,w);assert weight(a,W)==m
 if g0>=t:assert weight(b,v)==m;b=step(b,B)
 else:assert prefix[g0-p['start_generation']]==m
 result.append((g0,m));x=step(x,A);a=step(a,S)
with open(D/'population_checks_72_600.csv','w') as f:csv.writer(f).writerows([['generation','population']]+result)
print('all exact comparisons 72..600 passed')
# The minimal polynomial is inherited; independently certify exact factor structure and Newton traces.
full=read(D.parent/'nc2_reduction/neighbour_count_poly/poly2_full.json');assert full[-16:]==[0]*16 and full[-17]!=0;Q=full[:-16];assert len(Q)==1538 and Q[:2]==[1,1]
from sympy import Poly, symbols
x=symbols('x');poly=Poly.from_list(Q,x);div=Poly((x-1)*(x*x+x+1)*(x+1),x);H,rem=divmod(poly,div);assert rem.is_zero and H.degree()==1533 and H.eval(1)!=0 and H.eval(-1)!=0 and H.rem(Poly(x*x+x+1,x))!=0
T=[len(Q)-1]
for k in range(1,301):T.append(-k*Q[k]-sum(Q[j]*T[k-j] for j in range(1,k)))
assert T[1]==T[5]==-1;json.dump(dict(minimal_tail_degree=1537,positive_dimension_lower_bound=1538,trace_powers_Q=T[1:],conditional_1538_extra_factor='x-1'),open(D/'trace_obstruction.json','w'));print('verified Q degree',len(Q)-1,'trace 1 and 5',T[1],T[5])
