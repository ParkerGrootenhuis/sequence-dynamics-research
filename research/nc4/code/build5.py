import ncgen2 as G, pickle, numpy as np, scipy.sparse as sp, sys, json
from scipy.sparse.csgraph import connected_components
from collections import Counter
w=[int(x) for x in sys.argv[1].split(',')]; tag=sys.argv[2]
r=G.Rule(w); a,gen,lens=G.simulate(r)
lib=G.census(r,a,samples=30000,h=36,cap=160,win=16)
g=G.Grammar(r,lib)
ok=g.verify(min(gen,24)); print('grammar length check vs real sequence up to generation',min(gen,24),':',ok)
st,ed,cl=g.graph(); print('closed',cl,len(st))
n=len(st); ii=[];jj=[];vv=[]
for i,e in enumerate(ed):
    for b,c in e.items(): ii.append(i);jj.append(b);vv.append(c)
M=sp.csr_matrix((vv,(ii,jj)),shape=(n,n))
k,lab=connected_components(M,directed=True,connection='strong')
big=Counter(lab).most_common(1)[0][0]; ix=np.where(lab==big)[0]
ids={int(i):j for j,i in enumerate(ix)}
E=[(ids[int(i)],ids[b],c) for i in ix for b,c in ed[int(i)].items() if b in ids]
primes=[1000000007,1000000009,998244353]
with open(f'bm_{tag}.in','w') as f:
    f.write(f"{len(ix)} {len(E)}\n"+"\n".join(f"{a} {b} {c}" for a,b,c in E)+"\n"+" ".join(str(len(st[int(i)][0])) for i in ix)+"\n0\n"+"\n".join(map(str,primes))+"\n")
json.dump({'lib':[[list(l),list(rr),p] for (l,rr),p in lib.items()],'w':w},open(f'lib_{tag}.json','w'))
print('core size',len(ix),'edges',len(E))
