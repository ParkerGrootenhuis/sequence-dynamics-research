"""Graph completion from equal tripods. Standard Python, no input tables."""
from itertools import combinations,count
from pathlib import Path
import json

def bits(x):
    while x:
        b=x&-x
        yield b.bit_length()-1
        x^=b

def tripod(m):
    a=[0]*(3*m+1)
    for i in range(1,len(a)):
        j=i-1 if (i-1)%m else 0
        a[i]|=1<<j
        a[j]|=1<<i
    return a

def paths(a,n):
    """Induced paths on n vertices, one direction only."""
    def rec(p,ban):
        if len(p)==n:
            if p[0]<p[-1]:yield p
            return
        i=p[-1]
        for j in bits(a[i]&~ban):
            yield from rec(p+[j],ban|a[i]|(1<<i))
    for i in range(len(a)):yield from rec([i],0)

def requirements(a,p):
    mask=sum(1<<i for i in p)
    yes=(1<<p[0])|(1<<p[-1])
    no=mask^yes
    for i,b in enumerate(a):
        if mask>>i&1:continue
        n=(b&mask).bit_count()
        if n==0:no|=1<<i
        elif n==1:yes|=1<<i
    return yes,no

def possible(a,y,n):
    opts=[y]
    for j in bits(((1<<len(a))-1)&~(y|n)):
        opts+=[v|(1<<j) for v in opts]
    return opts

def add(a,ys,edges=()):
    N=len(a)
    b=list(a)+list(ys)
    for i,y in enumerate(ys):
        for j in bits(y):b[j]|=1<<(N+i)
    for i,j in edges:
        b[N+i]|=1<<(N+j)
        b[N+j]|=1<<(N+i)
    return b

def violation(a,L):
    for i,b in enumerate(a):
        for j in bits(b):
            if b&a[j]:return ['triangle',i,j,next(bits(b&a[j]))]
    p=next(paths(a,L+1),None)
    if p:return ['long',p]

def close(m):
    a=tripod(m);L=2*m+1;rounds=[];words=[]
    while True:
        assert not violation(a,L)
        new={};witnesses=[];total=missing=0
        for p in paths(a,L):
            total+=1
            y,n=requirements(a,p)
            if any(i not in p and b&y==y and not b&n for i,b in enumerate(a)):continue
            missing+=1
            good=[];rejected=[]
            for v in possible(a,y,n):
                fail=violation(add(a,[v]),L)
                if fail:rejected.append([v,fail])
                else:good.append(v)
            if not good:
                return dict(m=m,L=L,rounds=rounds,status='impossible',graph=a,
                            obstruction=dict(path=p,yes=y,no=n,rejected=rejected))
            if len(good)>1:raise ValueError(('ambiguous old incidence',p,good))
            new.setdefault(good[0],p)
            witnesses.append([p,good[0]])
        rounds.append(dict(old=len(a),paths=total,missing=missing,added=len(new),matches=witnesses))
        if not new:break
        ys=list(new)
        for i,j in combinations(range(len(ys)),2):
            # Simultaneously include one representative of each distinct type.
            # Adding a mutual edge must be impossible in these instances.
            assert violation(add(a,[ys[i],ys[j]],[(0,1)]),L)
        for v,p in new.items():words.append(p)
        a=add(a,ys)
    return dict(m=m,L=L,status='closed',rounds=rounds,graph=a,definitions=words)

def present(a,L):
    cycles=set();count=0
    for p in paths(a,L):
        mask=sum(1<<i for i in p)
        ends=(1<<p[0])|(1<<p[-1])
        z=[i for i in bits(a[p[0]]&a[p[-1]]&~mask) if a[i]&mask==ends]
        assert len(z)==1
        cyc=p+z;count+=1
        i=cyc.index(min(cyc));cyc=cyc[i:]+cyc[:i]
        cycles.add(min(tuple(cyc),tuple(cyc[:1]+cyc[:0:-1])))
    assert len(cycles)*(L+1)==count
    return sorted(cycles)

def build(out):
    # A checkable symbolic obstruction in obstruction.py proves the upper
    # bound on arm length. Check the smaller cases without a node budget.
    from obstruction import check
    results=[]
    for m in count(1):
        # Once both obstruction templates fit, the proof covers all
        # larger m. These are supplied templates, not a learned theorem.
        if check(m):break
        results.append(close(m))
    for r in results:
        print('arm',r['m'],r['status'],[(t['old'],t['paths'],t['missing'],t['added']) for t in r['rounds']])
    best=max((r for r in results if r['status']=='closed'),key=lambda r:r['m'])
    a=best['graph'];L=best['L']
    cycles=present(a,L)
    rules=dict(vertices=len(a),edges=[[i,j] for i,x in enumerate(a) for j in bits(x) if i<j],
               cycles=cycles,definitions=best['definitions'],seed=len(tripod(best['m'])))
    print('selected',best['m'],'vertices',len(a),'edges',len(rules['edges']),'cycles',len(cycles))
    for name,obj in [('growth.json',results),('presentation.json',rules)]:
        (out/name).write_text(json.dumps(obj,separators=(',',':'))+'\n')
    return results,rules

if __name__=='__main__':build(Path(__file__).resolve().parent)
