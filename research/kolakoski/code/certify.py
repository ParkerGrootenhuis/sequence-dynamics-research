from profiles import maxima
from collections import deque
import json

def graph(n):
    dest=[0,0]
    d,l=[1,-1],[1,1]
    rows={}
    for i in range(1,n+1):
        t=[];a=[];b=[]
        for u in range(len(dest)):
            j=2*dest[u]+u%2
            t.extend([2*dest[u]+1-u%2,2*dest[j]+1-u%2])
            a.extend([d[u],d[u]+d[j]])
            b.extend([l[u],l[u]+l[j]])
        dest,d,l=t,a,b
        rows[i]=(d,l)
    return dest,{i:(a*(2**(n-i)),b*(2**(n-i))) for i,(a,b) in rows.items()}

def test(record):
    n,mode,width,c,witness,certificate=record
    dest,rows=graph(n);N=2**n;b=maxima()
    lower=[0]*width
    gain=[0]*(2*N)
    weights=certificate['dual']
    assert len(weights)==width and min(weights)>=0 and sum(weights)>0
    assert witness['cycles']
    for j,i in enumerate(range(n-width+1,n+1)):
        d,l=rows[i];x=b[i if mode else n]
        for m,u,s in witness['cycles']:
            start=u
            assert m>0 and 0<=u<N and s and set(s)<=set('12')
            for a in s:
                e=2*u+int(a)-1
                lower[j]+=m*(1000*x.denominator*d[e]-c*x.numerator*l[e])
                u=dest[e]
            assert u==start
        for e in range(2*N):
            gain[e]+=weights[j]*(1000*x.denominator*d[e]-(c+1)*x.numerator*l[e])
    assert min(lower)>0
    Q=deque(range(N));on=[True]*N;h=[0]*N
    steps=0
    while Q:
        u=Q.popleft();on[u]=False
        steps+=1;assert steps<5000*N
        for e in (2*u,2*u+1):
            v=dest[e];z=h[u]+gain[e]+1
            if h[v]<z:
                h[v]=z
                if not on[v]:on[v]=True;Q.append(v)
    assert all(h[v]-h[e//2]>gain[e] for e,v in enumerate(dest))
    return n,mode,width,c,c+1
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    print('depth,mode,width,lower_per_mille,upper_per_mille')
    rows=[test(json.loads(line)) for line in open('windows.jsonl')]
    assert [(n,m,w) for n,m,w,*_ in rows]==[(12,m,w) for m in [0,1] for w in [2,3,4,6,8,10,12]]
    for row in rows:print(*row,sep=',')
