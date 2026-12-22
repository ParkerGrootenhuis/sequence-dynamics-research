from itertools import groupby
from collections import Counter

def runs(a): return [(v,len(list(g))) for v,g in groupby(a)]
def step(a,s=1,left=0,right=0):
 r=runs(a);return tuple(x for i,(v,k) in enumerate(r) for x in (max(k,r[i+1][1] if i+1<len(r) else right,r[i-1][1] if i else left),v))
