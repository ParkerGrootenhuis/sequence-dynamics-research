import sys,json,random,time
from pathlib import Path
D=Path(__file__).parent;sys.path.insert(0,str(D.parent/'nc2_feedback'));from extend_factor import *
D=Path(__file__).parent
g=json.load(open(D/'rewritten.json'));A=loadrows(g['edges']);w=g['weights'];s=loadrows([g['initial']])[0];h=g['start_generation'];hist=[];rng=random.Random(239);best=len(A);stale=0
start=time.time()
for t in range(40):
 opts=[]
 for name,fn in [('row',factorrow),('col',lambda a:factor(a,'cols')),('subrow',row_sub),('subcol',lambda a:trfactor(a,row_sub)),('cover',cover),('tcover',lambda a:trfactor(a,cover)),('coverrev',lambda a:cover(a,True)),('tcoverrev',lambda a:trfactor(a,lambda b:cover(b,True)))]:
  U,V=fn(A)
  if len(V)>len(A):continue
  B=mul(V,U);cost=sum(map(len,B))
  if B==A or cost>150000:continue
  opts.append((len(V),cost,name,U,V,B))
 if not opts:break
 opts.sort(key=lambda o:o[:2]);o=opts[0] if opts[0][0]<len(A) or stale<2 else rng.choice(opts[:min(len(opts),5)]);dim,cost,name,U,V,B=o
 assert mul(U,V)==A
 s=mul([s],U)[0];w=vec(V,w);A=B;h+=1;hist.append(dict(method=name,U=U,V=V))
 if dim<best:
  best=dim;stale=0;json.dump(dict(edges=A,weights=w,initial=s,start_generation=h,factors=hist),open(D/'best_tail.json','w'),separators=(',',':'))
 else:stale+=1
 print(t+1,h,dim,cost,best,name,round(time.time()-start,1),flush=True)
 if time.time()-start>30 or stale>=8:break
