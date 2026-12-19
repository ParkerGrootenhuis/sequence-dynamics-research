"""Exact checks of synchronizing pattern and odd-island identities.

No simulation of the expanding look-and-say sequence.
"""
from fractions import Fraction as Q
from itertools import product,groupby
T=(((0,1),(3,0)),((0,0),(2,1)),((3,0),(1,0)),((2,1),(0,1)))

def feed(w,s):
    out=[];q=[]
    for x in map(int,w):
        q.append(int(s<2 and x==0))
        s,b=T[s][x]
        out.append(str(b))
    return ''.join(out),s,q

def reset_check(k):
    assert k>=10
    survivors=0
    for a in product('01',repeat=k):
        w=''.join(a);phases=set()
        for s in range(4):
            y,_,q=feed(w,s)
            if '010' not in y:
                phases.add(s//2)
                central=w[3:-3]
                assert '010' not in central
                assert '0' in central
                assert all(q[i] for i in range(3,k-3) if w[i]=='0')
        assert len(phases)<=1
        survivors+=bool(phases)
    return survivors

def cyclic_runs(w):
    if len(set(w))==1:
        return [(w[0],len(w))]
    i=next(i for i in range(len(w)) if w[i]!=w[i-1])
    return [(b,len(list(g))) for b,g in groupby(w[i:]+w[:i])]

def odd_islands(w):
    if '0' not in w or '1' not in w:return 0
    a=cyclic_runs(w)
    cuts=[i for i,(b,n) in enumerate(a) if b=='1' and n%2]
    if not cuts:return 0
    count=0
    for j,i in enumerate(cuts):
        p=cuts[j-1];end=i if p<i else i+len(a)
        z=sum(a[v%len(a)][1] for v in range(p+1,end) if a[v%len(a)][0]=='0')
        count+=z%2
    return count

def pulse_check(w):
    z=w*2 if len(w)%2 or w.count('1')%2 else w
    p=Q(w.count('1'),len(w));c=Q(odd_islands(w),len(w))
    p_out=Q();long_zero=Q()
    for m in (0,1):
        _,s,_=feed(z,2*m)
        y,s1,q=feed(z,s)
        assert s1==s
        p_out+=Q(y.count('1'),2*len(y))
        long_zero+=Q(sum(b=='0' and n>=2 for b,n in cyclic_runs(y)),2*len(y))
    assert p_out==(3-p-3*c)/4
    assert long_zero==c/2

if __name__=='__main__':
    for k in range(10,16):
        print('Reset check, input length',k,':',reset_check(k),'of',2**k,'inputs survive')
    for n in range(1,12):
        for w in product('01',repeat=n):pulse_check(''.join(w))
    print('Exact island identities verified on all nonempty binary words of length <= 11.')
