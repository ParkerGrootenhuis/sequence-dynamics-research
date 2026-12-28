# Late states of the right side: keep cells 1..m, let every cell beyond m do anything, and follow the SET
# of possible m-cell states. If column 1 is the same over the whole set until the set returns, column 1
# repeats for ever (a certificate). Finds the smallest m from the list that works. Also: which columns repeat?
import sys
from collections import Counter
from multiprocessing import Pool
T0,CAP=2000,60000
MS=[4,6,8,10,12,14,16,18,20,22,24,26,28,30,34,38,42,46,50]
def late(c,r,f,T):
    p=len(c); x=r
    for t in range(T): x=((x<<1)|(c[(f+t)%p]=='1'))^(x|(x>>1))
    return x
def cert(c,x,ph,m):
    p=len(c); K=(1<<m)-1; H=1<<(m-1); S=frozenset([x&K]); seen={}; n=0
    while True:
        if len({s&1 for s in S})>1: return 'splits',n
        if n%p==0:
            if S in seen: return 'ok',len(S)
            seen[S]=n
        b=c[(ph+n)%p]=='1'; N=set()
        for s in S:
            q=((s<<1|b)&K)^(s|(s>>1)); N.add(q)
            if not s&H: N.add(q^H)
        S=frozenset(N); n+=1
        if len(S)>CAP or n>400: return 'big',len(S)
def job(a):
    c,r,f=a; x=late(c,r,f,T0); ph=(f+T0)%len(c); last=None
    for m in MS:
        last=cert(c,x,ph,m)
        if last[0]=='ok': return a,m,last
        if last[0]=='big': break
    return a,None,(m,)+last
def cols(a):
    c,r,f=a; T=6000; J=24; p=len(c); x=r; o=[0]*J
    for t in range(T):
        if t>=3000:
            for j in range(J): o[j]|=(x>>j&1)<<(t-3000)
        x=((x<<1)|(c[(f+t)%p]=='1'))^(x|(x>>1))
    R=[]
    for h in o: R.append(next((q for q in (4,8,12,16,24,32,48,64,96,128,192,256,512) if ((h>>q)^h)&((1<<(3000-q))-1)==0),0))
    return tuple(R)
if __name__=='__main__':
    B=int(sys.argv[1])
    with Pool(8) as P:
        for c in ('0001','0011','0111'):
            A=[(c,r,f) for r in range(1<<B) for f in range(4)]
            R=P.map(job,A,chunksize=4)
            print(c,'cases',len(R),' certified:',sum(m is not None for _,m,_ in R))
            print('   smallest m that works -> cases:',sorted(Counter(m for _,m,_ in R if m).items()))
            print('   not certified, reason:',Counter((l[0],l[1]) for _,m,l in R if m is None).most_common(5),[a[1:] for a,m,_ in R if m is None][:5])
            print('   periods of columns 1,2,3,... (0 = none seen) -> cases:')
            for k,v in Counter(P.map(cols,A[:256],chunksize=4)).most_common(7): print('     ',v,k)
            sys.stdout.flush()
