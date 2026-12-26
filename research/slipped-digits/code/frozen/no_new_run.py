"""EVERY_SLIP_FACTS.md, part 1: in a row that makes no new run in steps 0 to 4, the lengths at times 2 and 3 differ at finitely
many places only. For every slip at once.  [Finite]     python3 no_new_run.py

Cell (y,x) of the grid is place x - yS of the row, so cell (y,x) sees cells (y-1,x) and (y-1,x+1). Along x, a few rows of the grid
together are a walk in a finite graph. Only what lies on cycles can come back for ever. Rows are added one at a time. After each,
only the cycles are kept, and nodes with the same label and the same classes of followers are merged. Each row is kept one time
later than the row above it, which only leaves out conditions."""
import sys
from itertools import product
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
D=(1,2,3); T,w,up,down=map(int,sys.argv[1:5]) if len(sys.argv)>4 else (5,2,2,2)
def prune(lab,E):
    n=len(lab); _,c=connected_components(coo_matrix((np.ones(len(E),dtype=np.int8),(E[:,0],E[:,1])),shape=(n,n)),directed=True,connection='strong')
    E=E[c[E[:,0]]==c[E[:,1]]]; used=np.unique(E); new=-np.ones(n,dtype=np.int64); new[used]=np.arange(len(used)); return [lab[i] for i in used],new[E]
def merge(lab,E):
    ids={}; cls=np.array([ids.setdefault(l,len(ids)) for l in lab]); n=len(ids)
    while True:
        P=np.unique(np.stack([E[:,0],cls[E[:,1]]],1),axis=0); cut=np.flatnonzero(np.r_[True,P[1:,0]!=P[:-1,0]]); ends=np.r_[cut[1:],len(P)]; ids={}; new=np.empty_like(cls)
        for a,b in zip(cut,ends): i=P[a,0]; new[i]=ids.setdefault((cls[i],P[a:b,1].tobytes()),len(ids))
        cls=new
        if len(ids)==n: break
        n=len(ids)
    rep=[None]*n
    for i,c in enumerate(cls): rep[c]=lab[i]
    return rep,np.unique(cls[E],axis=0)
# label = (lengths of the lowest row at times s..T-1, flag); s = first time that is kept
s=0; lab=[(t,False) for t in product(D,repeat=T)]; n=len(lab); E=np.array([(i,j) for i in range(n) for j in range(n)])
for y in range(-up+1,down+1):
    key={}; start={}; half=[]
    for i,j in E.tolist():
        c,f=lab[i][0],lab[j][0]
        for v in D:
            for u in D:
                if u!=v and all(b==v or b==u for b in f):
                    full=tuple(1+(a==v)+(b==v) for a,b in zip(c,f)); k=(i,v,full)       # times s+1..T
                    if k not in key: key[k]=len(key); start.setdefault((i,v),[]).append(key[k])
                    half.append((key[k],j,u))
    out=[(a,b) for a,j,u in set(half) for b in start.get((j,u),())]; s+=1
    # the last time T is dropped. The digit is not needed later on, so it is not part of the label
    nl=[(full[:-1],(full[w-s]!=full[w+1-s]) if y==0 else lab[i][1]) for i,v,full in key]
    a,b=len(nl),len(out); lab,E=prune(nl,np.array(out)); p=len(lab); lab,E=merge(lab,E)
    print(f"row {y}: {a} states, {b} arrows; {p} on cycles; {len(lab)} after merging, {len(E)} arrows; places with a change in row 0: {sum(f for _,f in lab)}",flush=True)
    if y>=0 and not any(f for _,f in lab): print(f"no insertion in {T} steps: a change between times {w} and {w+1} lies on no cycle"); break
else: sys.exit('not decided')