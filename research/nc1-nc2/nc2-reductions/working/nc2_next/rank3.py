import json
from pathlib import Path
D=Path(__file__).parent
def add(x,y):
 a,b=x;c,d=y
 e=a|b;f=c|d
 return ((a&~f)|(c&~e)|(b&d),(b&~f)|(d&~e)|(a&c))
def rank(rows):
 piv={}
 for a,b in rows:
  while a|b:
   j=(a|b).bit_length()-1
   if j not in piv:piv[j]=(a,b);break
   c,d=piv[j]
   if ((a>>j)&1)==((c>>j)&1):c,d=d,c
   a,b=add((a,b),(c,d))
 return len(piv)
def main():
 g=json.load(open(D/'best.json'));A=[[(int(j),k%3) for j,k in r.items() if k%3] for r in g['edges']];n=len(A);R=[(1<<i,0) for i in range(n)];seq=[n]
 for t in range(1,n+1):
  S=[]
  for row in A:
   x=(0,0)
   for j,k in row:
    y=R[j];x=add(x,y if k==1 else y[::-1])
   S.append(x)
  R=S;rr=rank(R);seq.append(rr);print(t,rr,flush=True)
  if rr==seq[-2]:break
 json.dump({'field':3,'ranks':seq,'stable_rank':rr,'dimension':n},open(D/'rank3_bound.json','w'))
if __name__=='__main__':main()
