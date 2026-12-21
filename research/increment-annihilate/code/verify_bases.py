"""Check the Pascal row prediction against literal simultaneous rewriting."""
from itertools import groupby
import csv
from pathlib import Path

def step(s,b):
    return tuple(y for k,g in groupby(s) if len(list(g))==1
                 for y in ((1,0) if k==b-1 else (k+1,)))

def sub(k,r):
    return 0<=k<=r and k&r==k

def row(b,r):
    return ((1,)+tuple((-k)%b for k in range(b) if sub(k,r))
            +(1,1)*(sub(b-1,r-1) and sub(b-2,r-1))
            +tuple((-k)%b for k in range(b,r+1) if sub(k-1,r-1)))

def verify(b):
    P=1<<(b-1).bit_length()
    delta=P+1-b
    end=(P+2)*(b-1)
    s=(1,)
    seen={}
    first=None
    for n in range(end+1):
        if n and n%(b-1)==0 and n<end:
            assert s==row(b,n//(b-1)-1),(b,n,s)
        if s in seen and first is None:
            first=(seen[s],n-seen[s])
        seen.setdefault(s,n)
        if n<end:s=step(s,b)
    if P==b:
        assert s==(1,0) and first==(2,b*b-1)
    else:
        assert s==(1,0,b-delta)
        if delta&(delta-1)==0:
            assert first==(delta*(b-1)+2,b*(b-1))
        else:assert first is None
    return first

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    sweep=list(csv.DictReader(open(Path(__file__).resolve().parents[1]/'data'/'base_sweep.csv')))
    assert [int(r['base']) for r in sweep]==list(range(2,130))
    for r in sweep:
        b=int(r['base'])
        found=verify(b) if b>=3 else (2,3)
        assert (found or (-1,-1))==(int(r['first']),int(r['period']))
    print('Bases 2–129 agree. Predicted rows checked for 3–129.')
    for b in (6,10):
        s=(1,);seen={};peak=1;last3=0
        for n in range(50001):
            if s in seen:break
            seen[s]=n
            if len(s)<=3:last3=n
            peak=max(peak,len(s))
            if n<50000:s=step(s,b)
        assert seen[(1,0,3)]=={6:50,10:162}[b]
        if b==6:assert (seen[s],n-seen[s])==(9177,16251)
        else:assert n==50000 and len(seen)==50001 and last3==168
        print('base',b,'stop',n,'last length <=3',last3,'peak',peak,'final length',len(s))
