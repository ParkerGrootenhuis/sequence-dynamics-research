"""Exact verifier of a further pruned graph extension. Only inert one-run
states are replaced by a dummy. Reconstructs every added split using a phase
indexed driven evolution; independently verifies unique frontier and safe DAG.
Usage: python verify_continuation.py [core_dir] [extension_graph]
"""
import json,sys,collections
from pathlib import Path
D=Path(__file__).resolve().parent
P=Path(sys.argv[1]) if len(sys.argv)>1 else D/'prior/core'
X=Path(sys.argv[2]) if len(sys.argv)>2 else D/'continuation/graph.json'
sys.path.insert(0,str(P))
from grammar_reference import find,findlong
from functools import lru_cache

def tup(x):return tuple(tup(y) for y in x) if isinstance(x,list) else x
def f(a):return 1+abs(a[0]-a[1])
def inert(s):
 r,e,w,(p,c)=s
 return len(r)==1 and not e and set(p+c)<={r[0][0],w}
def step(r,e,w,z):
 out=[]
 if e and f(r[0])!=r[0][0]:out.append((f(r[0]),1))
 for i,(v,k) in enumerate(r):
  nextv=r[i+1][0] if i+1<len(r) else w
  nextf=f(r[i+1]) if i+1<len(r) else z
  out.append((v,1+int(f((v,k))==v)+int(nextf==v)))
  if nextf not in (0,v,nextv):out.append((nextf,1))
 return tuple(out)
def advance(sig):
 p,c=sig
 return (p[1:],c) if p else (p,c[1:]+c[:1])
def norm(p,c):
 n=len(c)
 for d in range(1,n+1):
  if n%d==0 and c==c[:d]*(n//d):c=c[:d];break
 while p and p[-1]==c[-1]:p=p[:-1];c=c[-1:]+c[:-1]
 return p,c
@lru_cache(maxsize=30000)
def driven(r,w,sig):
 p,c=sig;plen=len(p);clen=len(c);seen={};out=[]
 for t in range(max(120,4*clen+plen)):
  j=t if t<plen else plen+(t-plen)%clen
  key=(r,j)
  if key in seen:
   a=seen[key];return norm(tuple(out[:a]),tuple(out[a:]))
  if len(r)>160:return None
  seen[key]=t;out.append(f(r[0]));z=p[j] if j<plen else c[j-plen]
  r=step(r,False,w,z)
 return None

def split(s):
 r,e,w,sig=s;p,c=sig;o=step(r,e,w,(p or c)[0]);sig=advance(sig);out=[];last=0
 for j in range(1,len(o)):
  q=find(o[j:j+24])
  if not q and len(o)-j<=16:q=driven(o[j:],w,sig)
  if not q and len(o)>36:q=findlong(o[j:j+64])
  if q:out.append((o[last:j],e and last==0,o[j][0],q));last=j
 out.append((o[last:],e and last==0,w,sig));return out

def check():
 old=json.load(open(P/'frontier30300_exploratory.json'));G=json.load(open(X));S=tup(G['states']);R=G['rows'];m=len(old['rows']);n=len(R)
 assert S[:len(old['states'])]==tup(old['states']) and R[:m]==old['rows']
 dummy=(((1,1),),False,2,((),(2,)));assert inert(dummy)
 for i in range(m,n):
  s=S[i];row=R[i]
  if inert(s):assert all(inert(S[j]) for j in row) and len(row)==1
  else:
   expected=tuple(dummy if inert(a) else a for a in split(s));assert expected==tuple(S[j] for j in row),(i,expected,row)
  if i%200==199:print('verified row',i,flush=True)
 # Inert leaves have one run forever; the known finite graph is unchanged.
 active=[i for i in range(n,len(S)) if not inert(S[i])];assert len(active)==1;front=active[0]
 adj=[([i] if inert(S[i]) else row) for i,row in enumerate(R)]+[[] for i in S[n:]]
 rev=[[] for s in S]
 for i,row in enumerate(adj):
  for j in row:rev[j].append(i)
 anc={front};q=[front]
 for i in q:
  for j in rev[i]:
   if j not in anc:anc.add(j);q.append(j)
 assert 0 in anc and all(sum(j in anc for j in adj[i])==1 for i in anc-{front})
 path=[];i=0
 while i!=front:
  assert i not in path;path.append(i);i=next(j for j in adj[i] if j in anc)
 assert set(path)|{front}==anc and path[1105]==30300
 extra={i for i in range(m,n) if not inert(S[i]) and i not in anc};degree={i:sum(j in extra for j in adj[i]) for i in extra};q=[i for i,k in degree.items() if not k]
 for i in q:
  for j in rev[i]:
   if j in degree:
    degree[j]-=1
    if degree[j]==0:q.append(j)
 assert len(q)==len(extra) and all(j not in anc for i in extra for j in adj[i])
 print('PASS rows',n-m,'new active path generations',len(path)-1105,'frontier',front,'generation',len(path),'runs',len(S[front][0]),'period',len(S[front][3][1]),'new safe transients',len(extra),flush=True)
 json.dump({'state_id':front,'generation':len(path),'state':S[front],'path':path[1105:]},open(D/'active_frontier_new.json','w'),indent=2)
 return S,R,path+[front]
if __name__=='__main__':check()
