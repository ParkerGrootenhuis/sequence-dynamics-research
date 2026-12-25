import json,collections as C,functools
from pathlib import Path
D=Path(__file__).parent
q=json.load(open(D/'population_quotient.json'));m=json.load(open(D.parent/'nc2_reduction/maximal_graph_population_quotient.json'));c=json.load(open(D/'compound.json'));W=q['weights'];E=[{int(j):k for j,k in r.items()} for r in q['edges']];n=len(E)
exp=[tuple(sorted(m['class_of_state'][j] for j in c['compound_states'][i])) for i in q['representatives']]; cnt=[C.Counter(x) for x in exp]; index=C.defaultdict(list); base={};chosen={}
for i in sorted(range(n),key=lambda i:(W[i],i)):
 @functools.lru_cache(None)
 def solve(t):
  if not t:return ()
  co=C.Counter(t);best=None
  for j in index[t[0]]:
   if W[j]>=W[i] or not cnt[j]<=co:continue
   rem=tuple(sorted((co-cnt[j]).elements()));r=solve(rem)
   if r is not None:
    s=(j,)+r
    if best is None or (len(s),s)<(len(best),best):best=s
  return best
 sol=solve(exp[i])
 if sol is None:
  base[i]=C.Counter({i:1});index[exp[i][0]].append(i)
 else:
  assert sum((cnt[j] for j in sol),C.Counter())==cnt[i];chosen[i]=sol;base[i]=C.Counter(sol)
print('exact multiset decompositions',len(chosen),'sizes',dict(C.Counter(map(len,chosen.values()))),'max constituent count',max(map(len,exp)),flush=True)
root=base[0];states=sorted(root);seen=set(states);out={}
for i in states:
 r=C.Counter()
 for j,k in E[i].items():
  for a,b in base[j].items():r[a]+=k*b
 out[i]=r
 for j in sorted(r):
  if j not in seen:seen.add(j);states.append(j)
ids={i:j for j,i in enumerate(states)};newE=[{ids[j]:k for j,k in out[i].items()} for i in states];newW=[W[i] for i in states];newroot={ids[i]:k for i,k in root.items()}
print('reachable population-only states',len(states),flush=True)
c0={0:1};c1=newroot
for t in range(201):
 assert sum(W[i]*k for i,k in c0.items())==sum(newW[i]*k for i,k in c1.items())
 def advance(c,E):
  r=C.Counter()
  for i,k in c.items():
   for j,l in E[i].items():r[j]+=k*l
  return r
 c0=advance(c0,E);c1=advance(c1,newE)
json.dump({'weights':newW,'edges':newE,'root':newroot,'original_state_ids':states,'identities':chosen},open(D/'multisum_population.json','w'),separators=(',',':'))
print('verified counts 0..200')
