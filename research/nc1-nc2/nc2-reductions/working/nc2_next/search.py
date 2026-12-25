import sys,json,random,time,math,collections as C,csv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'nc2_feedback'))
from extend_factor import *
D=Path(__file__).parent
src=D.parent/'nc2_feedback'/'positive_tail_population.json'

def aug(A,w,s,method,side):
 n=len(A)
 if side=='s': X=A+[s];nc=n
 elif side=='w': X=[dict(r) for r in A];nc=n+1
 else:X=A;nc=n
 if side=='w':
  for i,r in enumerate(X):r[n]=w[i]
 if method=='row':U,V=factorrow(X)
 elif method=='col':
  Ut,Vt=factorrow(transpose(X,nc));U,V=transpose(Vt,len(X)),transpose(Ut,len(Vt))
 elif method=='subrow':U,V=row_sub(X)
 elif method=='subcol':
  Ut,Vt=row_sub(transpose(X,nc));U,V=transpose(Vt,len(X)),transpose(Ut,len(Vt))
 else:raise ValueError(method)
 if side=='s':ns=U.pop();nw=vec(V,w)
 elif side=='w':nw=[r.pop(n,0) for r in V];ns=mul([s],U)[0]
 else:ns=mul([s],U)[0];nw=vec(V,w)
 if not all(nw):return None
 return U,V,ns,nw

def main():
 p=D/'current.json';g=json.load(open(p if p.exists() else src));A=loadrows(g['edges']);w=g['weights'];s={int(i):k for i,k in g['initial'].items()};prefix=g.get('prefix',[int(r[1]) for r in list(csv.reader(open(D.parent/'nc2_feedback'/'populations_0_400.csv')))[1:62]]);history=g.get('factors',[]);best=g.get('best',len(A)+len(prefix));stale=g.get('stale',0);start=time.time();rng=random.Random(420+len(history));
 for step in range(int(sys.argv[1])):
  opts=[]
  def add(U,V,ns,nw,side,method):
   if len(V)+(side=='shift')>len(A)+1:return
   B=mul(V,U)
   if B==A or sum(map(len,B))>min(65000,1.7*sum(map(len,A))):return
   opts.append((len(V)+(side=='shift'),sum(map(len,B)),side,method,U,V,B,ns,nw))
  for side in ['s','w','shift']:
   for method in ['row','col','subrow','subcol']:
    # Augment only when cheap; expensive subtractions on the dense initial/output profiles aren't needed for first pass.
    if side!='shift' and method.startswith('sub'):continue
    f=aug(A,w,s,method,side)
    if f is not None:add(*f,side,method)
  for method,fn in [('cover',cover),('cover_rev',lambda a:cover(a,True)),('tcover',lambda a:trfactor(a,cover)),('tcover_rev',lambda a:trfactor(a,lambda b:cover(b,True)))]:
   U,V=fn(A);add(U,V,mul([s],U)[0],vec(V,w),'shift',method)
  if not opts:break
  opts.sort(key=lambda o:o[:2]);o=opts[0] if stale<2 or opts[0][0]<len(A) else rng.choice(opts[:min(6,len(opts))]);cost,edges,side,method,U,V,B,ns,nw=o
  assert mul(U,V)==A
  if side=='s':assert mul([ns],V)[0]==s
  if side=='w':assert vec(U,nw)==w
  if side=='shift':prefix.append(sum(k*w[i] for i,k in s.items()))
  history.append(dict(side=side,method=method,U=U,V=V));A,w,s=B,nw,ns
  total=len(A)+len(prefix)
  print(len(history),side,method,len(A),len(prefix),total,edges,round(time.time()-start,1),flush=True)
  if total<best:
   best=total;stale=0
   json.dump(dict(edges=A,weights=w,initial=s,prefix=prefix,factors=history,best=best),open(D/'best.json','w'),separators=(',',':'))
  else:stale+=1
  if time.time()-start>12:break
 json.dump(dict(edges=A,weights=w,initial=s,prefix=prefix,factors=history,best=best,stale=stale),open(p,'w'),separators=(',',':'))
if __name__=='__main__':main()
