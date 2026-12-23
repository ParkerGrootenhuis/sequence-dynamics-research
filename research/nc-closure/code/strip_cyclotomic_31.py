"""Degree left after removing cyclotomic factors of order up to 400 from berlekamp_massey_31 output.

Usage: python3 strip_cyclotomic_31.py FILE.poly ...   (needs numpy)
Written for this repository."""
import numpy as np,sys
def rem(a,phi,p):
    a=[int(x) for x in a]; d=len(phi)-1
    for i in range(len(a)-1,d-1,-1):
        c=a[i]%p
        if c:
            for j in range(d+1): a[i-d+j]=(a[i-d+j]-c*phi[j])%p
    return any(x%p for x in a[:d])
def pdiv(a,b):
    a=a[:];q=[0]*(len(a)-len(b)+1)
    for i in range(len(q)-1,-1,-1):
        c=a[i+len(b)-1];q[i]=c
        for j,y in enumerate(b): a[i+j]-=c*y
    return q
Phi={}
for n in range(1,401):
    P=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0: P=pdiv(P,Phi[d])
    Phi[n]=P
for fn in sys.argv[1:]:
    t=np.array(open(fn).read().split(),dtype=np.int64); p,L=int(t[0]),int(t[1]); c=t[2:]; out={};tot=0
    for n in range(1,401):
        # multiplicity via successive derivatives: Phi_n^m divides f iff f,f',..,f^(m-1) vanish at its roots
        g=c.copy();m=0
        while True:
            z=np.zeros((-len(g))%n,dtype=np.int64); f=np.concatenate([g,z]).reshape(-1,n).sum(axis=0)%p
            if rem(f,Phi[n],p): break
            m+=1; g=(g[1:]*(np.arange(1,len(g))%p))%p
        if m: out[n]=m;tot+=m*(len(Phi[n])-1)
    print(fn,'degree',L,'cyclotomic factors {order: multiplicity}',out,'total degree',tot,'-> remaining',L-tot,flush=True)
