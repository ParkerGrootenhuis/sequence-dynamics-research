"""Apply the exact XOR join to minimum-relation coloring and parity repair."""
import sys
from pathlib import Path
from collections import Counter
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint18'))
from puncture_exchange import grow,kernel,xor_span,errors,dual_columns,puncture
sys.path.insert(0,str(ROOT/'checkpoint15'))
from collision_gluing import blocked_join
def count_syndromes(H,weights,N):
    vals=[]
    for e in weights:
        s=0
        while e:
            b=e&-e;e^=b;s^=H[b.bit_length()-1]
        vals.append(s)
    return np.bincount(vals,minlength=N)
def audit(n,d):
    cols,_=grow(d,n,cap=float('inf'))
    B,r=kernel(cols);C=xor_span(B);k=len(B);N=len(C);t=(d-1)//2
    minmask=np.array([int(x.bit_count()==d) for x in C],np.int64)
    zero=np.zeros(N,np.int64);zero[0]=1;one=np.zeros(N,np.int64)
    rounds=[(1,0)]
    while True:
        z=(zero | (blocked_join(one,minmask)>0)).astype(np.int64)
        o=(one | (blocked_join(zero,minmask)>0)).astype(np.int64)
        assert not np.any(z&o)
        if np.array_equal(z,zero) and np.array_equal(o,one):break
        zero,one=z,o;rounds.append((int(sum(z)),int(sum(o))))
    assert np.all(zero+one==1)
    # Every edge goes across the two classes; same-color joins vanish on the minimum set.
    assert not np.any((blocked_join(zero,zero)+blocked_join(one,one))*minmask)
    assert all(int(one[i])==x.bit_count()%2 for i,x in enumerate(C))
    E=[x|(int(one[1<<i])<<n) for i,x in enumerate(B)]
    bad=Counter();good=Counter()
    w=errors(n-1,t);W=errors(n,t)
    for i in range(n):
        H=dual_columns([puncture(b,i) for b in B],n-1)
        ct=count_syndromes(H,w,1<<(r-1));bad[tuple(sorted(Counter(map(int,ct)).items()))]+=1
        assert set(ct)=={1,2} or set(ct)=={2}
    for i in range(n+1):
        H=dual_columns([puncture(b,i) for b in E],n)
        ct=count_syndromes(H,W,1<<r);good[tuple(sorted(Counter(map(int,ct)).items()))]+=1
        assert np.all(ct==1)
    print('n,d',n,d,'tag closure counts by round',rounds,'old deletion cover',bad,'new deletion cover',good,flush=True)
if __name__=='__main__':
    for n,d in [(7,3),(15,3),(23,7)]:audit(n,d)
