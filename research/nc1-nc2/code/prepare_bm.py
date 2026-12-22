import json,sympy as sp
from pathlib import Path
D=Path(__file__).parent
for s in (1,2):
 d=json.load(open(D/f'graph{s}.json')); n=len(d['states']);e=d['edges']; assert all(x is not None for x in e)
 for name,ix in [('full',list(range(n))),('core',sorted(d['scc'][0][2]))]:
  ids={i:j for j,i in enumerate(ix)};edges=[(ids[i],ids[int(j)],c) for i in ix for j,c in e[i].items() if int(j) in ids]
  with open(D/f'bm{s}_{name}.in','w') as f:
   print(len(ix),len(edges),file=f);print('\n'.join(' '.join(map(str,x)) for x in edges),file=f);print(' '.join(str(len(d['states'][i][0])) for i in ix),file=f);print(0,file=f)
   p=1000000007
   for _ in range(36):print(p,file=f);p=int(sp.nextprime(p))
