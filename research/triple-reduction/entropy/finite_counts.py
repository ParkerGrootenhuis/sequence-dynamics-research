"""Seed-specific finite-window cover. No external dependencies."""
def nextrow(s):
    ds=[1+(len(s)-1-i)%2 for i in range(len(s))]
    return ((1,) if s[0]==3-ds[0] else ())+tuple(
        1+(u==d)+(i+1<len(s) and s[i+1]==d)
        for i,(u,d) in enumerate(zip(s,ds)))
def windows(s,small,limit):
    for i in range(len(s)):
        d=1+(len(s)-1-i)%2
        for j in range(1,min(limit,len(s)-i)+1):small[j].add((d,s[i:i+j]))
def prove(k=11,limit=9):
    seen=[set() for _ in range(limit+1)]
    s=(1,)
    while len(s)<k:
        windows(s,seen,limit)
        s=nextrow(s)
    assert len(s)==k
    upper=[v.copy() for v in seen]
    first=(1+(k-1)%2,s)
    # Separate left and right edge windows from arbitrary windows.
    full={first};left={first};right={first}
    shift={}
    def trans(key):
        if key not in shift:
            d,w=key
            b=tuple(1+(r==1+(d+i-1)%2)+(i+1<k and w[i+1]==1+(d+i-1)%2)
                for i,r in enumerate(w))
            shift[key]=((d,b),(d,b[:-1]+(b[-1]+1,)))
        return shift[key]
    while True:
        more=set();moreL=set();moreR=set()
        for key in full:
            d,w=key
            zero,one=trans(key)
            poss=set()
            if key in right:
                poss.add(zero);moreR.add(zero)
            for r in (1,2,3):
                if (3-d,w[1:]+(r,)) in full:
                    poss.add(one if r==1+(d+k-2)%2 else zero)
            more.update(poss)
            if key in left:
                if w[0]==3-d:moreL.add((3-d,(1,)+zero[1][:-1]))
                else:moreL.update(poss)
        more.update(moreL)
        if more<=full and moreL<=left and moreR<=right:break
        full.update(more);left.update(moreL);right.update(moreR)
    for d,w in full:
        for i in range(k):
            for j in range(1,min(k-i,limit)+1):
                upper[j].add((1+(d+i-1)%2,w[i:i+j]))
    for _ in range(1500):
        windows(s,seen,limit)
        s=nextrow(s)
    for j in range(1,limit+1):
        assert seen[j]<=upper[j]
        print(j,len(seen[j]),len(upper[j]))
if __name__=='__main__':prove()
