"""Independent row reconstruction and verification of certified cut signals."""
import json,csv
from itertools import groupby
from collections import Counter
from fractions import Fraction
from pathlib import Path
from grammar_reference import find,findlong,driven,norm,advance,val
from search import step
D=Path(__file__).parent

def tup(x):return tuple(tup(y) for y in x) if isinstance(x,list) else x
j=json.load(open(D/'graph30000.json'));states=[tup(s) for s in j['states']];rows=j['rows']
assert states[0]==(((1,1),),True,0,((),(0,)))
for i,row in enumerate(rows):
 r,edge,w,sig=states[i];z=val(sig)
 # Independently emit raw integer pairs, assign boundary counts to retained runs.
 word=[x for v,k in r for x in (1+abs(k-v),v)]
 if not edge and word[0]!=word[1]:word=word[1:]
 if z and (z==word[-1] or z!=w):word.append(z)
 out=tuple((v,len(list(g))) for v,g in groupby(word))
 offset=0
 for h,ch in enumerate(row):
  cr,ce,cw,cs=states[ch]
  assert out[offset:offset+len(cr)]==cr
  assert ce==(edge and h==0)
  offset+=len(cr)
  if h+1==len(row):assert (cw,cs)==(w,advance(sig))
  else:
   assert cw==out[offset][0]
   p=find(out[offset:offset+24])
   if not p and len(out)-offset<=16:p=driven(out[offset:],w,advance(sig))
   if not p and len(out)>36:p=findlong(out[offset:offset+64])
   assert p==cs,(i,h,p,cs)
 assert offset==len(out)
print('PASS all',len(rows),'grammar rows and cut certificates')
# Ordered-word equality through t=100, using independent groupby implementation.
a=(1,);blocks=[0]
for t in range(101):
 b=tuple(v for i in blocks for v,k in states[i][0] for _ in range(k));assert a==b,(t,len(a),len(b));
 if t<100:a=step(a);blocks=[j for i in blocks for j in rows[i]]
print('PASS ordered word equality through generation 100')
# Exact counts, no unresolved states visited through 249.
counts=Counter({0:1});lengths=[sum(k for v,k in r) for r,*_ in states]
coverage=list(csv.DictReader(open(D/'coverage.csv')))
for t,r in enumerate(coverage):
 assert all(i<len(rows) for i in counts)
 assert sum(lengths[i]*m for i,m in counts.items())==int(r['certified_population'])
 if r['archive_population']:assert r['archive_population']==r['certified_population']
 q=Counter()
 for i,m in counts.items():
  for child in rows[i]:q[child]+=m
 counts=q
print('PASS all population counts through generation 249, archive through 138')
cert=json.load(open(D/'core_certificate.json'));ids=cert['ids'];V=dict(zip(ids,cert['v']));L,U,scale=(cert[x] for x in ('L','U','scale'))
assert all(V[i]>0 and L*V[i]<=scale*sum(V.get(j,0) for j in rows[i])<=U*V[i] for i in ids)
seen={0};stack=[0]
while stack:
 i=stack.pop()
 if i<len(rows):
  for j in rows[i]:
   if j not in seen:seen.add(j);stack.append(j)
assert set(ids)<=seen
print('PASS exact core eigenvector inequalities and reachability')
