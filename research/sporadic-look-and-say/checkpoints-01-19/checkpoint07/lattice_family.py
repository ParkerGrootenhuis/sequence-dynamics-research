"""Uniform Type-II lattice neighbor comparison, with exact rank32 reproduction."""
from collections import Counter
from itertools import combinations,product
from delta import cw_iter,code,basis
import csv
def bits(b):return [i for i in range(b.bit_length()) if b>>i&1]
def gf_rank(vs):
    piv={}
    for v in vs:
        while v:
            i=v.bit_length()-1
            if i not in piv:piv[i]=v;break
            v^=piv[i]
    return len(piv)
def octad_stats(bs,n):
    pairs=Counter(t for b in bs for t in combinations(bits(b),2))
    pt=Counter(i for b in bs for i in bits(b))
    inter=Counter((a&b).bit_count() for a,b in combinations(bs,2))
    return sorted(Counter(pairs.get(t,0) for t in combinations(range(n),2)).items()), sorted(Counter(pt.get(i,0) for i in range(n)).items()),sorted(inter.items()),gf_rank(bs)

def compare():
    rows=list(csv.DictReader(open('delta_orbits.tsv'),delimiter='\t'))
    fam40=[];latt40=[]
    for r in rows:
        if not int(r['typeII']) or int(r['min_distance'])<8:continue
        p=int(r['p']);n=2*p;f=int(r['mask'])
        octads=[];W=Counter()
        for c in cw_iter(f,p):
            wt=c.bit_count();W[wt]+=1
            if wt==8:octads.append(c)
        assert W=={int(k):int(v) for k,v in (t.split(':') for t in r['weight_enumerator'].strip(',').split(','))}
        ps,pts,isec,rank=octad_stats(octads,n)
        count2=2*n*(n-1);count8=128*len(octads)
        odd=n*2**p if n==24 else 2**p if n==32 else 0
        print('rank',n,'mask',f,'octads',len(octads),'octad span',rank,'pair multiplicities',ps,'point multiplicities',pts,flush=True)
        print('  octad intersections',isec,'shell shapes two/octad/odd',count2,count8,odd,'total',count2+count8+odd,flush=True)
        if n==40:
            fam40.append(tuple(ps))
            # Lattice isometry invariant: for every minimal vector count other
            # minimal vectors with absolute physical inner product 2.
            # two-coordinate type: 8(n-2)+64*lambda_ij.
            # signed octad type: 56 (two-coordinate) +56 (same octad) +
            # 16 for each other octad intersecting in four coordinates.
            hist=Counter()
            for lam,multiplicity in ps:hist[8*(n-2)+64*lam]+=4*multiplicity
            for b in octads:
                n4=sum((b&c).bit_count()==4 for c in octads)
                hist[112+16*n4]+=128
            assert sum(hist.values())==count2+count8
            latt40.append(tuple(sorted(hist.items())))
            print('  shell-span index',2**(1+p-rank),'lattice abs-dot2 valency histogram',sorted(hist.items()),flush=True)
    assert len(fam40)==len(set(fam40))==9
    print('all 9 length40 type-II distance-eight affine representatives inequivalent by pair incidence',flush=True)
    print('distinct lattice valency histograms',len(set(latt40)),'among 9 rank40 outputs',flush=True)
def odd_vec(c,n):return tuple(-1 if c>>j&1 else 1 for j in range(n))
def diff(a,b):return tuple(x-y for x,y in zip(a,b))
def norm(v):return sum(x*x for x in v)
def reproduce32():
    n=32;C=code(607,16);O={odd_vec(c,n) for c in C};assert len(O)==65536
    octads=sorted(c for c in C if c.bit_count()==8)
    E8=set();E2=set();lookup={}
    for b in octads:
        reps={}
        for c in C:
            reps.setdefault(c&b,c)
            if len(reps)==128:break
        assert len(reps)==128 and all(k.bit_count()%2==0 for k in reps)
        ss={}
        for k,c in reps.items():
            v=diff(odd_vec(c,n),odd_vec(c^b,n));assert norm(v)==32
            E8.add(v);ss[k]=v
        for i,j in combinations(bits(b),2):
            if (i,j) in lookup:continue
            lookup[i,j]=b
            for a,d in product((0,1),repeat=2):
                k=(a<<i)|(d<<j)
                if k.bit_count()%2:k|=1<<next(t for t in bits(b) if t not in (i,j))
                v=diff(ss[k],ss[k^(1<<i)^(1<<j)]);assert norm(v)==32
                E2.add(v)
    assert len(lookup)==496 and len(E8)==79360 and len(E2)==1984
    # independent enumeration by shape
    standard2=set()
    for i,j in combinations(range(n),2):
        for a,d in product((-4,4),repeat=2):
            v=[0]*n;v[i]=a;v[j]=d;standard2.add(tuple(v))
    standard8=set()
    for b in octads:
        ii=bits(b)
        for signs in product((-2,2),repeat=8):
            if sum(signs)%8:continue
            v=[0]*n
            for j,s in zip(ii,signs):v[j]=s
            standard8.add(tuple(v))
    assert E2==standard2 and E8==standard8
    shell=O|E8|E2;assert len(shell)==146880
    # Generalized congruences: all x parity m; code (x-m)/2 mod2; sum x=0 mod 8.
    assert all(norm(v)==32 and all(t%2==v[0]%2 for t in v) and sum(v)%8==0
               and sum((((x-v[0]%2)//2)%2)<<j for j,x in enumerate(v)) in C for v in shell)
    print('rank32 exact odd population',len(O),'first-wave octads',len(E8),'second-wave two-coordinate vectors',len(E2),'total',len(shell))
    print('all assertions passed')
if __name__=='__main__':compare();reproduce32()
