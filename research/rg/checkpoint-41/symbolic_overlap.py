"""Exact finite affine branch certificate. No numerical solver, no bound above on inputs.
Each input green magnitude is base + nonnegative integer variable.
We overapproximate equality feasibility; impossible branches may be checked too.
"""
from itertools import product
from math import gcd
from collections import Counter
import json

BASE=25
N=8
ZERO=(0,)*(N+1)
def const(x): return (0,)*N+(x,)
def var(i): return tuple(int(j==i) for j in range(N))+(BASE,)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(a,k): return tuple(k*x for x in a)
def sub(a,b): return add(a,scale(b,-1))
def canon(a):
    g=0
    for x in a:g=gcd(g,abs(x))
    if not g:return a
    s=next(x for x in a if x)
    return tuple(x//(g if s>0 else -g) for x in a)
def reduce(a,eq):
    for b in eq:
        p=next(i for i,x in enumerate(b) if x)
        if a[p]:a=canon(sub(scale(a,b[p]),scale(b,a[p])))
    return canon(a)
def impossible(a):
    # affine expression cannot be zero on nonnegative variables
    return (a[-1]>0 and min(a[:-1])>=0) or (a[-1]<0 and max(a[:-1])<=0)
def equal(a,b,ctx):
    eq,ne=ctx
    d=reduce(sub(a,b),eq)
    if d==ZERO:yield True,ctx;return
    if impossible(d) or d in ne:yield False,ctx;return
    # d has a nonzero variable coefficient; constant contradictions were rejected.
    ee=tuple(sorted(eq+(d,),key=lambda r:next(i for i,x in enumerate(r) if x)))
    nn=tuple(sorted(set(reduce(r,ee) for r in ne)))
    if ZERO not in nn:yield True,(ee,nn)
    yield False,(eq,tuple(sorted(set(ne+(d,)))))

def group_adj(w,ctx,red_only=False):
    """Yield adjacent equal runs, branching at every unresolved affine equality."""
    if not w:yield (),ctx;return
    def go(i,runs,c):
        if i==len(w):yield runs,c;return
        s,a=w[i];ss,b,k=runs[-1]
        if s!=ss or (red_only and s<0):
            yield from go(i+1,runs+((s,a,1),),c);return
        for same,cc in equal(a,b,c):
            v=runs[:-1]+((ss,b,k+1),) if same else runs+((s,a,1),)
            yield from go(i+1,v,cc)
    s,a=w[0];yield from go(1,((s,a,1),),ctx)

def fuse(w,ctx,stats):
    for runs,c in group_adj(w,ctx):
        if all(k==1 for _,_,k in runs):yield w,c;continue
        v=tuple((s,a) if k==1 else (-1,scale(a,k)) for s,a,k in runs)
        stats['fusion_passes']+=1
        yield from fuse(v,c,stats)

def step(w,ctx,stats):
    # Exterior protected guards provide one donor to each outer green.
    assert w[0][0]==w[-1][0]==-1
    n=len(w);ds=Counter();fed={}
    for i,(s,a) in enumerate(w):
        if s!=-1:continue
        donors=[j for j in (i-1,i+1) if j in (-1,n) or w[j][0]==1]
        if donors:
            fed[i]=len(donors)
            for j in donors:ds[j]+=1
    for j,d in ds.items():
        if j in (-1,n):assert d==1;continue
        a=w[j][1];assert min(a[:-1])>=0 and a[-1]>=d,('nonclean',w,j,d)
    v=[]
    for i,(s,a) in enumerate(w):
        if s==-1:v.append((-1 if i in fed else 1,add(a,const(fed.get(i,0))),i not in fed))
        else:
            b=sub(a,const(ds[i]));assert min(b)>=0,('negative magnitude',w)
            assert b==ZERO or b[-1]>0,('possible zero affine red',b)
            if b!=ZERO:v.append((1,b,False))
    # Only originally red entries are grouped/reproduced; flipped greens
    # and surviving greens interrupt red runs, even if their values agree.
    def reproduce(i,out,c):
        if i==len(v):yield out,c;return
        s,a,flip=v[i]
        if flip or s<0:yield from reproduce(i+1,out+((s,a),),c);return
        j=i+1
        while j<len(v) and v[j][0]==1 and not v[j][2]:j+=1
        for runs,cc in group_adj(tuple((ss,b) for ss,b,_ in v[i:j]),c):
            pair=tuple(x for _,b,k in runs for x in ((1,const(k)),(1,b)))
            yield from reproduce(j,out+pair,cc)
    for raw,c in reproduce(0,(),ctx):yield from fuse(raw,c,stats)

def regular(w):
    i=H=C=0;cuts=[]
    while i<len(w):
        j=i
        while j<len(w) and w[j][0]<0:j+=1
        if j-i not in (1,2):return None
        H+=j-i
        if j==len(w):return H,C,cuts
        if j+2>=len(w) or w[j]!=(1,const(1)) or w[j+1][0]!=1 or w[j+1][1][-1]<2:return None
        C+=1;cuts.append(j);i=j+2

def run():
    allstats=Counter();rows=[];leaves=[]
    for l,m,r,h,rev in product((1,2),(1,2),(1,2),range(1,5),(0,1)):
        stats=Counter();n=l+m+r
        w=tuple((-1,var(i)) for i in range(l))+((1,const(1)),(1,const(2+h*rev)), )+tuple((-1,var(i)) for i in range(l,l+m))+((1,const(1)),(1,const(2+h*(1-rev))))+tuple((-1,var(i)) for i in range(l+m,n))
        ne=[]
        if m==2:ne.append(canon(sub(var(l),var(l+1))))
        if l==2:ne.append(canon(sub(var(0),var(1))))
        if r==2:ne.append(canon(sub(var(n-2),var(n-1))))
        def visit(v,ctx,t,trace):
            stats['nodes']+=1;stats['max_width']=max(stats['max_width'],len(v))
            assert all(min(b[:-1])>=0 and b[-1]>0 for _,b in v)
            assert all(b[-1]>=2 and (b[-1]>=13 or b[:-1]==ZERO[:-1]) for s,b in v if s<0)
            expires=0
            # Every protected face visible at every state is mature.
            for j in range(1,len(v)-2):
                if v[j]==(1,const(1)) and v[j+1][0]==1 and v[j-1][0]==v[j+2][0]==-1:
                    if v[j+1][1]==const(2):expires+=1
                    else:assert v[j+1][1][-1]>=3
                    for face in (j-1,j+2):
                        assert v[face][1][-1]+v[j+1][1][-1]-1>=7,('immature',v,j,face)
                        stats['face_checks']+=1
            assert expires==int(t in (0,h)),('unexpected expiry',t,h,v)
            R=regular(v)
            if t>=h+1 and R:
                H,C,cuts=R
                assert H<=n,(l,r,h,rev,t,v,'H')
                assert H+C<=n+2,(l,r,h,rev,t,v,'Z')
                for j in cuts:
                    assert v[j+1][1][-1]>=6,(l,r,h,rev,t,v,'short cut')
                stats['leaves']+=1;stats['max_return']=max(stats['max_return'],t)
                stats['max_delta_H']=max(stats.get('max_delta_H',-999),H-n)
                stats['max_delta_Z']=max(stats.get('max_delta_Z',-999),H+C-n-2)
                stats['min_new_B']=min(stats.get('min_new_B',10**9),*( [v[j+1][1][-1] for j in cuts] or [10**9]))
                # Count internal double colonies in the resulting core.
                doubles=sum(b-a==4 for a,b in zip(cuts,cuts[1:]))
                stats['max_internal_doubles']=max(stats['max_internal_doubles'],doubles)
                # No potential E2 or Es candidate even when every G2 is treated as marked.
                assert t>=h+2
                for tt,vv in enumerate(trace):
                    k=len(vv)
                    unfed=[s<0 and i>0 and i<k-1 and vv[i-1][0]<0 and vv[i+1][0]<0 for i,(s,b) in enumerate(vv)]
                    for i in range(k):
                        if not unfed[i] or (i>0 and unfed[i-1]):continue
                        j=i+1
                        while j<k and unfed[j]:j+=1
                        W=[b for s,b in vv[i:j]]
                        stats['flip_checks']+=1
                        if len(W)>=2:
                            assert not(W[0]==W[-1]==const(2)),('E2 candidate',W)
                            assert not(const(2) in (W[0],W[-1]) and (W[-1] in tuple(map(const,(4,5,6))) or W[-1]==const(2) and W[-2]==const(4))),('Es candidate',W)
                        p=sum(b==const(2) for b in W[1:-1]);stats['possible_promises']+=p
                        if p:assert tt+4<=t,('outstanding promise',tt,t,W)
                # Exact signed deadline gap for every internal double at return.
                expected=int(m==2 and ((not rev and r==2) or (rev and l==2)))
                assert doubles==expected,('double classification',v)
                for i,j in zip(cuts,cuts[1:]):
                    if j-i!=4:continue
                    gap=sub(v[j+1][1],v[i+1][1])
                    want=add(sub(var(l+m),var(l)),const(2*h)) if not rev else add(sub(var(l+m-1),var(l-1)),const(-2*h+int(r==2)))
                    assert gap==want,('gap formula',gap,want)
                    stats['double_gap_checks']+=1
                leaves.append(dict(l=l,m=m,r=r,h=h,right_first=rev,t=t,eq=ctx[0],ne=ctx[1],trace=trace+[v],H=H,C=C,internal_doubles=doubles))
                return
            assert t<9,(l,r,h,rev,t,v,ctx,'no return')
            for z,c in step(v,ctx,stats):visit(z,c,t+1,trace+[v])
        visit(w,((),tuple(ne)),0,[])
        rows.append(dict(l=l,m=m,r=r,h=h,right_first=rev,**stats));print(rows[-1],flush=True)
        for k,v in stats.items():
            if k.startswith('max'):allstats[k]=max(allstats.get(k,-999),v)
            elif k.startswith('min'):allstats[k]=min(allstats.get(k,10**9),v)
            else:allstats[k]+=v
    print('PASS',dict(allstats),flush=True)
    with open('symbolic_results.json','w') as f:json.dump(rows,f,indent=2)
    with open('symbolic_leaves.json','w') as f:json.dump(leaves,f,separators=(',',':'))
if __name__=='__main__':run()
