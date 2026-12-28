"""READING_FROZEN_RUNS.md, by Claude: Theorems W and X on the paths in all tails of up to TO runs, and the table of section 3
up to TO by brute force.   python3 second.py TO"""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));sys.dont_write_bytecode=True
import short_tails
from itertools import product
from multiprocessing import Pool
def digits(K,s): # all (V-sets) straight from the frozen rules: solve e by trying both starts
    n=len(K); out=[]
    for e0 in (0,1):
        e=[e0]
        for j in range(n): e.append(e[-1]+2-K[j])
        if set(e)<={0,1} and e[n]==e[0]:
            out.append([[x for x in (1,2,3) if (K[(j+s)%n]==x)==(e[j]==1) and (K[(j+s+1)%n]==x)==(e[j+1]==0)] for j in range(n)])
    return out
def job(n):
    cnt=mx=0
    for e in product((0,1),repeat=n):
        K=[2+e[j]-e[(j+1)%n] for j in range(n)]
        if any(K[r:]+K[:r]<K for r in range(1,n)) or any(K[r:]+K[:r]==K for r in range(1,n)): continue
        for s in range(n):
            for D in digits(K,s):
                if not all(D) or any(D[j]==D[j-1] and len(D[j])==1 for j in range(n)): continue
                cnt+=1
                # level by level in r, with two remembered digits
                cur={(p,0,y,z) for p in range(n) for y in D[(p+1)%n] for z in D[(p+2)%n] if y!=z}; r=0
                while True:
                    nx=set(); st=list(cur)
                    while st:
                        p,b,y,z=st.pop(); c=K[(p+s+1+r)%n]
                        for x in D[p]:
                            if x==y: continue
                            if b: good=x!=z
                            else: good=c==x or c==y
                            if not good: continue
                            t=((p-1)%n,0,x,y)
                            if t not in cur: cur.add(t); st.append(t)
                            if not b and c==x: nx.add(((p-1)%n,1,x,y))
                    if not nx: break
                    r+=1; cur=nx; assert r<=12*n*n
                mx=max(mx,r)
    return n,cnt,mx
def ineq():
    tot=0; sharp=0
    for n in range(4,N+1):
        for s,V,K in [(s,V,K) for s in range(n) for V,K in short_tails.circles(n,s)]:
            V=[int(x) for x in V]; K=[int(x) for x in K]
            F=[K[(p+s+1)%n] for p in range(n)]
            eq=[x for x in (1,2,3) if K.count(x)==2*V.count(x)]
            for p0 in range(n):
                st=[(p0,0,0,())]
                seen=set()
                while st:
                    p,r,b,_=st.pop(); T=p0-p
                    if T:
                        for x in (1,2,3):
                            sp=sum((V[q%n]==x or V[(q+1)%n]==x) and F[q%n]!=x for q in range(p+1,p0+1))
                            lost=sum(F[q%n]!=x for q in range(p+1,p+1+r-b))
                            assert lost<=sp; tot+=1
                        for x in eq: assert r<=V.count(x); sharp+=1
                    if T>=3*n: continue
                    w=V[p%n]; c=K[(p+s+1+r)%n]
                    if b: good=w!=V[(p+2)%n]
                    else: good=c in (w,V[(p+1)%n])
                    if not good: continue
                    for t in [(p-1,r,0,())]+([(p-1,r+1,1,())] if not b and c==w else []):
                        if t not in seen: seen.add(t); st.append(t)
    print('Theorem W holds on',tot,'beginnings of paths, Theorem X on',sharp)
if __name__=='__main__':
    N=int(sys.argv[1]); ineq()
    with Pool() as P:
        for z in P.imap(job,range(2,N+1)): print(*z,flush=True)