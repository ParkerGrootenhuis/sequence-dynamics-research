"""Independent integer checks; optionally reconstruct modular degree lists with C++."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import csv,json,subprocess,tempfile,sys
D=Path(__file__).resolve().parent
f=json.load(open(D/'core_noncyclo.json')); fac=json.load(open(D/'factor_exact.json'));A,B=fac['G'],fac['H']; c=json.load(open(D/'factor_degree_certificate.json'))
assert len(A)==490 and len(B)==613 and A[0]==B[0]==1
z=[0]*(len(A)+len(B)-1)
for i,a in enumerate(A):
 for j,b in enumerate(B):z[i+j]+=a*b
assert z==f
print('PASS exact integer factorization degrees 489 and 612',flush=True)
poss=set(range(1,551))
for p,ds in c['primes'].items():
 assert sum(ds)==1101
 if '--recompute' in sys.argv:
  with tempfile.TemporaryDirectory() as tmp:
   exe=str(Path(tmp)/'mod');subprocess.run(['g++','-O3',f'-DPRIME={p}',str(D/'modp_repeated.cpp'),'-o',exe],check=True)
   out=subprocess.check_output([exe,p,'550'],input=' '.join(map(str,f[::-1])),text=True).splitlines()
   got=[int(a) for line in out[:-1] for a,b in [line.split()] for _ in range(int(b))];remaining=int(out[-1].split()[-1]);assert out[-1].startswith('remaining degree')
   if remaining:got.append(remaining)
   assert sorted(got)==sorted(ds),(p,got,ds)
 s={0}
 for d in ds:s|={x+d for x in s}
 poss&=s;print('prime',p,'possible smaller degrees',len(poss),flush=True)
assert poss=={489}; print('PASS both factors irreducible (any further split gives smaller factor degree <489)',flush=True)
L=F(1106976476268,10**12); U=F(1106976476269,10**12)
def interval(c,L,U):
 lo=hi=F(c[0]);
 for v in c[1:]:
  vals=[lo*L,lo*U,hi*L,hi*U];lo=min(vals)+v;hi=max(vals)+v
 return lo,hi
def sign(c,a,b):
 n=c[0];q=1
 for v in c[1:]:q*=b;n=n*a+v*q
 return (n>0)-(n<0)
assert interval(B,L,U)[0]>0
assert interval([a*(len(A)-1-i) for i,a in enumerate(A[:-1])],L,U)[0]>0
assert sign(A,L.numerator,L.denominator)<0 and sign(A,U.numerator,U.denominator)>0
print('PASS unique root in inherited Perron bracket, degree 489; other factor positive throughout',flush=True)
scale=10**30;lo=int(L*scale);hi=int(U*scale)
while hi-lo>1:
 mid=(lo+hi)//2
 if sign(A,mid,scale)>0:hi=mid
 else:lo=mid
assert sign(A,lo,scale)<0 and sign(A,hi,scale)>0
print('PASS refined exact interval:',str(lo)[0]+'.'+str(lo)[1:],str(hi)[0]+'.'+str(hi)[1:],flush=True)
for fn,pol in [('DS_core_minimal_degree489.csv',A),('DS_other_degree612.csv',B)]:
 with open(D/fn,'w') as file:
  w=csv.writer(file);w.writerow(['degree','coefficient']);w.writerows((len(pol)-1-i,a) for i,a in enumerate(pol))
