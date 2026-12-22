"""Standard-library verifier for the regenerated seed-0 grammar and scalar recurrence.
Does not independently certify the irreducibility stated by Comes (2022).
"""
from reconstruct import build,step,ROOT
import json,csv,math
from collections import deque
from fractions import Fraction
from decimal import Decimal,localcontext
w,e=build(); stored=json.loads((ROOT/'grammar.json').read_text()); assert w==stored['words'] and [{str(k):v for k,v in r.items()} for r in e]==stored['edges']
assert len(w)==714 and max(map(len,w))==45460 and max(max(r.values()) for r in e)==1593
# Primitive graph: every state reachable from 10 (BFS construction); reverse reachability and gcd of edge-level differences.
rev=[[] for _ in w]
for i,row in enumerate(e):
    for j in row: rev[j].append(i)
seen={0}; todo=[0]
for i in todo:
    for j in rev[i]:
        if j not in seen: seen.add(j); todo.append(j)
assert len(seen)==714
dist={0:0}; todo=[0]
for i in todo:
    for j in e[i]:
        if j not in dist: dist[j]=dist[i]+1; todo.append(j)
g=0
for i,row in enumerate(e):
    for j in row: g=math.gcd(g,dist[i]+1-dist[j])
assert g==1
q=[int(r['coefficient']) for r in csv.DictReader((ROOT/'Stuttering_look_and_say.csv').open())]; d=len(q)-1; assert d==415 and q[0]==1
# 714 consecutive zeros imply all further zeros via Cayley-Hamilton on the 714-state matrix.
a=[0]*len(w); a[0]=1; s=[]
for n in range(2*len(w)+1):
    s.append(sum(len(v)*c for v,c in zip(w,a)))
    b=[0]*len(w)
    for i,row in enumerate(e):
        if a[i]:
            for j,c in row.items(): b[j]+=c*a[i]
    a=b
assert [1]+s==list(map(int,(ROOT/'lengths.txt').read_text().split()))
assert len(s)-d>=714
assert all(sum(c*v for c,v in zip(q,s[i-d:i+1][::-1]))==0 for i in range(d,len(s)))
r0=sum(c*v for c,v in zip(q,([1]+s)[:d+1][::-1]))
assert r0==0
assert (ROOT/'recurrence.csv').read_bytes()==(ROOT/'Stuttering_look_and_say.csv').read_bytes()
# Numerical root display only, not a standalone rational isolation certificate.
with localcontext() as ctx:
    ctx.prec=70
    x=Decimal('1.4453300117263481')
    for _ in range(12):
        val=Decimal(q[0]); der=Decimal(0)
        for c in q[1:]: der=der*x+val; val=val*x+c
        x-=val/der
print('PASS: exact grammar; 714 states, strongly connected and period 1.')
print('PASS:',len(s)-d,'exact zero recurrence residuals; all subsequent follow by Cayley-Hamilton.')
print('Residual for recurrence starting at generation zero:',r0)
print('Root approximation:',x)
print('Irreducibility: attributed to Comes, 2022, not independently verified here.')
