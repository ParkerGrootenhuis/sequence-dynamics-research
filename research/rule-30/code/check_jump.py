# Independent slow check of jump.cpp for small k: plain simulation, no bit tricks. Usage: check_jump.py RULE KMAX
import sys
from itertools import product
def f(rule,c):
    while len(c)>1: c=[rule>>(4*c[i]+2*c[i+1]+c[i+2])&1 for i in range(len(c)-2)]
    return c[0]
def nodes(t):
    seen=set()
    def go(t):
        if len(t)==1: return
        h=len(t)//2
        if t[:h]==t[h:]: return go(t[:h])
        if t in seen: return
        seen.add(t); go(t[:h]); go(t[h:])
    go(t); return len(seen)
rule,K=int(sys.argv[1]),int(sys.argv[2])
for k in range(1,K+1):
    n=2*k+1; IN=[k]+[x for d in range(1,k+1) for x in (k-d,k+d)]
    out=[]
    for order in (list(range(n)),list(range(n))[::-1],IN,IN[::-1]):
        t=[]
        for b in product((0,1),repeat=n):
            c=[0]*n
            for cell,x in zip(order,b): c[cell]=x
            t.append(f(rule,c))
        out.append(nodes(tuple(t)))
    a=t[:]
    for b in range(n):
        for i in range(len(a)):
            if i>>b&1: a[i]^=a[i^(1<<b)]
    print(k,n,sum(a),max(bin(i).count('1') for i,x in enumerate(a) if x),*out)
