"""Exact factor isolation certificates. Run from this folder. --recompute uses g++.
The prior handoff supplies the checked finite grammar and scalar annihilator proof.
"""
import csv,json,subprocess,sys,tempfile
from pathlib import Path
D=Path(__file__).resolve().parent
PRIMES={1:[5,11,13,17,19,23],2:[2,5,17]}
ROOTS={1:(1422928778675,1422928778677),2:(1486343964363,1486343964364)}
def mul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
def sign_at(a,n,d):
 v=a[0];q=1
 for c in a[1:]:q*=d;v=v*n+c*q
 return (v>0)-(v<0)
cert={}
for s in (1,2):
 a=json.loads((D/f'rem{s}.json').read_text());p=json.loads((D/f'poly{s}_core.json').read_text());n=len(a)-1
 assert a[0]==1
 assert mul(mul(a,[1,-1]),([1]*7 if s==1 else [1,1,1]))==p
 lo,hi=ROOTS[s];signs=[sign_at(a,j,10**12) for j in (lo,hi)];assert signs[0]*signs[1]==-1
 possible=set(range(1,n//2+1));steps=[]
 for prime in PRIMES[s]:
  log=D/(f'mod{s}_2.log' if prime==2 else f'full{s}_{prime}.log')
  saved=log.read_text().strip()
  if '--recompute' in sys.argv:
   if prime==2:
    out=subprocess.check_output([sys.executable,str(D/'mod2.py'),str(D/f'rem{s}.json')],text=True)
   else:
    with tempfile.TemporaryDirectory() as tmp:
     exe=Path(tmp)/'modp'
     subprocess.run(['g++','-O3',f'-DPRIME={prime}',str(D/'modp_fast.cpp'),'-o',str(exe)],check=True)
     out=subprocess.check_output([str(exe),str(prime),str(n)],input=' '.join(str(c%prime) for c in a[::-1]),text=True)
   assert out.strip()==saved,(s,prime,out,saved)
  lines=saved.splitlines();ds=[]
  for l in lines[:-1]:
   d,k=map(int,l.split());ds += [d]*k
  assert lines[-1].startswith('remaining degree ')
  r=int(lines[-1].split()[-1]);ds += [r] if r else []
  assert sum(ds)==n
  sums={0}
  for d in ds:sums|={k+d for k in sums}
  possible&=sums
  steps.append(dict(prime=prime,modular_factor_degrees=ds,possible_smaller_degrees=sorted(possible)))
  print(f'NC{s} mod {prime}: {ds}; surviving proper degrees: {len(possible)}')
 assert not possible
 cert[s]=dict(degree=n,root_bracket=[lo,hi,10**12],signs=signs,steps=steps,irreducible=True)
 print(f'PASS NC{s}: exact multiplication, root signs {signs}, irreducible degree {n}')
 with (D/f'NC{s}_minimal_growth_polynomial.csv').open('w') as f:
  w=csv.writer(f);w.writerow(['degree','coefficient']);w.writerows(zip(range(n,-1,-1),a))
json.dump(cert,(D/'irreducibility_certificate.json').open('w'),indent=2)
