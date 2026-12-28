# Larger test of leftovers.py: all 11-cell right sides, and random right sides 200 cells wide.
import random
from collections import Counter
from multiprocessing import Pool
from leftovers import job
if __name__=='__main__':
    random.seed(30)
    with Pool(8) as P:
        for c in ('0001','0011','0111','01','001','011'):
            big=len(c)==4
            A=[(c,r,f) for r in range(1<<(11 if big else 5)) for f in range(len(c))]
            Z=[(c,random.getrandbits(200),f) for _ in range(500 if big else 20) for f in range(len(c))]
            for name,X in (('small',A),('random 200 wide',Z)):
                print(c,name,len(X),Counter(p for _,p in P.map(job,X,chunksize=16)).most_common(5),flush=True)
