import sys,time,json,collections as C
from pathlib import Path
from search import *
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def row_factor_excluding(A,ignore=None):
 # Augmented output column is shared by every row, so don't index it for candidate retrieval.
 U=[{} for _ in A];V=[];bycol=C.defaultdict(list)
 for i in sorted(range(len(A)),key=lambda i:(sum(v for j,v in A[i].items() if j!=ignore),len(A[i]),i)):
  row=A[i].copy()
  while row:
   cand=set(j for c in row if c!=ignore for j in bycol[c]);can=[j for j in cand if all(row.get(c,0)>=v for c,v in V[j].items())]
   if not can:
    f=len(V);V.append(row.copy());U[i][f]=1
    for c in row:
     if c!=ignore:bycol[c].append(f)
    break
   f=max(can,key=lambda j:(sum(v for c,v in V[j].items() if c!=ignore),len(V[j]),-j));k=min(row[c]//v for c,v in V[f].items());U[i][f]=U[i].get(f,0)+k
   for c,v in V[f].items():
    row[c]-=k*v
    if not row[c]:del row[c]
 return U,V

def main():
 g=json.load(open(D/'best.json'));A=loadrows(g['edges']);w=g['weights'];s={int(i):k for i,k in g['initial'].items()};n=len(A);start=time.time();out=[]
 for side in ['s','w']:
  for method in ['subrow','subcol']:
   X=A+[s] if side=='s' else [dict(r)|{n:w[i]} for i,r in enumerate(A)]
   if method=='subrow':U,V=row_factor_excluding(X,n if side=='w' else None)
   else:
    T=transpose(X,n+(side=='w'));Ut,Vt=row_factor_excluding(T,n if side=='s' else None);U,V=transpose(Vt,len(X)),transpose(Ut,len(Vt))
   if side=='s':ns=U.pop();nw=vec(V,w)
   else:nw=[r.pop(n,0) for r in V];ns=mul([s],U)[0]
   print(side,method,len(V),'positive weights',all(nw),'secs',round(time.time()-start,2),flush=True)
   assert mul(U,V)==A
   if side=='s':assert mul([ns],V)[0]==s
   else:assert vec(U,nw)==w
   if all(nw) and len(V)<n:
    out.append((len(V),side,method,U,V,ns,nw))
 if out:
  _,side,method,U,V,ns,nw=min(out,key=lambda x:x[0]);g['edges']=mul(V,U);g['weights']=nw;g['initial']=ns;g['factors'].append(dict(side=side,method=method,U=U,V=V));g['best']=len(V)+len(g['prefix']);json.dump(g,open(D/'best.json','w'),separators=(',',':'));print('new best',g['best'])
if __name__=='__main__':main()
