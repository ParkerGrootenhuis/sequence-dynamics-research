import json, numpy as np
from collections import defaultdict,Counter
from pathlib import Path
D=Path(__file__).parent
src=D.parent/'nc2_reduction/maximal_graph.json'
d=json.load(open(src)); E=d['ordered_edges']; n=len(E); weights=np.array([len(s[0]) for s in d['states']],dtype=np.int64)
# Compute fingerprints of the first 128 length outputs, linear in each state's trajectory.
M=np.zeros((n,128),dtype=np.uint64); v=weights.astype(np.uint64)
for k in range(128):
 M[:,k]=v; v=np.array([sum((int(v[j]) for j in row))%2**64 for row in E],dtype=np.uint64)
keys=[row.tobytes() for row in M]; groups=defaultdict(list)
for i,k in enumerate(keys):groups[k].append(i)
reps=[g[0] for g in groups.values()]; eq={i:g[0] for g in groups.values() for i in g}
print('fingerprint classes',len(reps), 'groups sizes',Counter(map(len,groups.values())),flush=True)
rng=np.random.default_rng(42); h=M@rng.integers(0,2**64-1,128,dtype=np.uint64)
lookup={int(h[i]):i for i in reps}; assert len(lookup)==len(reps)
# for each state, find smaller representatives whose population sequences sum to its own
r=np.array(reps); pair={}; allpairs=0
for i in sorted(reps,key=lambda i:weights[i]):
 cand=r[weights[r]<weights[i]]; targets=h[i]-h[cand]
 matches=[]
 for a,t in zip(cand,targets):
  b=lookup.get(int(t))
  if b is not None and a<=b and weights[a]+weights[b]==weights[i] and np.array_equal(M[a]+M[b],M[i]): matches.append((int(a),b))
 if matches:pair[i]=matches;allpairs+=len(matches)
print('pair reducible',len(pair),'all pairs',allpairs,flush=True)
# choose representative pair with minimal eventual count of atoms
expr={}; choice={}
for i in sorted(reps,key=lambda i:weights[i]):
 if i in pair:
  a,b=min(pair[i],key=lambda ab:len(expr[ab[0]])+len(expr[ab[1]]));expr[i]=expr[a]+expr[b];choice[i]=[a,b]
 else:expr[i]=[i]
print('basis',sum(i not in pair for i in reps),'max expansion',max(map(len,expr.values())), 'root',expr[0],flush=True)
json.dump({'equivalence':eq,'representatives':reps,'pairs':choice,'expansions':{i:expr[eq[i]] for i in range(n)}},open(D/'candidate.json','w'))
