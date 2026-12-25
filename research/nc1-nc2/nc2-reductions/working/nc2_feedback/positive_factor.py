import json,collections as C,math,sys
from pathlib import Path
D=Path(__file__).parent

def mul(A,B):
 out=[]
 for row in A:
  c=C.Counter()
  for j,k in row.items():
   for i,l in B[j].items():c[i]+=k*l
  out.append(dict(c))
 return out

def vec(A,w):return [sum(k*w[j] for j,k in r.items()) for r in A]

def factor(A,mode):
 n=len(A); cols=[{} for _ in A]
 for i,row in enumerate(A):
  for j,k in row.items():cols[j][i]=k
 U=[{} for _ in A];V=[];groups={}
 # group columns whose input profiles are proportional; gcd normalization
 for j,c in enumerate(cols):
  if not c:continue
  d=math.gcd(*c.values()); key=tuple(sorted((i,k//d) for i,k in c.items()))
  groups.setdefault(key,{})[j]=d
 for key,r in groups.items():
  f=len(V);V.append(r)
  for i,k in key:U[i][f]=k
 # additionally group factors supported on single rows (already achieved above)
 # factor remaining rectangular shared blocks by rows rather than cols if requested
 if mode=='rows':
  Ut,Vt=factor(transpose(A),'cols');return transpose(Vt,len(A)),transpose(Ut,len(Vt))
 return U,V

def transpose(A,n=None):
 if n is None:n=len(A)
 B=[{} for _ in range(n)]
 for i,r in enumerate(A):
  for j,k in r.items():B[j][i]=k
 return B

def factorrow(A):
 # row variant robust dimensions
 groups={};U=[{} for _ in A];V=[]
 for i,c in enumerate(A):
  if not c:continue
  d=math.gcd(*c.values());key=tuple(sorted((j,k//d) for j,k in c.items()))
  if key not in groups:groups[key]=len(V);V.append(dict(key))
  U[i][groups[key]]=d
 return U,V

def main():
 p=D/'population_quotient.json';g=json.load(open(p));A=[{int(j):int(k) for j,k in r.items()} for r in g['edges']];w=g['weights'];init={0:1};history=[]; shift=0;prefix=[];print('start',len(A),flush=True)
 while True:
  candidates=[factor(A,'cols'),factorrow(A)]
  U,V=min(candidates,key=lambda uv:len(uv[1]));
  if len(V)>=len(A):break
  assert mul(U,V)==A
  B=mul(V,U);prefix.append(sum(k*w[i] for i,k in init.items()));init=mul([init],U)[0];w=vec(V,w);history.append({'U':U,'V':V});shift+=1;A=B
  print('shift',shift,'dim',len(A),'edges',sum(map(len,A)),flush=True)
 json.dump({'source':p.name,'shift':shift,'prefix':prefix,'weights':w,'initial':init,'edges':A,'factors':history},open(D/'positive_factorization.json','w'),separators=(',',':'))
 print('done',len(A),flush=True)
if __name__=='__main__':main()
