import json, random, collections, time, sys
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
D=Path(__file__).parent

def load(p):
 g=json.load(open(p)); E=[{int(j):int(k) for j,k in r.items()} for r in g['edges']];n=len(E)
 r=[i for i,d in enumerate(E) for j in d];c=[j for d in E for j in d];M=csr_matrix(([1]*len(r),(r,c)),shape=(n,n));_,labels=connected_components(M,directed=True,connection='strong');counts=collections.Counter(labels);core={i for i,l in enumerate(labels) if l==counts.most_common(1)[0][0]};return E,core

def graph(E,core):
 out={i:set(E[i])&core for i in core};inc={i:set() for i in core}
 for i,rr in out.items():
  for j in rr:inc[j].add(i)
 return out,inc

def run(E,core,seed,mode):
 rng=random.Random(seed); out,inc=graph(E,core);F=set();order=[]
 def remove(v, contract):
  p=inc[v]-{v};s=out[v]-{v};
  for i in p:out[i].remove(v)
  for j in s:inc[j].remove(v)
  del out[v];del inc[v]
  if contract:
   for i in p:out[i].update(s)
   for j in s:inc[j].update(p)
   order.append(v)
  else:F.add(v)
 while out:
  # contraction for vertices with a unique incoming or outgoing neighbor; self-loop retained
  while True:
   loops=[i for i in out if i in out[i]]
   if loops:
    for i in loops:remove(i,False)
   easy=[i for i in out if min(len(out[i]),len(inc[i]))<=1]
   if not easy:break
   for i in easy:
    if i not in out:continue
    if i in out[i]:remove(i,False)
    elif min(len(out[i]),len(inc[i]))<=1:remove(i,True)
  if not out:break
  if mode==0:score=lambda i: (len(out[i])*len(inc[i]),rng.random())
  if mode==1:score=lambda i: (min(len(out[i]),len(inc[i])),len(out[i])+len(inc[i]),rng.random())
  if mode==2:score=lambda i: (len(out[i])*len(inc[i])*rng.uniform(.65,1.35),)
  if mode==3:score=lambda i: (len(out[i]&inc[i]),len(out[i])*len(inc[i])*rng.uniform(.8,1.2))
  if mode==4:score=lambda i: (len(out[i])+len(inc[i])+rng.uniform(0,4),)
  v=max(out,key=score);remove(v,False)
 return F

def topo(E,core,F):
 I=core-F;deg=dict.fromkeys(I,0)
 for i in I:
  for j in E[i]:
   if j in I:deg[j]+=1
 q=[i for i in I if not deg[i]]
 for i in q:
  for j in E[i]:
   if j in I:
    deg[j]-=1
    if not deg[j]:q.append(j)
 return q if len(q)==len(I) else None

def prune(E,core,F,rng):
 F=set(F);a=list(F);rng.shuffle(a)
 for i in a:
  F.remove(i)
  if topo(E,core,F) is None:F.add(i)
 return F

if __name__=='__main__':
 p=Path(sys.argv[1]) if len(sys.argv)>1 else D/'population_quotient.json';E,core=load(p);print('core',len(core),flush=True);best=set(core); start=time.time()
 for k in range(50):
  F=run(E,core,k,k%5);assert topo(E,core,F) is not None
  if len(F)<=len(best)+5:F=prune(E,core,F,random.Random(k))
  if len(F)<len(best):
   best=F; print(k,'best',len(F),'elapsed',round(time.time()-start,2),flush=True);json.dump({'source':p.name,'core':sorted(core),'retained':sorted(best),'topological_order':topo(E,core,best)},open(D/'feedback_certificate.json','w'))
 print('finished',time.time()-start,flush=True)
