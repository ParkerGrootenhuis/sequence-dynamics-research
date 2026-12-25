import json,subprocess,collections as C
from pathlib import Path
D=Path(__file__).parent;p=json.load(open(D.parent/'nc2_next/positive_tail_population.json'));A=[{int(j):k for j,k in r.items()} for r in p['edges']];n=len(A);s=[p['initial'].get(str(i),0) for i in range(n)]
# (Au+v, Av-u+v) = 0
M=[{**r,n+i:1} for i,r in enumerate(A)]+[{**{n+j:k for j,k in r.items()},i:-1} for i,r in enumerate(A)]
for i in range(n):M[n+i][n+i]=M[n+i].get(n+i,0)+1
E=[(i,j,k) for i,r in enumerate(M) for j,k in r.items() if k];inp=f'{2*n} {len(E)}\n'+'\n'.join(f'{i} {j} {k}' for i,j,k in E)+'\n';out=subprocess.check_output([str(D/'null')],input=inp.encode());vs=[list(map(int,r.split())) for r in out.decode().splitlines()[1:]];ex=[v for v in vs if all(sum(k*v[j] for j,k in r.items())==0 for r in M)];print('modular dimension',len(vs),'exact',len(ex),'supports',[sum(x!=0 for x in r) for r in ex]);print('s dot',[(sum(a*b for a,b in zip(s,v[:n])),sum(a*b for a,b in zip(s,v[n:]))) for v in ex]);json.dump(ex,open(D/'cubic_vectors.json','w'))
