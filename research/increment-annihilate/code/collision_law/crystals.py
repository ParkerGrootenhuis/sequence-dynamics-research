"""Circular words: charge 10k => positions live mod 10k, module GF(2)[X]/(X^(10k)+(1+X)^k).
Wrap-free => linear, so period (up to rotation) divides k*order(X)."""
from gf2 import *
def mulx(a,m):return mod(a<<1,m)
def orders(b,k):
    # modulus (X^b)^k + (1+X)^k
    q=1
    for _ in range(k):q=q^(q<<1)
    f=(1<<(b*k))^q
    return f
def lit(w):
    n=len(w);o=[]
    if n and all(x==w[0] for x in w):return None if n>1 else ([1,0] if w[0]==9 else [w[0]+1])
    s=next(i for i in range(n) if w[i-1]!=w[i]);w=w[s:]+w[:s];i=0
    while i<n:
        j=i
        while j<n and w[j]==w[i]:j+=1
        if j==i+1:o+= [1,0] if w[i]==9 else [w[i]+1]
        i=j
    return o
def canon(w):return min(tuple(w[i:]+w[:i]) for i in range(len(w)))
def period(w,lim=20000):
    seen={};n=0
    while w and n<lim:
        c=canon(w)
        if c in seen:return n-seen[c],w
        seen[c]=n;w=lit(list(w));n+=1
    return None,w
def phi(w):
    s=0
    for x in w:s^=1<<x
    return s
f3,f7=0b1011,0b10111001
for name,w in(('A 18654',[1,8,6,5,4]),('B 18',[1,8]),('A+A 0743197621',[0,7,4,3,1,9,7,6,2,1])):
    p,u=period(w);v=phi(u);print(name,'period',p,'Phi mod (X^3+X+1)=',bin(mod(v,f3)),' Phi mod septic=',bin(mod(v,f7)))
for k in range(1,9):
    f=orders(10,k)
    # order by factoring only when small
    if k in(1,2,4,8):
        n=889*k;ok=pw(n,f)==1 and all(pw(n//p,f)!=1 for p in(2,7,127) if n%p==0);print('charge',10*k,'order of X =',n if ok else '?')
f=orders(10,3);g=f
for h in(f3,f7):g=dv(g,h)
F=factor(g);print('charge 30 extra factor degrees',[deg(x) for x in F],'orders',[order(x) for x in F])
