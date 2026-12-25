"""Enumerate every maximal totally singular context of the K12 norm form.
No restriction to collision frames. Exact RREF/alternating graph enumeration.
"""
from pathlib import Path
from itertools import combinations
from collections import Counter
import sys,json
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'checkpoint19'))
from geometry_collisions import native,catalog,independent_w,canon
from companion_balance import laws,polarrank
from square_laws import kernel,insert

def spans(basis):
    out=[0]
    for u in basis:out += [v^u for v in out]
    return out

def hyperbolic(G):
    n=len(G);assert n%2==0
    a=np.arange(1<<n,dtype=np.int64)
    L=(a[:,None]>>np.arange(n))&1
    weights=np.einsum('ij,ij->i',L@G,L);assert not np.any(weights%2)
    q=weights//2%2
    h=n//2
    parity=np.array([i.bit_count()%2 for i in range(1<<n)],np.uint8)
    def pair(v):
        mask=int(((L[v]@G)%2)@(1<<np.arange(n,dtype=np.int64)))
        return parity[a&mask]
    pool=a;X=[];Y=[]
    for _ in range(h):
        x=int(pool[(pool!=0)&(q[pool]==0)][0])
        px=pair(x)
        y=int(pool[(q[pool]==0)&(px[pool]==1)][0])
        py=pair(y)
        X.append(x);Y.append(y);pool=pool[(px[pool]==0)&(py[pool]==0)]
    assert len(pool)==1
    coords=np.zeros(len(a),np.int64)
    for i,(x,y) in enumerate(zip(X,Y)):
        coords += (pair(y).astype(np.int64)<<i)+(pair(x).astype(np.int64)<<(h+i))
    assert len(set(map(int,coords)))==len(a)
    mask=(1<<h)-1
    assert np.array_equal(q,parity[(coords&mask)&(coords>>h)])
    inv=np.argsort(coords)
    return X,Y,coords,inv

def subspaces(h,d):
    for piv in combinations(range(h),d):
        nonp=[i for i in range(h) if i not in piv]
        free=[(i,j) for i,p in enumerate(piv) for j in nonp if j>p]
        for val in range(1<<len(free)):
            rows=[1<<i for i in piv]
            for k,(i,j) in enumerate(free):
                if val>>k&1:rows[i]|=1<<j
            ann=[(1<<j)^sum(((rows[i]>>j)&1)<<p for i,p in enumerate(piv)) for j in nonp]
            yield piv,rows,ann

def contexts(h):
    for d in range(h+1):
        ij=list(combinations(range(d),2))
        for piv,rows,ann in subspaces(h,d):
            for val in range(1<<len(ij)):
                x=[0]*d
                for k,(i,j) in enumerate(ij):
                    if val>>k&1:x[i]|=1<<piv[j];x[j]|=1<<piv[i]
                yield d,tuple(ann+[a|(b<<h) for a,b in zip(x,rows)])

def plateau(cnt):
    N=len(cnt);h=N.bit_length()-1
    hist=np.bincount(cnt)
    out=[]
    for m in np.flatnonzero(hist>=N//2):
        if m==0:continue
        p={}
        for i in np.flatnonzero(cnt!=m):insert(p,int(i))
        if len(p)<h:out.append((int(m),len(p)))
    assert len(out)<=1
    return tuple(out)

def separation(dot2,probe):
    if len(probe)==0:return 1,len(dot2)*(len(dot2)-1)//2
    S=dot2[:,probe]
    order=np.lexsort(S.T)
    starts=np.r_[0,np.flatnonzero(np.any(S[order[1:]]!=S[order[:-1]],axis=1))+1,len(S)]
    counts=np.diff(starts)
    return len(counts),int(counts@(counts-1)//2)

def run():
    arr,labels,G,J,den,m,label,det=native(4,3,5)
    n=len(G);h=n//2;assert n==12
    # Verify nonzero reversible law, using the previous shortest relation evaluation.
    _,p,dim=laws(labels,n);K=kernel(p,dim)
    q=sum((int(G[i,i])//2%2)<<i for i in range(n))|sum((int(G[i,j])%2)<<(n+k) for k,(i,j) in enumerate(combinations(range(n),2)))
    assert K==[q] and polarrank(q,n)==n
    X,Y,coords,inv=hyperbolic(G)
    mask=(1<<h)-1;L=coords[labels];N=1<<n
    parity=np.array([i.bit_count()%2 for i in range(N)],np.uint8)
    v=np.arange(N,dtype=np.int64)
    # commutator pairing bit for every v, against each shortest line
    dual=(L>>h)|((L&mask)<<h)
    pair=parity[v[:,None]&dual[None,:]]
    # A direct old-context dictionary, to distinguish generated contexts from first collisions.
    classes,_=catalog(arr,labels,J);first={}
    for w,Fr in classes.items():
        F=np.array(sorted(Fr),np.int64)
        half={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
        B=independent_w(w,half);assert len(B)==h
        key=tuple(sorted(spans([int(coords[x]) for x in B])))
        assert key not in first;first[key]=w
    dot2=(arr@J@arr.T)**2
    hist=Counter();details=Counter();dcounts=Counter();firstseen=0;success=[];example={};bad={};rankhist=Counter()
    for d,B in contexts(h):
        dcounts[d]+=1
        chars=np.zeros(len(L),np.uint8)
        for i,b in enumerate(B):chars|=pair[b]<<i
        cnt=np.bincount(chars,minlength=1<<h)
        pp=plateau(cnt)
        probes=np.flatnonzero(chars==0)
        sep,coll=separation(dot2,probes)
        hist[(len(probes),pp,sep,coll)]+=1
        space=tuple(sorted(spans(B)))
        if space in first:
            firstseen+=1;assert len(probes)==30 and sep==348 and pp==((6,5),)
        # Verify every generated context distinct by its projection/intersection
        # parametrization. A compact independent check of singularity and basis.
        assert len(space)==1<<h and all(((x&mask)&(x>>h)).bit_count()%2==0 for x in space)
        details[(bool(pp),sep==len(arr))]+=1
        k=(len(probes),pp,sep,coll)
        if k not in example:example[k]=[hex(int(inv[b])) for b in B]
        if pp and sep==len(arr):
            if len(success)<10:success.append([hex(int(inv[b])) for b in B])
    expected=2
    for i in range(1,h):expected*=1+(1<<i)
    assert sum(dcounts.values())==expected and firstseen==len(first)
    print('dimension',n,'all maximal totally singular contexts',expected,'projection ranks',dict(sorted(dcounts.items())), 'first collision contexts included',firstseen,flush=True)
    print('joint plateau/separation',dict(details),flush=True)
    for k,c in sorted(hist.items()):print(k,':',c,flush=True)
    print('success examples',success,flush=True)
    (Path(__file__).parent/'all_contexts.json').write_text(json.dumps(dict(hyperbolic_X=X,hyperbolic_Y=Y,rows=[dict(probes=k[0],plateau=k[1],signatures=k[2],collisions=k[3],count=c,witness=example[k]) for k,c in sorted(hist.items())],success_examples=success,projection_counts=dict(dcounts),first_collision_count=firstseen),indent=2)+'\n')
if __name__=='__main__':run()
