"""First collision by staggered Pascal rows, and a random-access candidate test."""
from predict import encode,next_hit

def sources(w,b):
    a,p=encode(w,b)
    # Position z=b*i+t fires first at t if t>0, and b if t=0.
    d=len(a)*b-1
    starts={}
    for i,x in enumerate(a):
        while x:
            bit=x&-x
            z=b*i+bit.bit_length()-1
            j=-((z-1)//b)
            starts[j]=starts.get(j,0)|(1<<(d-z))
            x^=bit
    return d,starts

def row(starts,j):
    # Multiplication by (1+X)^m in GF(2)[X], by binary decomposition.
    result=0
    for r,x in starts.items():
        m=j-r
        if m<0:continue
        while m:
            h=m&-m
            x^=x<<h
            m-=h
        result^=x
    return result

def runs(x,b):
    ans=x;n=1
    for bit in bin(b)[3:]:
        # length built so far is tracked in n
        ans&=ans>>n
        n*=2
        if bit=='1':
            ans&=x>>n
            n+=1
    return ans

def span(starts,lo,hi):
    # Evaluate the first row by binary powers, then step through adjacent rows.
    x=row(starts,lo)
    for j in range(lo,hi+1):
        yield x
        x=x^(x<<1)^starts.get(j+1,0)

def candidate(w,b,N):
    """Test a time N>b in the uncorrected continuation. A previous wrap invalidates it."""
    assert N>b
    d,starts=sources(w,b)
    # z <= d, and z >= -(j-min(starts))
    lo=max(min(starts),-((d-N+1)//b))
    hi=(N-1-min(starts))//(b-1)
    for j,x in enumerate(span(starts,lo,hi),lo):
        k=d-(N-1-b*j)
        if k>=0 and ((runs(x,b)>>k)&1) and (row(starts,j+1)>>(k+b))&1:
            return True
    return False

def first(w,b,limit):
    """First wrap up to limit for a valid, ordinary nonzero-leading state."""
    a,p=encode(w,b)
    t,_=next_hit(a,p,b)
    if t<=b:return t if t<=limit else None
    d,starts=sources(w,b)
    r=min(starts);j=r;x=starts[r];best=limit+1
    while j*(b-1)+r+1<best:
        y=x^(x<<1)^starts.get(j+1,0)
        bits=runs(x,b)&(y>>b)
        # k=d-z and N=z+b*j+1. Largest qualifying k in the row is earliest.
        kmax=d+b*j-b
        if bits and kmax>=0:
            k=(bits&((1<<(kmax+1))-1)).bit_length()-1
            if k>=0:best=min(best,d-k+b*j+1)
        x=y;j+=1
    return best if best<=limit else None

def at_hit(w,b,t):
    """Reconstruct the first wrap state directly, valid only up to first wrap."""
    if t<=b:
        from predict import advance,decode
        a,p=encode(w,b)
        u=advance(a,b,t)
        return u if t<b else decode(*u,b)
    d,starts=sources(w,b)
    out=[]
    lo=(t-1-d)//b
    hi=(t-1+b-min(starts))//(b-1)
    rows=list(span(starts,lo,hi))
    for j in range(hi,lo,-1):
        k0=(j-1)*b-t+1+d
        x=rows[j-lo]
        for k in range(k0+b-1,max(k0,0)-1,-1):
            if (x>>k)&1:out.append((t-d+k)%b)
        if k0>0 and (rows[j-lo-1]>>(k0-1))&3==3:
            out.extend((1,1))
    return tuple(out)
