"""MELTING.md: machine check of the lemmas in the hand proof that a chain of neutral steps ends.  [Finite]

columns(S): follows all rows of bits E_t(0..S) under the conditions of the proof and tests which columns are 0 and which alternate.
tail(): the last few columns alone, which give the bounds 2S - 2 (odd S >= 7) and 2S - 7 (even S >= 8).
    python3 neutral_proof.py 3 4 5 6 7 8 9 10 11
"""
import sys
from itertools import product
D=(1,2,3)
def tail():
    out=[]
    for m in (2,5):
        z={(1,)+w+(1,) for w in product((0,1),repeat=m-1)}; s=[len(z)]
        while z:
            new=set()
            for x in z:
                L=[2+b-a for a,b in zip((0,)+x,x)]
                for u in product(D,repeat=m+1):
                    if u[0]==3 or u[-1]!=L[-1]: continue
                    if all(p!=q and k in (p,q) for p,q,k in zip(u,u[1:],L)):
                        y=tuple(int(p==k) for p,k in zip(u,L))
                        if x[0]!=y[0]: new.add(y)
            z=new; s.append(len(z))
        out.append((m,s))
    return out
def columns(S):  # check the column claims on every surviving relaxed chain, row by row
    # state: E row (bits 0..S). transitions by digits u; rows t=0,1,... keep (row, previous mark digit)
    z={(1,)+w+(1,) for w in product((0,1),repeat=S-1)}; sizes=[len(z)]; bad=0
    T=0; cur={(x,None,None) for x in z}
    while cur and T<3*S:
        T+=1; new=set()
        for x,pu,ppu in cur:
            L=[2+x[d]-x[d-1] for d in range(1,S+1)]
            # digits u_0..u_S : u_S=L_S, L_d in {u_d,u_{d+1}}, neighbours differ
            part=[(L[-1],)]
            for d in range(S-1,0,-1):
                part=[(u,)+p for p in part for u in D if u!=p[0] and L[d-1] in (u,p[0])]
            for p in part:
                if p[0] not in (2,3): continue
                u0=5-p[0]; y=(1,)+tuple(int(p[d-1]==L[d-1]) for d in range(1,S+1))
                # u0 = length at the old mark = 2+x0-e(next right); = 3 means that bit is 0. two neighbouring 3s are impossible from row 2 on
                if y[1]==1 and T>=2 and pu==3: continue
                new.add((y,u0,x))
        if T>=2: bad+=sum(1 for y,_,_ in new if y[1]!=0)
        if T>=3: bad+=sum(1 for y,_,_ in new if y[2]!=0)
        for d in range(3,S+1,2):
            if T>=2*d-3: bad+=sum(1 for y,_,_ in new if y[d-1]!=0)
            if T>=2*d-2: bad+=sum(1 for y,_,x in new if y[d]==x[d])
        cur=new; sizes.append(len(new))
    return T,bad
if __name__ == "__main__":
    t = tail()
    for m, s in t: print(f"last {m + 1} columns: possible rows {s}")
    if [s for _, s in t] != [[2, 1, 0], [16, 4, 3, 0]]: sys.exit("tail")
    for S in map(int, sys.argv[1:]):
        T, bad = columns(S)
        print(f"S={S}: row {T} is impossible, so at most {T + 2} neutral steps; broken claims {bad}", flush=True)
        if bad: sys.exit(1)
