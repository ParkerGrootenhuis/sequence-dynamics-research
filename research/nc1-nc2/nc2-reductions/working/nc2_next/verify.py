import json,csv,collections as C
from pathlib import Path
D=Path(__file__).parent
P=D.parent/'nc2_feedback'
def read(p):return json.load(open(p))
def rows(a):return [{int(j):int(k) for j,k in r.items()} for r in a]
def step(s,A):
 z=C.Counter()
 for i,k in s.items():
  for j,m in A[i].items():z[j]+=k*m
 return dict(z)
def weight(s,w):return sum(k*w[i] for i,k in s.items())
def main():
 base=read(P/'positive_tail_population.json');A=rows(base['edges']);w=base['weights'];s=rows([base['initial']])[0];full=read(P/'positive_full_population.json');prefix=full['weights'][:base['start_generation']];g=read(D/'best.json');sh=0;un=0;hist=[]
 for i,f in enumerate(g['factors']):
  U,V=rows(f['U']),rows(f['V']);assert len(U)==len(A);assert all(0<=j<len(V) and k>0 for r in U for j,k in r.items());assert all(0<=j<len(A) and k>0 for r in V for j,k in r.items());assert all(step(r,V)==A[k] for k,r in enumerate(U))
  B=[step(r,U) for r in V];side=f['side']
  if side=='shift':prefix.append(weight(s,w));s=step(s,U);w=[weight(r,w) for r in V];sh+=1
  elif side=='s':
   # Reconstruct a candidate initial lift using the augmented factorization, independently validate it.
   import sys
   sys.path.insert(0,str(D));from no_shift import row_factor_excluding,transpose
   T=transpose(A+[s],len(A));Ut,Vt=row_factor_excluding(T,len(A));Ua,Va=transpose(Vt,len(A)+1),transpose(Ut,len(Vt));ns=Ua.pop();assert Ua==U and Va==V;assert step(ns,V)==s;s=ns;w=[weight(r,w) for r in V];un+=1
  else:raise AssertionError(side)
  assert all(v>0 for v in w);A=B;hist.append([i+1,side,f['method'],len(A),len(prefix),len(A)+len(prefix),sum(map(len,A))])
 assert A==rows(g['edges']) and w==g['weights'] and s==rows([g['initial']])[0] and prefix==g['prefix']
 h=len(prefix);B=[{i+1:1} for i in range(h-1)]+[{h+i:k for i,k in s.items()}]+[{h+j:k for j,k in r.items()} for r in A];W=prefix+w
 seen={0};q=[0]
 for i in q:
  for j in B[i]:
   if j not in seen:seen.add(j);q.append(j)
 assert len(seen)==len(B)
 E=rows(full['edges']);v=full['weights'];x=y={0:1};out=[]
 for t in range(501):
  n=weight(x,v);assert weight(y,W)==n;out.append(n);x=step(x,E);y=step(y,B)
 with open(D/'populations_0_500.csv','w') as f:csv.writer(f).writerows([['generation','population']]+list(enumerate(out)))
 with open(D/'factor_history.csv','w') as f:csv.writer(f).writerows([['step','side','method','tail_dimension','prefix_length','full_dimension','tail_nonzeros']]+hist)
 json.dump({'edges':B,'weights':W,'initial':{0:1},'prefix_length':h},open(D/'positive_full_population.json','w'),separators=(',',':'))
 json.dump({'edges':A,'weights':w,'initial':s,'start_generation':h},open(D/'positive_tail_population.json','w'),separators=(',',':'))
 print('verified',len(hist),'factorizations;',sh,'shifted;',un,'shift-free; tail',len(A),'prefix',h,'full',len(B),'reachable',len(seen),'tail edges',sum(map(len,A)),'full edges',sum(map(len,B)),'max coefficient',max(k for r in A for k in r.values()),'max weight',max(w),'counts 0..500 exact')
if __name__=='__main__':main()
