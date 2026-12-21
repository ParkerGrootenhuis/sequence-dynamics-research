"""Collision predictor. Each array entry holds b occupancy bits in increasing position order."""
from itertools import groupby

def literal(w,b):
    return tuple(y for x,g in groupby(w) if len(list(g))==1 for y in ((1,0) if x==b-1 else (x+1,)))

def charge(w,b):
    return sum((x-y)%b for x,y in zip(w,w[1:]))

def encode(w,b):
    a=[];p=0
    for i,x in enumerate(w):
        k=(-x)%b
        if i==0 or k<p:a.append(0)
        if i and k==p:
            if x!=1 or i+1==len(w) or w[i+1]!=0:return None
            a[-1]^=1<<k
        else:a[-1]|=1<<k
        p=k
    # A pending pair occupies an otherwise empty site immediately before a zero.
    pending=set()
    j=-1;p=b
    for x in w:
        k=(-x)%b
        if k<p:j+=1
        if k==p:pending.add(j)
        p=k
    if 0 in pending and not a[0]:return None
    return a,pending

def decode(a,pending,b):
    w=[]
    for j,x in enumerate(a):
        while x:
            bit=x&-x
            w.append((1-bit.bit_length())%b)
            x^=bit
        if j in pending:w.extend((1,1))
    return tuple(w)

def next_hit(a,pending,b):
    best=b+1;count=0
    for i in range(1,len(a)):
        x,y=a[i-1],a[i]
        if x==1 and i-1 in pending and y&1:
            if best>1:best=1;count=0
            count+=1
        t=x.bit_length()-1
        if 1<=t<=best-1 and ((y+1)&((1<<(t+1))-1))==0:
            if best>t+1:best=t+1;count=0
            count+=1
    return best,count

def advance(a,b,h):
    # Output at step h, keeping all positions until they are converted to digits.
    a=[0]+a
    top=1<<(b-1)
    c=[];p=set()
    for j,x in enumerate(a):
        y=a[j+1] if j+1<len(a) else 0
        if h==b:
            f=((y^(y>>1))&1)*top
            if f&x:p.add(j)
            z=x^(x>>1)^f
            c.append(z)
        else:
            f=(x>>1)&((1<<h)-1)
            z=x^f
            for k in range(b):
                if k==h-1 and (f&x)>>k&1:c.extend((1,1))
                if z>>k&1:c.append((h-k)%b)
    if h<b:return tuple(c)
    if not c[0] and 0 not in p:
        c.pop(0);p={i-1 for i in p}
    return c,p

def jump(w,b,N,observe=None):
    assert b>=4 and w and all(0<=d<b for d in w)
    n=0;ev=[];blocks=0;singles=0
    while n<N:
        state=encode(w,b) if w[0] else None
        if state is None:
            left=w[0]==w[1];right=w[-1]==w[-2]
            u=literal(w,b)
            loss=charge(w,b)+(w[0]==b-1)-charge(u,b)
            if left or right or loss:ev.append((n+1,-1 if left or right else loss//b))
            n+=1;singles+=1;w=u
            if not w:break
            continue
        a,p=state
        while n<N:
            blocks+=1
            e,m=next_hit(a,p,b)
            h=min(N-n,b,e)
            if h==b:
                a,p=advance(a,b,b)
                if h==e or n+h==N:w=decode(a,p,b)
            else:w=advance(a,b,h)
            n+=h
            if h==e:
                if observe:observe(n,w)
                ev.append((n,m));break
            if n==N:break
    return w,ev,blocks,singles

if __name__=='__main__':
 for b in [6,10,18,34,66]:
    u,e,q,s=jump((1,0,3),b,30000)
    print(b,e[:8],q,s,len(u))
