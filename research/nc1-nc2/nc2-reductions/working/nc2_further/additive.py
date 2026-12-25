import json,collections as C,numpy as np
from pathlib import Path
D=Path(__file__).parent
q=json.load(open(D/'population_quotient.json')); m=json.load(open(D.parent/'nc2_reduction/maximal_graph_population_quotient.json')); c=json.load(open(D/'compound.json')); W=np.array(q['weights']);E=[{int(j):k for j,k in r.items()} for r in q['edges']];n=len(E)
# All compound population classes have a certified expansion into maximal population classes.
exp=[C.Counter(m['class_of_state'][j] for j in c['compound_states'][i]) for i in q['representatives']]
M=np.empty((n,128),dtype=np.uint64);v=W.astype(np.uint64)
for t in range(128):
 M[:,t]=v; v=np.array([sum(int(v[j])*k for j,k in r.items())%2**64 for r in E],dtype=np.uint64)
keys=[a.tobytes() for a in M];print('distinct signatures',len(set(keys)),flush=True)
rng=np.random.default_rng(4522);h=M@rng.integers(0,2**64-1,128,dtype=np.uint64);lookup=C.defaultdict(list)
for i,x in enumerate(h):lookup[int(x)].append(i)
exact={};ambig=[];matches=0
for i in sorted(range(n),key=lambda i:(W[i],i)):
 cand=np.flatnonzero(W<W[i]);tar=h[i]-h[cand];res=[]
 for a,t in zip(cand,tar):
  for b in lookup.get(int(t),[]):
   if a>b or W[a]+W[b]!=W[i] or not np.array_equal(M[a]+M[b],M[i]):continue
   matches+=1
   if exp[a]+exp[b]==exp[i]:res.append((int(a),int(b)))
   else:ambig.append((i,int(a),int(b)))
 if res:exact[i]=res
print('pair matches',matches,'exact expansion identities',len(exact),'unresolved identities',len(ambig),flush=True)
# Independently exact proof for all remaining candidate identities using all n first outputs.
# Compute only coordinates needed; Python ints throughout.
if ambig:
 v=list(map(int,W));alive=ambig
 for t in range(n):
  alive=[(i,a,b) for i,a,b in alive if v[i]==v[a]+v[b]]
  if not alive:break
  if t+1<n:v=[sum(k*v[j] for j,k in r.items()) for r in E]
 print('remaining exact identities',len(alive),'tested',t+1,'outputs',flush=True)
 for i,a,b in alive:exact.setdefault(i,[]).append((a,b))
# Replace in increasing length order, strictly smaller components ensures termination.
base={};chosen={}
for i in sorted(range(n),key=lambda i:(W[i],i)):
 if i in exact:
  a,b=min(exact[i],key=lambda p:(sum(base[p[0]].values())+sum(base[p[1]].values()),p));chosen[i]=[a,b];base[i]=base[a]+base[b]
 else:base[i]=C.Counter({i:1})
root=base[0];states=sorted(root);seen=set(states);out={}
for i in states:
 r=C.Counter()
 for j,k in E[i].items():
  for a,b in base[j].items():r[a]+=k*b
 out[i]=r
 for j in sorted(r):
  if j not in seen:seen.add(j);states.append(j)
ids={i:j for j,i in enumerate(states)};newE=[{ids[j]:k for j,k in out[i].items()} for i in states];newW=[int(W[i]) for i in states];newroot={ids[i]:k for i,k in root.items()}
print('final reachable population-only states',len(states),'deleted identities',len(chosen),'max expansion multiplicity',max(sum(r.values()) for r in base.values()),flush=True)
c0={0:1};c1=newroot
for t in range(201):
 assert sum(int(W[i])*k for i,k in c0.items())==sum(newW[i]*k for i,k in c1.items())
 def advance(c,E):
  r=C.Counter()
  for i,k in c.items():
   for j,l in E[i].items():r[j]+=k*l
  return r
 c0=advance(c0,E);c1=advance(c1,newE)
json.dump({'weights':newW,'edges':newE,'root':newroot,'original_state_ids':states,'identities':chosen,'expansions':{i:dict(r) for i,r in base.items()}},open(D/'additive_population.json','w'),separators=(',',':'))
print('verified counts 0..200')
