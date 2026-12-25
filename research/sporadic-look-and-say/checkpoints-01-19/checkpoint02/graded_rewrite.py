"""Exact graded counts from the lattice congruences and multiset rules.
No j-series coefficients used as inputs. Independent modular-form comparison.
"""
from collections import Counter, defaultdict
from math import isqrt
from difference_parity import select, generators, span

def theta(C,N):
    # Count integral x with sum x^2=16n, common parity m,
    # coordinate residues m+2c_j mod4, and sum x=4m mod8.
    M=16*N
    A=[0]*(N+1)
    W=Counter(c.bit_count() for c in C)
    for m in (0,1):
        for w,mult in W.items():
            dp={(0,0):1}
            for r in [m]*(24-w)+[m+2]*w:
                nxt=defaultdict(int)
                options=Counter((x*x,x%8) for x in range(-isqrt(M),isqrt(M)+1) if x%4==r)
                for (s,t),v in dp.items():
                    for (a,b),k in options.items():
                        if s+a<=M: nxt[s+a,(t+b)%8]+=v*k
                dp=nxt
            for n in range(N+1): A[n]+=mult*dp.get((16*n,4*m),0)
    return A

def oscillator(N,steps,sign=1):
    # Add copies of each of 24 labelled particles of each permitted energy.
    # sign=-1 is the alternating count by number of particles.
    a=[1]+[0]*N
    for k in steps:
        for _ in range(24):
            for n in range(k,N+1): a[n]+=sign*a[n-k]
    return a

def mul(a,b,N):
    return [sum(a[k]*b[n-k] for k in range(n+1)) for n in range(N+1)]

def main(N=16):
    C=span(generators(select(23)[0][0],23)); L=theta(C,N)
    A=oscillator(N,range(1,N+1)); B=oscillator(N,range(1,N+1),-1)
    P=oscillator(2*N,range(1,2*N+1,2)); Q=oscillator(2*N,range(1,2*N+1,2),-1)
    LA=mul(L,A,N)
    assert all((x+y)%2==0 for x,y in zip(LA,B))
    U=[(x+y)//2 for x,y in zip(LA,B)] # physical grade h
    T=[0,0]+[len(C)*(P[2*h-3]-Q[2*h-3])//2 for h in range(2,N+1)]
    F=[u+t for u,t in zip(U,T)]; Z=[u-t for u,t in zip(U,T)]
    # Independent classical modular formula j=E4^3/(q prod (1-q^n)^24).
    E=[1]+[240*sum(d**3 for d in range(1,n+1) if n%d==0) for n in range(1,N+1)]
    J=mul(mul(mul(E,E,N),E,N),A,N); J[1]-=744
    assert F==J
    trace=B.copy(); trace[1]+=24
    assert Z==trace
    assert L[:3]==[1,0,196560] and F[:3]==[1,0,196884]
    print('h | theta | U | T | total | involution trace')
    for h in range(N+1): print(h,L[h],U[h],T[h],F[h],Z[h],sep=' | ')
    print('Direct lattice congruence counting agrees with independent j formula and 2B product through q^%d.'%(N-1))
if __name__=='__main__':main()
