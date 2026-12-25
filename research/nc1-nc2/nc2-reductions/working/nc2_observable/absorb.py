import json,subprocess,collections as C,numpy as np
from pathlib import Path
D=Path(__file__).parent;p=json.load(open(D.parent/'nc2_next/positive_tail_population.json'));A=[{int(j):k for j,k in r.items()} for r in p['edges']];w=p['weights'];s=[p['initial'].get(str(i),0) for i in range(len(A))]
# Remove only the period-three block; retain everything else including period two.
cyc=[1,17,199];core=[i for i in range(len(A)) if i not in cyc];cmap={i:k for k,i in enumerate(core)};n=len(core);N=3*n+1
# For each peripheral state i, solve T_i C - sum_j D_ij T_j = F_i, T_i w_core = w_i.
# Homogeneous augmented system with final unknown h; seek h=1.
# Existing null.cpp supports square system, so use a variant with separate row and column sizes.
code=(D/'null.cpp').read_text();code=code.replace('int n,m;cin>>n>>m;vector<map<int,int>> A(n);vector<set<int>> col(n);','int nr,n,m;cin>>nr>>n>>m;vector<map<int,int>> A(nr);vector<set<int>> col(n);').replace('vector<int> piv(n,-1),order;vector<bool> used(n),usedc(n);vector<vector<pair<int,int>>> R(n);','vector<int> piv(nr,-1),order;vector<bool> used(nr),usedc(n);vector<vector<pair<int,int>>> R(nr);').replace('for(int r=0;r<n;r++)','for(int r=0;r<nr;r++)');(D/'null_rect.cpp').write_text(code);subprocess.run(['g++','-O3','-o',str(D/'null_rect'),str(D/'null_rect.cpp')],check=True)
rows=[C.Counter() for _ in range(3*n+3)]
for i,k in enumerate(cyc):
 for a,l in enumerate(core):
  for j,v in A[l].items():
   assert j in cmap;rows[i*n+cmap[j]][i*n+a]+=v
 for j,v in A[k].items():
  if j in cyc:
   for a in range(n):rows[i*n+a][cyc.index(j)*n+a]-=v
  else:rows[i*n+cmap[j]][N-1]-=v
 for a,l in enumerate(core):rows[3*n+i][i*n+a]=w[l]%65521
 rows[3*n+i][N-1]=-w[k]%65521
edges=[(i,j,k) for i,r in enumerate(rows) for j,k in r.items() if k];inp=f'{len(rows)} {N} {len(edges)}\n'+'\n'.join(f'{i} {j} {k}' for i,j,k in edges)+'\n';out=subprocess.check_output([str(D/'null_rect')],input=inp.encode());vs=[list(map(int,row.split())) for row in out.decode().splitlines()[1:]];print('nullity',len(vs),'affine possible',any(v[-1] for v in vs),flush=True)
json.dump(dict(cycle=cyc,core=core,basis=vs),open(D/'absorb_mod.json','w'))
for x in vs:
 if not x[-1]:continue
 z=pow(x[-1]%65521,-1,65521);v=[(a*z+32760)%65521-32760 for a in x[:-1]];T=[v[i*n:(i+1)*n] for i in range(3)];print('max abs',max(map(abs,v)),'nonzero',sum(a!=0 for a in v),'small',sum(abs(a)<100 for a in v))
 print('exact',all(sum(T[i][a]*A[core[a]].get(k,0) for a in range(n))-sum(A[l].get(j,0)*T[cyc.index(j)][cmap[k]] for j in cyc)==A[l].get(k,0) for i,l in enumerate(cyc) for k in core),[sum(T[i][a]*w[k] for a,k in enumerate(core))-w[l] for i,l in enumerate(cyc)])
