"""Incremental missing-XOR description rule. No target n in rule."""
import itertools, collections, math, json, random, argparse
from pathlib import Path

def xor_span(gens):
    s=[0]
    for x in gens:s.extend(x^v for v in s[:])
    return s

def kernel(columns):
    piv={}
    gens=[]
    for j,c in enumerate(columns):
        w=1<<j
        while c:
            i=c.bit_length()-1
            if i not in piv:
                piv[i]=(c,w)
                break
            x,y=piv[i]
            c^=x;w^=y
        if not c:gens.append(w)
    return gens,len(piv)

def parity_extend(w,n):
    return w|((w.bit_count()%2)<<n)

def check(columns,d,full=False):
    n=len(columns);b,r=kernel(columns)
    es=[parity_extend(w,n) for w in b]
    de=all(w.bit_count()%4==0 for w in es) and all((x&y).bit_count()%2==0 for i,x in enumerate(es) for y in es[:i])
    so=all((x&y).bit_count()%2==0 for i,x in enumerate(es) for y in es[:i])
    row=dict(n=n,rank=r,k=len(b),sphere=sum(math.comb(n,i) for i in range(min(n,(d-1)//2)+1)),syndromes=1<<r,perfect=False,
             extended_doubly_even=de,extended_self_orthogonal=so,extended_self_dual=so and 2*len(b)==n+1)
    row['perfect']=row['sphere']==row['syndromes']
    if full and len(b)<=20:
        C=xor_span(es)
        row['weight_distribution']=dict(sorted(collections.Counter(w.bit_count() for w in C).items()))
        row['min_distance']=min((w.bit_count() for w in C if w),default=None)
    return row

def grow(d,steps,choice='mex',seed=0,cap=2_000_000):
    """Exact cumulative <=i sums. In alternative rules choose an available
       value from the CURRENT span, else use the first new basis vector.
       Coordinates are distinct because d>=3."""
    k=d-2;t=(d-1)//2
    sums=[{0} for _ in range(k+1)]
    columns=[];rng=random.Random(seed);rank=0;rows=[]
    for n in range(1,steps+1):
        bad=sums[k];N=1<<rank
        if len(bad)==N:h=N
        elif choice=='mex':
            h=0
            while h in bad:h+=1
        elif choice=='max':
            h=N-1
            while h in bad:h-=1
        elif choice=='random':
            # exact uniform random missing syndrome, rejection then list if scarce
            if N-len(bad)<N//10:
                h=rng.choice([v for v in range(N) if v not in bad])
            else:
                while True:
                    h=rng.randrange(N)
                    if h not in bad:break
        else:raise ValueError(choice)
        assert h not in bad
        columns.append(h)
        if h==N:rank+=1
        for i in range(k,0,-1):
            sums[i].update(v^h for v in sums[i-1])
        row=check(columns,d)
        assert rank==row['rank']
        assert len(sums[t])==row['sphere'] # no error syndrome collisions
        assert len(sums[k])<=row['syndromes']
        row['new_column']=h
        row['blocked']=len(sums[k])
        if h==N or row['perfect']:
            assert len(sums[t])==row['sphere']
        if row['perfect'] or row['extended_self_dual']:
            row=check(columns,d,True)|{'new_column':h,'blocked':len(sums[k])}
        rows.append(row)
        if len(sums[k])>cap:break
    return columns,rows

def audit_golay(columns):
    b,r=kernel(columns);n=len(columns)
    assert n==23 and r==11
    B=[parity_extend(w,n) for w in b]
    C=xor_span(B)
    assert collections.Counter(x.bit_count() for x in C)=={0:1,8:759,12:2576,16:759,24:1}
    octads=[w for w in C if w.bit_count()==8]
    cover=collections.Counter(tuple(c) for w in octads for c in itertools.combinations([i for i in range(24) if w>>i&1],5))
    assert len(cover)==math.comb(24,5) and set(cover.values())=={1}
    return B,dict(blocks=len(octads),pentads=len(cover))

def main():
    out={};found=[]
    for d in (3,5,7,9,11):
        cols,rows=grow(d,32)
        out[str(d)]=dict(columns=cols,rows=rows)
        print('d',d,'tested through',len(cols),'columns',cols,flush=True)
        for row in rows:
            if row['perfect'] or row['extended_self_dual']:
                print(' ',row,flush=True)
            if row['perfect'] and 1<row['k'] and row['extended_doubly_even']:
                found.append((d,row['n'],row['k']))
    print('nontrivial perfect doubly-even extensions',found,flush=True)
    assert found==[(3,7,4),(7,23,12)]
    cols=out['7']['columns'][:23]
    B,audit=audit_golay(cols);out['golay']=dict(generators=B,audit=audit)
    print('Golay generators',B,'audit',audit,flush=True)
    for choice in ('max','random'):
        for d in (3,5,7,9):
            nsteps=32 if d<9 else 24
            stats=collections.Counter();trials=1 if choice=='max' else 20
            for seed in range(trials):
                cs,rs=grow(d,nsteps,choice,seed)
                perf=tuple((r['n'],r['k'],r['extended_doubly_even']) for r in rs if r['perfect'] and r['k']>1)
                stats[perf]+=1
                if d==7 and any(r['n']==23 and r['perfect'] for r in rs):audit_golay(cs[:23])
            print('alternative',choice,d,'trials',trials,'nontrivial perfect',dict(stats),flush=True)
            out['alternatives:'+choice+':'+str(d)]={str(k):v for k,v in stats.items()}
    Path('greedy_syndrome.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
