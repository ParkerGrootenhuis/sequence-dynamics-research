# Look-and-say where a run of exactly three equal digits d becomes just "d" (333 -> 3);
# every other run of k copies of d becomes str(k)+d as usual.
import sys
from itertools import groupby
def step(s):
    out=[]
    for d,g in groupby(s):
        k=len(list(g))
        out.append(d if k==3 else str(k)+d)
    return ''.join(out)
seed=sys.argv[1] if len(sys.argv)>1 else '1'
s=seed; seen={}; Ls=[]
for n in range(200):
    if s in seen: print('CYCLE: S_%d = S_%d, period %d'%(n,seen[s],n-seen[s])); break
    seen[s]=n; Ls.append(len(s))
    if n<16: print(n,s[:70])
    if len(s)>3_000_000: print('length > 3e6 at n=%d'%n); break
    s=step(s)
print('lengths:',Ls[:60])
if len(Ls)>20: print('ratios last:',[round(Ls[i+1]/Ls[i],4) for i in range(len(Ls)-6,len(Ls)-1)])
print('digits present:',sorted(set(s)))
