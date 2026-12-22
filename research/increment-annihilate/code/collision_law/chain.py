"""Symbolic collision chain.  Row j of the current epoch is  F_j = G * (1+X)^(j+v)  over GF(2),
as a power series in X (coefficient k = site d-k, d=H-1; fires at time d-k+j*b).
G is a finite set of exponents.  Computed for several H, then fitted to exponents a*H+c."""
import sys
from collections import namedtuple
def mulpow(P,n,L):
    """P*(1+X)^n mod X^L, any integer n"""
    M=(1<<L)-1;P&=M
    if n<0:
        N=1
        while N<L or N<-n:N*=2
        n+=N                      # (1+X)^N = 1 mod X^L
    t=0
    while n>>t:
        if n>>t&1:P=(P^(P<<(1<<t)))&M
        t+=1
    return P
def runs(x,b):
    ans=x;n=1
    for bit in bin(b)[3:]:
        ans&=ans>>n;n*=2
        if bit=='1':ans&=x>>n;n+=1
    return ans
def exps(P):
    e=[]
    while P:
        l=P&-P;e.append(l.bit_length()-1);P^=l
    return e
def next_contact(G,v,b,d,T,L,ub):
    """earliest (time,j,k) with time>T; L = usable length"""
    best=None;j=(T-1-d)//b     # site k=0 is the earliest-firing... rows with possible time>T
    # time = d-k+j b+1 > T
    x=mulpow(G,j+v,L)
    while True:
        # smallest possible time in row j is d-(L-1)+j b+1 ; true support grows by 1 per row
        y=(x^(x<<1))&((1<<L)-1)
        h=runs(x,b)&(y>>b)
        kmax=d+j*b+1-T-1             # time>T  <=> k<d+jb+1-T
        if kmax>=0:h&=(1<<(kmax+1))-1
        else:h=0
        if h:
            k=h.bit_length()-1;t=d-k+j*b+1
            if best is None or t<best[0]:best=(t,j,k)
        if best and d-L+j*b>best[0]:return best
        x=y;j+=1
        if d-L+j*b>ub:return best
def fold(G,v,b,d,c,L):
    """new row at a common late row r0, by snapshot + forward recursion"""
    t,j,k=c
    Lb=L-b
    def O(jj):return mulpow(G,jj+v,L)
    Q=Lb//b+2
    # snapshot: k'=k+s, s in [(q-1)b-1, q b-2] uses row j+q
    qlo=-(k//b)-2
    low=lambda n:(1<<n)-1 if n>0 else 0
    N=0;row=None
    r=j+qlo
    for q in range(qlo,Q+1):
        r=j+q
        a=max(0,k+(q-1)*b-1);e=min(Lb,k+q*b-1)   # [a,e)
        A=O(r);B=O(r+1)>>b
        new=(A&low(k))|((B>>(k+1))<<(k+1))
        src=(new&low(e))>>a<<a if e>a else 0
        N=((N^(N<<1))&low(a))|src     # sites below a already running, sites in block start here
        # children entering the first new site a from a-1 are included in 'new' (next-row value)
    return N,r,Lb     # row r, valid mod X^Lb
def compress(N,r,L,amax):
    best=None
    P=N
    out=[]
    for a in range(amax+1):
        out.append((bin(P).count('1'),a-r));P=(P^(P<<1))&((1<<L)-1)
    return out
