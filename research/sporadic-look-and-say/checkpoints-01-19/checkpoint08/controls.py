"""Negative controls: relax rank-minimal column rule and random fixed-length
greedy Type-II subspace extension (where length and distance supplied).
"""
from greedy_syndrome import grow,kernel,check,xor_span
from collections import Counter
import random,json
from pathlib import Path

def intervene(d=7,stop=23):
    cols,_=grow(d,stop)
    out=[]
    for forced in range(stop):
        k=d-2;S=[{0} for _ in range(k+1)];cs=[];r=0;acted=False
        for i in range(stop):
            bad=S[k];N=1<<r
            if len(bad)==N:h=N
            else:
                h=0
                while h in bad:h+=1
                if i==forced:h=N;acted=True
            cs.append(h)
            if h==N:r+=1
            for j in range(k,0,-1):S[j].update(x^h for x in S[j-1])
        if acted:
            row=check(cs,d,True)
            out.append(dict(step=forced+1,rank=r,perfect=row['perfect'],columns=cs,weights=row.get('weight_distribution')))
            print('forced rank increase at',forced+1,'final rank',r,'perfect',row['perfect'],flush=True)
    return out

def add_pivot(v,p):
    while v:
        i=v.bit_length()-1
        if i in p:v^=p[i]
        else:p[i]=v;return True
    return False

def orthogonal_quotient(n,B):
    # Kernel of matrix with rows B, then basis of quotient C^perp / C.
    H=[sum((b>>j&1)<<i for i,b in enumerate(B)) for j in range(n)]
    null,r=kernel(H);assert r==len(B)
    p={}
    for b in B:assert add_pivot(b,p)
    Q=[v for v in null if add_pivot(v,p)]
    assert len(Q)==n-2*len(B)
    return Q

def random_code(n,d,seed):
    R=random.Random(seed);B=[];C=[0];counts=[]
    while len(B)<n//2:
        Q=orthogonal_quotient(n,B)
        q=len(Q);N=1<<q;chosen=None
        if q<=17:
            order=list(range(1,N));R.shuffle(order)
        else:
            # Uniform random draw of admissible cosets with rejection; if limit
            # reached, explicitly report unresolved rather than claim maximality.
            order=(R.randrange(1,N) for _ in range(100000))
        tried=0
        for a in order:
            tried+=1
            y=0
            while a:
                l=a&-a;y^=Q[l.bit_length()-1];a^=l
            if y.bit_count()%4 or any((y^x).bit_count()<d for x in C):continue
            chosen=y;break
        counts.append(tried)
        if chosen is None:
            if q>17:return dict(seed=seed,k=len(B),unresolved=True,counts=counts)
            break
        B.append(chosen);C.extend(x^chosen for x in C[:])
    assert len(C)==1<<len(B)
    W=Counter(x.bit_count() for x in C)
    assert all(w%4==0 and (w==0 or w>=d) for w in W)
    assert all((a&b).bit_count()%2==0 for a in B for b in B)
    return dict(seed=seed,k=len(B),unresolved=False,counts=counts,weight_distribution=dict(sorted(W.items())),generators=B)

def main():
    out={'interventions':intervene()}
    for n,d,trials in [(8,4,30),(24,8,100),(32,8,30)]:
        results=[random_code(n,d,seed) for seed in range(trials)]
        stats=Counter((r['k'],r['unresolved']) for r in results)
        print('fixed length',n,'distance',d,'trials',trials,'dimension and unresolved',dict(stats),flush=True)
        for r in results:
            if (n,d,r['k'])==(24,8,12):
                assert r['weight_distribution']=={0:1,8:759,12:2576,16:759,24:1}
        out[f'{n},{d}']=results
    Path('controls.json').write_text(json.dumps(out,indent=2)+'\n')
    print('all assertions passed',flush=True)
if __name__=='__main__':main()
