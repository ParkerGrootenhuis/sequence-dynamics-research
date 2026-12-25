from positive_factor import *
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching

def cover(A,reverse=False):
 n=len(A);r=[i for i,d in enumerate(A) for j in d];c=[j for d in A for j in d];M=csr_matrix(([1]*len(r),(r,c)),shape=(n,n));match=maximum_bipartite_matching(M,perm_type='column');back={j:i for i,j in enumerate(match) if j>=0};seen={i for i in range(n) if match[i]<0};q=list(seen);right=set()
 for i in q:
  for j in A[i]:
   if j==match[i] or j in right:continue
   right.add(j);assert j in back
   h=back[j]
   if h not in seen:seen.add(h);q.append(h)
 left=set(range(n))-seen;assert len(left)+len(right)==len(back)
 U=[{} for _ in A];V=[];rs={};cs={}
 for i in sorted(left):rs[i]=len(V);V.append({})
 for j in sorted(right):cs[j]=len(V);V.append({j:1})
 for i,row in enumerate(A):
  for j,k in row.items():
   if i in left and (not reverse or j not in right):U[i][rs[i]]=1;V[rs[i]][j]=k
   else:assert j in right;U[i][cs[j]]=k
 return clean(U,V)

def clean(U,V):
 used=set(j for r in U for j in r if V[j]);ix={j:i for i,j in enumerate(sorted(used))};return [{ix[j]:k for j,k in r.items() if j in ix} for r in U],[V[j] for j in sorted(used)]

def row_sub(A):
 # exact row dictionary; any row may be decomposed using available smaller rows plus residual singleton coordinates
 n=len(A);U=[{} for _ in A];V=[];bycol=C.defaultdict(list);ids={}
 for i in sorted(range(n),key=lambda i:(sum(A[i].values()),len(A[i]),i)):
  row=A[i].copy()
  while row:
   cand=set(j for c in row for j in bycol[c]);can=[j for j in cand if all(row.get(c,0)>=v for c,v in V[j].items())]
   if not can:
    key=tuple(sorted(row.items()));f=len(V);V.append(row.copy());U[i][f]=1
    for c in row:bycol[c].append(f)
    break
   f=max(can,key=lambda j:(sum(V[j].values()),len(V[j]),-j));U[i][f]=U[i].get(f,0)+1
   for c,v in V[f].items():
    row[c]-=v
    if not row[c]:del row[c]
 return U,V

def main():
 p=D/'population_quotient.json';g=json.load(open(p));A=[{int(j):int(k) for j,k in r.items()} for r in g['edges']];w=g['weights'];init={0:1};history=[];shift=0;prefix=[];print('start',len(A),flush=True)
 while True:
  candidates=[('columns',factor(A,'cols')),('rows',factorrow(A)),('cover-row',cover(A)),('cover-col',cover(A,True)),('row-sub',row_sub(A))]
  name,(U,V)=min(candidates,key=lambda c:(len(c[1][1]),sum(map(len,mul(c[1][1],c[1][0])))))
  if len(V)>=len(A):break
  assert mul(U,V)==A
  B=mul(V,U);prefix.append(sum(k*w[i] for i,k in init.items()));init=mul([init],U)[0];w=vec(V,w);history.append({'method':name,'U':U,'V':V});shift+=1;A=B
  print('shift',shift,'method',name,'dim',len(A),'edges',sum(map(len,A)),flush=True)
 json.dump({'source':p.name,'shift':shift,'prefix':prefix,'weights':w,'initial':init,'edges':A,'factors':history},open(D/'positive_cover_factorization.json','w'),separators=(',',':'))
 print('done',len(A),flush=True)
if __name__=='__main__':main()
