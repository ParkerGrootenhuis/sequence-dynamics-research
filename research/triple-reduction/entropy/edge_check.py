def step(s,y,k):
 d,a=s[0],s[1:]
 g=a[0]==3-d
 b=[3-d]+[1] if g else [d]
 for i,h in enumerate(a):
  j=3-d if i%2 else d
  b.append(1+(h==j)+(int(a[i+1]==j) if i+1<len(a) else y))
 return tuple(b[:k+1]),int(g)
def gen(k):
 states=[(1,1)];idx={states[0]:0};ed=[]
 for s in states:
  e=[]
  for y in range(1+int(len(s)==k+1)):
   t,g=step(s,y,k)
   if t not in idx:idx[t]=len(states);states.append(t)
   e.append(idx[t])
  ed.append((e[0],e[-1],g))
 return states,ed
states,edges=gen(4)
active=set(range(len(states)))
for steps in range(1,55):
    active={t for s in active for a,b,g in [edges[s]] if g==0 for t in [a,b]}
    if not active:break
print(len(states),steps,len(active))
assert not active and steps<=5
