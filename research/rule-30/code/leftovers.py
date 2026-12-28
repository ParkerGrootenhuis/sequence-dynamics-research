# For right sides driven by a period-4 column: does column 1 repeat late on, and with what period?
import sys
from collections import Counter
from multiprocessing import Pool
T=6000
def col(c,r,f,T=T):
    x=r;o=0
    for t in range(T):
        o|=(x&1)<<t; x=((x<<1)|int(c[(f+t)%len(c)]))^(x|(x>>1))
    return o
def per(o,T=T):
    h=o>>(T//2); n=T-T//2
    for p in range(4,n//3,4):
        if ((h>>p)^h)&((1<<(n-p))-1)==0: return p
    return None
def job(a): return a,per(col(*a))
if __name__=='__main__':
    B=int(sys.argv[1])
    with Pool(8) as P:
        for c in ('0001','0011','0111'):
            R=P.map(job,[(c,r,f) for r in range(1<<B) for f in range(4)],chunksize=16)
            print(c,'runs',len(R),'late period of column 1 -> count:',sorted(Counter(p for _,p in R).items(),key=lambda x:-x[1]))
            print('   no period seen, (right side, phase):',[(bin(a[1])[2:][::-1],a[2]) for a,p in R if p is None][:10],flush=True)
