"""MELTING.md: how many neutral steps can follow each other? Second program, with real rows as witnesses.  [Finite]

It builds the rows from the last frozen run to the left (search after ChatGPT's review of pull request 129). Then it takes
each longest chain, continues the row on both sides, runs the steps by literal counting, and counts the losses of S.
    python3 neutral_second.py 2 3 4 5 6 7 8
"""
import random, sys
from itertools import product, groupby
D=(1,2,3)
def step(r,S):   # literal: count, digit interleaved, grouped
    t=[]
    for i in range(len(r)-S): t+= [r[i+S][1], r[i][0]]
    g=[(d,len(list(x))) for d,x in groupby(t)]
    return g[(r[S][1]!=r[0][0]):-1]
def frozen(r,i,S):
    v,k=r[i]; a,b=r[i+S][1],r[i+S+1][1]
    return k==1+(a==v)+(b==v) and b in (v,r[i+1][0])
def actual(S):
    st={}
    for K in product(D,repeat=S+1):
        if K[0]==1: continue
        for v in D:
            if K[S]==v: continue
            u=6-v-K[S]          # digit at b+2, so that K[S] is inserted
            # digits further right: anything with neighbours different
            row=[(u,K[0])]
            for x in K[1:]: row.append((next(d for d in D if d!=row[-1][0]),x))
            s=(v,(1+(K[S-1]==v),)+K[:S]); st.setdefault(s,[(v,s[1][0])]+row)
    t=0; last=st
    while True:
        for j in range(S):
            new={}
            for (v,L),row in st.items():
                a,b=L[-2:]
                for u in ([d for d in D if d!=v] if b==v else [b]):
                    if j==S-2 and (u!=a or u==1): continue
                    if j==S-1 and u+v!=5: continue
                    k=1+(a==u)+(b==u); new.setdefault((u,(k,)+L[:-1]),[(u,k)]+row)
            st=new
        t+=1
        if not st: return t,last
        last=st
def replay(S,row,n):
    # extend to the left by frozen runs, extend right at random, run and measure the losses
    rng=random.Random(1); right=len(row); r=list(row)
    for _ in range(S*4+6):
        v=r[0][0]; a,b=r[S-1][1],r[S][1]; u=rng.choice([d for d in D if d!=v]) if b==v else b
        r=[(u,1+(a==u)+(b==u))]+r
    for _ in range((n+3)*(S+3)): r.append((rng.choice([d for d in D if d!=r[-1][0]]),rng.choice(D)))
    def end(r):
        i=0
        while frozen(r,i,S): i+=1
        return i
    e=end(r); c=0
    while True:
        r=step(r,S); f=end(r)
        if e-f!=S: return c
        c+=1; e=f
if __name__ == "__main__":
    for S in map(int, sys.argv[1:]):
        n, last = actual(S)
        got = [replay(S, r, n) for r in last.values()]
        if min(got) != n or max(got) != n:
            sys.exit(f"S={S}: bound {n}, but the real rows give {got}")
        print(f"S={S}: at most {n} neutral steps in a row, reached by {len(got)} real row(s)", flush=True)
