"""READING_FROZEN_RUNS.md, section 1, by Claude: is there a frozen tail of n runs and a closed path with an insertion in it?
One SAT problem for each n and S mod n.  Needs python-sat.   python3 cycle.py FROM TO
O[p][t]: the path makes run p, not inserted, and reads K[p+t], t = S + 1 + r.  I[p][t]: run p is inserted, and run p-1 made after it.
A closed path passes every t with an insertion, and never goes round without one."""
import sys,time
from multiprocessing import Pool
from threading import Timer
from pysat.solvers import Glucose4
def trial(z,half=False): # half: a control with one half of the frozen rule left out
    n,s,path=z; cl=[]; nv=[0]
    def new(): nv[0]+=1; return nv[0]
    V=[[new() for _ in range(3)] for _ in range(n)]; K=[[new() for _ in range(3)] for _ in range(n)]; e=[new() for _ in range(n)]
    for F in V,K:
        for q in F: cl+=[q,[-q[0],-q[1]],[-q[0],-q[2]],[-q[1],-q[2]]]
    for j in range(n):
        # K = 2 + e[j] - e[j+1];  e=1 <-> K[j+s]=V[j];  e[j+1]=0 <-> K[j+s+1]=V[j]
        a,b=e[j],e[(j+1)%n]; cl+=[[-a,b,K[j][2]],[a,-b,K[j][0]],[a,b,K[j][1]],[-a,-b,K[j][1]]]
        for x in range(3):
            v,l,r=V[j][x],K[(j+s)%n][x],K[(j+s+1)%n][x]
            cl+=[[-v,b,r],[-v,-b,-r],[-v,-V[(j+1)%n][x]]]+([] if half else [[-v,-a,l],[-v,a,-l]])
    if path:
        O=[[new() for _ in range(n)] for _ in range(n)]; I=[[new() for _ in range(n)] for _ in range(n)] # chosen move at (p,t): ordinary / insertion+forced
        for p in range(n):
            for t in range(n):
                o,i=O[p][t],I[p][t]; q=(p+t)%n
                cl+=[[-o,-i],[-o,O[p-1][t],I[p-1][t]],[-i,O[p-2][(t+1)%n],I[p-2][(t+1)%n]]]
                for x in range(3): cl+=[[-o,-K[q][x],V[p][x],V[(p+1)%n][x]],[-i,-K[q][x],V[p][x]],[-i,-V[p-1][x],-V[(p+1)%n][x]]]
        for t in range(n): cl+=[[-O[p][t] for p in range(n)],[I[p][t] for p in range(n)]]
        cl.append([I[0][0]])
    S=Glucose4(bootstrap_with=cl); T=Timer(100,lambda:S.interrupt()); T.start(); t0=time.time(); r=S.solve_limited(expect_interrupt=True); T.cancel(); return n,s,path,r,time.time()-t0
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2])
    assert trial((12,5,1),True)[3] and trial((20,7,1),True)[3]; print('control: closed paths are found if half of the rule is left out',flush=True)
    with Pool() as P:
        good=sorted(z[:2] for z in P.imap_unordered(trial,[(n,s,0) for n in range(a,b+1) for s in range(n)]) if z[3])
        R=P.map(trial,[(n,s,1) for n,s in good],chunksize=1)
    print('n = %d to %d: %d classes with a frozen tail, %d without a closed path, %d undecided'%(a,b,len(good),sum(r[3] is False for r in R),sum(r[3] is None for r in R)))
    assert all(r[3] is False for r in R),[r[:2] for r in R if r[3] is not False]
