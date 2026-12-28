# Rule 30 centre column read as a binary number 0.110111..., in decimal.
import sys
from fractions import Fraction
T=int(sys.argv[1]) if len(sys.argv)>1 else 20000
x=1<<T; b=[]
for t in range(T): b.append(x>>T&1); x=(x>>1)^(x|(x<<1))
N=int(''.join(map(str,b)),2)
print('first bits',''.join(map(str,b[:40])))
print('0.'+str(N*10**60>>T).zfill(60),'(truncated)')
print('share of 1s in',T,'bits:',sum(b)/T)
# continued fraction: only terms shared by both ends of the interval are certain
def cf(p,q):
    o=[]
    while q: o.append(p//q); p,q=q,p%q
    return o
lo,hi=cf(N,1<<T),cf(N+1,1<<T); o=[]
for u,v in zip(lo,hi):
    if u!=v: break
    o.append(u)
# denominators of convergents
q0,q1=0,1
for a in o[1:]: q0,q1=q1,a*q1+q0
print('certain continued fraction terms',len(o),'first',o[:25],'largest',max(o))
print('if rational, the denominator has at least about',len(str(q1))-1,'digits')
