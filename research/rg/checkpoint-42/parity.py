"""Exact resonance capacity ledger for ordered protected-cut deadlines."""
from collections import Counter
from itertools import groupby,product

def capacity(ds):
    # Stack of unmatched equal-deadline cuts. A larger cut closes all smaller
    # components to its left. Pairing removes two equal unmatched tokens.
    st=[];p=0
    for d in ds:
        while st and st[-1]<d:st.pop()
        if st and st[-1]==d:st.pop();p+=1
        else:st.append(d)
    return p

def slow_capacity(ds):
    return sum(sum(len(list(g))//2 for k,g in groupby(x for x in ds if x>=d) if k==d) for d in set(ds))

def visible_side(ds):
    c=Counter();hi=None
    for d in ds:
        if hi is None or d>=hi:c[d]+=1;hi=d
    return c

def insertion(ds,i,d):
    l=visible_side(reversed(ds[:i]));r=visible_side(ds[i:]);b=(l[d]+r[d])%2
    splits=[x for x in l.keys()&r.keys() if x<d and l[x]%2 and r[x]%2]
    return b,len(splits),splits

def expiry(ds,e):
    assert all(d>=e for d in ds)
    return sum(len(list(g))//2 for d,g in groupby(ds) if d==e)

def verify():
    nseq=ninsert=nexpire=0
    for n in range(9):
      for ds in product(range(4),repeat=n):
        p=capacity(ds);assert p==slow_capacity(ds);nseq+=1
        if ds:
          e=min(ds);q=expiry(ds,e);assert capacity([d for d in ds if d!=e])==p-q;nexpire+=1
        for i in range(n+1):
          for d in range(4):
            b,s,_=insertion(ds,i,d);assert capacity(ds[:i]+(d,)+ds[i:])==p+b-s;ninsert+=1
    print('PASS',nseq,'ordered deadline lists',ninsert,'insertion identities',nexpire,'expiry identities')
if __name__=='__main__':verify()
