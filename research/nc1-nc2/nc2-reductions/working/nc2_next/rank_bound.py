import json
from pathlib import Path
D=Path(__file__).parent

def rank(rows):
 piv={}
 for x in rows:
  while x:
   j=x.bit_length()-1
   if j in piv:x^=piv[j]
   else:piv[j]=x;break
 return len(piv)

def main():
 g=json.load(open(D/'best.json'));A=[tuple(int(j) for j,k in r.items() if k%2) for r in g['edges']];n=len(A);R=[1<<i for i in range(n)];r=n;seq=[n]
 for t in range(1,n+1):
  S=[]
  for row in A:
   x=0
   for j in row:x^=R[j]
   S.append(x)
  R=S;rr=rank(R);seq.append(rr);print(t,rr,flush=True)
  if rr==r:break
  r=rr
 json.dump({'field':2,'ranks':seq,'stable_rank':rr,'dimension':n},open(D/'rank_bound.json','w'))
if __name__=='__main__':main()
