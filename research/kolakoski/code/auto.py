def lift(g):
 a=[]
 for s in range(2*len(g)):
  b=s%2;u=g[s//2][b]
  a.append((2*u+1-b,2*g[u][b]+1-b))
 return a
def aut(g,t):
 order=[0];p={0:t}
 for v in order:
  for i,j in zip(g[v],g[p[v]]):
   if i in p:
    if p[i]!=j:return None
   else:p[i]=j;order.append(i)
 assert len(p)==len(g)==len(set(p.values()))
 return [p[i] for i in range(len(g))]
if __name__=='__main__':
 g=[(0,0)]
 for d in range(1,12):
  g=lift(g)
  A={t:f for t in range(len(g)) if (f:=aut(g,t))}
  assert len(A)==2**min(d,3)
  print(d,len(A),[bin(t)[2:].zfill(d) for t in A][:17],flush=True)
 if not __debug__: raise RuntimeError('Run with assertions enabled')
 for d,w,expected in [(3,'11',(0,8)),(4,'111212',(0,8)),(5,'1111',(16,32))]:
  g=[(0,0)]
  for _ in range(d):g=lift(g)
  def count(w):
   states=list(range(len(g)))
   for x in w:states=[g[i][int(x)-1] for i in states]
   return sum(i==j for i,j in enumerate(states))
  pair=count(w),count(w.translate(str.maketrans('12','21')))
  print('fixed points',d,w,pair)
  assert pair==expected
