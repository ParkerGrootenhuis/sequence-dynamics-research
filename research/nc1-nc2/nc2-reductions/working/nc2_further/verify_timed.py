import json,collections as C
from pathlib import Path
D=Path(__file__).parent
g=json.load(open(D/'graph.json'));t=json.load(open(D/'timed_grammar.json'));E=g['ordered_edges'];r=t['rules'];ports=t['ports']
for p,s in enumerate(r):
 path=s['phases'];assert path[0]==ports[p] and len(path)==s['duration'];assert all(E[i]==[j] for i,j in zip(path,path[1:]));assert len(E[path[-1]])>1 and E[path[-1]]==[ports[j] for j in s['offspring']]
assert t['phase_words']==[s[0] for s in g['states']]
active=[(t['root'],0)];full=[0]
for k in range(25):
 assert [r[p]['phases'][a] for p,a in active]==full
 active=[x for p,a in active for x in ([(p,a+1)] if a+1<r[p]['duration'] else [(j,0) for j in r[p]['offspring']])];full=[j for i in full for j in E[i]]
print('ordered timed verified',len(r),'types, 0..24')
g=json.load(open(D/'additive_population.json'));t=json.load(open(D/'timed_population.json'));E=[{int(j):k for j,k in row.items()} for row in g['edges']];W=g['weights'];r=t['rules'];ports=t['ports']
for p,s in enumerate(r):
 path=s['phases'];assert path[0]==ports[p] and len(path)==s['duration'];assert s['phase_weights']==[W[j] for j in path];assert all(E[i]=={j:1} for i,j in zip(path,path[1:]));assert sum(E[path[-1]].values())>1 and E[path[-1]]=={ports[int(j)]:k for j,k in s['offspring'].items()}
active=C.Counter({(int(i),0):k for i,k in t['root'].items()});full=C.Counter({int(i):k for i,k in g['root'].items()});assert {ports[i]:k for (i,a),k in active.items()}==full
for k in range(201):
 assert sum(r[p]['phase_weights'][a]*c for (p,a),c in active.items())==sum(W[i]*k for i,k in full.items())
 aa=C.Counter();ff=C.Counter()
 for (p,a),c in active.items():
  if a+1<r[p]['duration']:aa[p,a+1]+=c
  else:
   for j,m in r[p]['offspring'].items():aa[int(j),0]+=c*m
 for i,c in full.items():
  for j,m in E[i].items():ff[j]+=c*m
 active,full=aa,ff
print('population timed verified',len(r),'types, 0..200')
