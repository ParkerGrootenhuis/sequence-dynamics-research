from predict import *
import itertools
def check(w,b,N):
    u,e,_,_=jump(w,b,N)
    a=w;ee=[]
    for n in range(1,N+1):
        if not a:break
        v=literal(a,b)
        if len(a)>1 and (a[0]==a[1] or a[-1]==a[-2]):ee.append((n,-1))
        else:
            c=charge(a,b)+(a[0]==b-1)-charge(v,b)
            if c:ee.append((n,c//b))
        a=v
    if u!=a or e!=ee:
        print('bad',w,b,N,u,a,e[:5],ee[:5]);raise SystemExit(1)
for b in range(4,9):
 for k in range(1,6):
    for w in itertools.product(range(b),repeat=k):
        if w[0] and all(x or w[i-1]==1 for i,x in enumerate(w)):
            check(w,b,2*b+1)
 print('ok',b,flush=True)
