import csv
from itertools import groupby
from collections import Counter
def step(s,b):
    return tuple(v for k,g in groupby(s) if len(list(g))==1
                 for v in ((1,0) if k==b-1 else (k+1,)))
def C(s,b):
    return sum((a-c)%b for a,c in zip(s,s[1:]))
def first(b):
    return 2*b*b-6*b+2
def audit(b):
    s=(1,0,3)
    for n in range(1,first(b)+1):
        u=step(s,b)
        assert C(u,b)==b-2+n//(b-1)-b*(n==first(b))
        s=u
    assert s==(b-2,1,1,*range(b-1,4,-2))
    assert step(step(s,b),b)==(1,0,2,1,*range(b-1,6,-2))
def cycle():
    b=6;s=(1,0,3);seen={};seq=[]
    while s not in seen:
        seen[s]=len(seq);seq.append(s);s=step(s,b)
    k=seen[s];p=len(seq)-k
    assert (k,p)==(9127,16251)
    print('entry',k,s,'period',p)
    for lo,hi in [(0,k),(k,k+p)]:
        print('range',lo,hi)
        for n in range(lo,hi):
            w=seq[n]
            if len(w)>1 and (w[0]==w[1] or w[-1]==w[-2]):
                print('boundary step',n+1,w[:7],w[-7:], 'length',len(w))
    print('cycle min, max, sum',min(map(len,seq[k:])),max(map(len,seq[k:])),sum(map(len,seq[k:])))
    print('cycle endpoints',Counter(len(w)>1 and w[0]==w[1] for w in seq[k:]),Counter(len(w)>1 and w[-1]==w[-2] for w in seq[k:]))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for b in (6,10,18,34,66):audit(b)
    cycle()
    rows=list(csv.DictReader(open('early.csv')))
    for m in range(2,11):
        b=2**m+2
        vals=[first(b),6*b*b-16*b+6,6*b*b-16*b+10,7*b*b-21*b+15,15*b*b-40*b+14 if b>6 else 228]
        assert [int(r['step']) for r in rows if int(r['base'])==b]==vals
        assert all(int(r['loss'])==b for r in rows if int(r['base'])==b)
    print('early event checks passed')
    table=list(csv.DictReader(open('trajectory.csv')))
    for b in [6,10,18,34,66]:
        subset=[x for x in table if int(x['base'])==b]
        assert [int(x['step']) for x in subset]==list(range(0,500001,1000))
        if b!=6:
            for x in subset:
                assert int(x['boundary_steps'])==int(x['clock_errors'])==0
                assert int(x['charge'])==b-2+int(x['step'])//(b-1)-b*int(x['wraps'])
        print(b,'final',subset[-1]['length'],'peak',subset[-1]['peak'],'last 100k mean',sum(float(x['mean_last_window']) for x in subset[-100:])/100)
