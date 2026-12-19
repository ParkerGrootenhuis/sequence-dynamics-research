"""Independent lower bound for the five-arm-length case even allowing triangles.
Uses incompatibility of demands. Counts are discovered, never target bounds.
"""
from verify import graph,extend,profiles,lines,closing,read,D
from itertools import combinations,product
from collections import Counter
import json

def missing(b,k):
    return [p for p in lines(b,k) if not closing(b,p)]
def clique(neighbors):
    best=[]
    def rec(r,s):
        nonlocal best
        if len(r)>len(best):best=r
        while s and len(s)+len(r)>len(best):
            i=s.pop()
            rec(r+[i],s&neighbors[i])
    rec([],set(range(len(neighbors))))
    return best
def connect(b,ys,links):
    n=len(b)
    for y in ys:b=extend(b,y)
    for i,j in links:
        b[n+i].add(n+j);b[n+j].add(n+i)
    return b
def search(m):
    a=graph(m);k=2*m+1
    seed=[profiles(a,p) for p in missing(a,k)]
    assert all(len(y|n)==len(a) for y,n in seed) and len(set(frozenset(y) for y,n in seed))==len(seed)
    pairs=list(combinations(range(len(seed)),2))
    data=[]
    for mask in range(1<<len(pairs)):
        b=connect(a,[y for y,n in seed],[e for i,e in enumerate(pairs) if mask>>i&1])
        ts=missing(b,k);P=[profiles(b,p) for p in ts]
        incompat=[{j for j,(u,v) in enumerate(P) if y&v or n&u} for y,n in P]
        witness=clique(incompat)
        assert all(j in incompat[i] for i,j in combinations(witness,2))
        data.append(dict(mask=mask,paths=len(ts),clique=[ts[i] for i in witness],lower_bound=len(b)+len(witness)))
        if mask==0:base=b;ps=ts;groups={tuple(sorted(set(range(len(ts)))-s)) for s in incompat}
    minimum=min(q['lower_bound'] for q in data)
    assert [q['mask'] for q in data if q['lower_bound']==minimum]==[0]
    assert sum(map(len,groups))==len(ps) and len(groups)==minimum-len(base)
    groups=sorted(groups)
    candidates=[]
    for g in groups:
        y=set();n=set()
        for i in g:
            u,v=profiles(base,ps[i]);y|=u;n|=v
        assert not y&n
        opts=[y]
        for i in set(range(len(base)))-y-n:opts+=[s|{i} for s in opts]
        candidates.append(opts)
    counts=Counter()
    for ys in product(*candidates):
        counts['old_choices']+=1
        fixed=[];free=[]
        for i,j in combinations(range(len(ys)),2):
            vals={len(ys[u].intersection(ps[t])) for u,v in [(i,j),(j,i)] for t in groups[v]}
            if 0 in vals and 1 in vals:break
            if 1 in vals:fixed.append((i,j))
            elif 0 not in vals:free.append((i,j))
        else:
            counts['consistent_old']+=1
            for mask in range(1<<len(free)):
                c=connect(base,ys,fixed+[e for i,e in enumerate(free) if mask>>i&1])
                counts['graphs']+=1
                if next(lines(c,k+1),None):counts['overlong']+=1;continue
                if missing(c,k):counts['missing']+=1;continue
                counts['closed']+=1
                assert not any(c[i]&c[j] for i,row in enumerate(c) for j in row)
    print('arm',m,'bounds',[r['lower_bound'] for r in data],dict(counts))
    return dict(branches=data,groups=groups,counts=dict(counts))
if __name__=='__main__':
    results={m:search(m) for m in (4,5)}
    assert results[5]['counts']['closed']==1 and not results[4]['counts'].get('closed')
    (D/'triangle_control.json').write_text(json.dumps(results,indent=2)+'\n')
