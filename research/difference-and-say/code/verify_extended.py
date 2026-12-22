from pathlib import Path
from collections import Counter
import json,csv
D=Path(__file__).parent
j=json.load(open(D/'graph30000.json'));s=j['states'];r=j['rows'];lens=[sum(k for v,k in a[0]) for a in s];core=set(json.load(open(D/'core_certificate.json'))['ids']);d=Counter({0:1});data=list(csv.DictReader(open(D/'coverage_extended.csv')))
for t,a in enumerate(data):
 assert int(a['generation'])==t
 n=sum(lens[i]*v for i,v in d.items());q=sum(lens[i]*v for i,v in d.items() if i in core);f=sum(lens[i]*v for i,v in d.items() if i>=len(r))
 assert (n,q,f)==tuple(int(a[k]) for k in ('certified_population','core_population','frontier_population'))
 if a['archive_population']:assert n==int(a['archive_population'])
 if t==len(data)-1:break
 assert f==0
 b=Counter()
 for i,v in d.items():
  for k in r[i]:b[k]+=v
 d=b
assert t==869 and f==51
print('PASS exact compressed population through generation 869; first unresolved mass 51')
# Exact factorization and rational root signs.
p=json.load(open(D/'core_polynomial.json'));h=json.load(open(D/'core_noncyclo.json'));q=[0]*(len(h)+19)
for i,a in enumerate(h):
 for j in range(20):q[i+j]+=a
assert p==q+[0]*138
c=json.load(open(D/'core_certificate.json'));L,U,b=c['L'],c['U'],c['scale']
def sign(a,b):
 acc=h[0];powb=1
 for q in h[1:]:powb*=b;acc=acc*a+q*powb
 return (acc>0)-(acc<0)
assert sign(L,b)==-1 and sign(U,b)==1
print('PASS factorization and exact rational endpoint signs')
