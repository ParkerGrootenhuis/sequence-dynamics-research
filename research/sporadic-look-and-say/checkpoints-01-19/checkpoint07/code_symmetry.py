"""Exact octad-incidence comparison, automorphism stabilizer chains and certificates.
No group or code tables; code equivalence checked on a generating basis.
"""
from collections import Counter,defaultdict
from itertools import combinations,product
import json,csv,time
from math import prod
from sympy import Poly,symbols
from delta import basis as delta_basis, cw_iter,mod2_poly_mask,recip
from difference_parity import generators,span,select
from sympy.combinatorics import Permutation,PermutationGroup

def mul(a,b):
    t=0
    while b:
        if b&1:t^=a
        a<<=1;b>>=1
    return t

def cyclic31():
    x=symbols('x');fs={mod2_poly_mask(f) for f,k in Poly(x**31+1,x,modulus=2).factor_list()[1]}-{3}
    pairs=[]
    while fs:
        f=min(fs);fs.remove(f);g=recip(f);assert g in fs;fs.remove(g);pairs.append((f,g))
    assert len(pairs)==3
    out={}
    for t in product((0,1),repeat=3):
        g=1
        for p,i in zip(pairs,t):g=mul(g,p[i])
        bs=[(g<<i)|(1<<31) for i in range(16)]
        assert span(bs)==span(generators(g,31))
        out['cyc'+''.join(map(str,t))]=bs
    return out

def gf_pivots(vs):
    piv={}
    for v in vs:
        while v:
            i=v.bit_length()-1
            if i in piv:v^=piv[i]
            else:piv[i]=v;break
    return piv
def in_span(v,piv):
    while v:
        i=v.bit_length()-1
        if i not in piv:return False
        v^=piv[i]
    return True
def permute(v,p):
    x=0
    while v:
        b=v&-v;v^=b;x|=1<<p[b.bit_length()-1]
    return x

class Code:
 def __init__(self,name,bs,n):
    self.name=name;self.n=n;self.bs=list(bs);self.piv=gf_pivots(bs)
    C=span(bs);self.W=Counter(x.bit_count() for x in C)
    self.d=min(w for w in self.W if w)
    self.blocks=sorted(x for x in C if x.bit_count()==self.d)
    self.inc=[sum((v>>i&1)<<j for j,v in enumerate(self.blocks)) for i in range(n)]
    self.all=(1<<len(self.blocks))-1
    self.rank=len(gf_pivots(self.blocks))
    self.fingerprint=[]
    for k in (1,2,3,4):
        hist=Counter()
        for b in self.blocks:
            ii=[i for i in range(n) if b>>i&1]
            hist.update(combinations(ii,k))
        counts=Counter(hist.values());counts[0]+=__import__('math').comb(n,k)-len(hist)
        self.fingerprint.append(tuple(sorted((x,y) for x,y in counts.items() if y)))
    self.invariant=(tuple(sorted(self.W.items())),self.rank,tuple(self.fingerprint))
 def verify(self,other,p):
    return all(in_span(permute(v,p),other.piv) for v in self.bs)

def split(A,B,groups,i,j):
    out=[]
    for a,b in groups:
        aa,bb=a&A.inc[i],b&B.inc[j]
        if aa.bit_count()!=bb.bit_count():return None
        if aa:out.append((aa,bb))
        qa=a^aa;qb=b^bb
        if qa:out.append((qa,qb))
    return out

def signatures(A,B,groups,pairs):
    aa=defaultdict(list);bb=defaultdict(list);xset={i for i,j in pairs};yset={j for i,j in pairs}
    for i in range(A.n):
        if i not in xset:aa[tuple((A.inc[i]&a).bit_count() for a,b in groups)].append(i)
        if i not in yset:bb[tuple((B.inc[i]&b).bit_count() for a,b in groups)].append(i)
    if aa.keys()!=bb.keys() or any(len(aa[s])!=len(bb[s]) for s in aa):return None
    return aa,bb

def iso(A,B,forced=()):
    if A.invariant!=B.invariant:return None,0
    groups=[(A.all,B.all)];pairs=[]
    for i,j in forced:
        groups=split(A,B,groups,i,j)
        if groups is None:return None,0
        pairs.append((i,j))
    calls=0
    def rec(groups,pairs):
        nonlocal calls
        calls+=1
        if len(pairs)==A.n:
            p=[0]*A.n
            for i,j in pairs:p[i]=j
            return p if A.verify(B,p) else None
        ss=signatures(A,B,groups,pairs)
        if ss is None:return None
        aa,bb=ss
        # If all candidate cells singleton, no branching necessary; check exact permutation.
        if all(len(v)==1 for v in aa.values()):
            ps=pairs+[(v[0],bb[s][0]) for s,v in aa.items()]
            p=[0]*A.n
            for i,j in ps:p[i]=j
            return p if A.verify(B,p) else None
        s=min(aa,key=lambda t:(len(aa[t]),aa[t][0]));i=aa[s][0]
        for j in bb[s]:
            g=split(A,B,groups,i,j)
            if g is not None:
                p=rec(g,pairs+[(i,j)])
                if p is not None:return p
        return None
    p=rec(groups,pairs)
    return p,calls

def automorphisms(C):
    forced=[];groups=[(C.all,C.all)];factors=[];witnesses=[];totalcalls=0
    while len(forced)<C.n:
        aa,_=signatures(C,C,groups,forced)
        # Include singleton cells first: they are forced pointwise by previous base.
        single=[v[0] for v in aa.values() if len(v)==1]
        if single:
            for i in sorted(single):
                forced.append((i,i));groups=split(C,C,groups,i,i)
            continue
        s=min(aa,key=lambda t:(len(aa[t]),aa[t][0]));i=aa[s][0]
        orbit=[i];failed=[];calls=0
        for j in aa[s][1:]:
            p,c=iso(C,C,forced+[(i,j)]);calls+=c
            if p is not None:
                assert C.verify(C,p) and all(p[a]==b for a,b in forced+[(i,j)])
                orbit.append(j);witnesses.append(p)
            else:failed.append(j)
        factors.append({'base':i,'orbit':orbit,'failed':failed,'fixed':[a for a,b in forced],'calls':calls})
        totalcalls+=calls
        print('  base',i,'orbit',len(orbit),'candidate cell',len(aa[s]),'calls',calls,flush=True)
        forced.append((i,i));groups=split(C,C,groups,i,i)
    order=prod(len(f['orbit']) for f in factors)
    if witnesses:
        G=PermutationGroup([Permutation(p) for p in witnesses]);assert G.order()==order
    else:assert order==1
    print('  exact group order',order,'stabilizer factors',[len(f['orbit']) for f in factors],'total calls',totalcalls,flush=True)
    return {'order':order,'factors':factors,'witnesses':witnesses}

def main():
    cs32=[Code('delta607',delta_basis(607,16),32)]
    for name,bs in cyclic31().items():cs32.append(Code(name,bs,32))
    # Independent polynomial-evaluation and QR comparison codes, no library.
    rm=[sum(1<<i for i in range(32) if i&m==m) for m in range(32) if m.bit_count()<=2]
    qr=sum(1<<((k*k)%31) for k in range(1,31))
    cs32 += [Code('RM(2,5)',rm,32),Code('QR31',generators(qr,31),32)]
    classes=[];equivs={}
    for C in cs32:
        assert C.d==8 and C.rank==16
        print('code',C.name,'t4 signature',C.fingerprint[3],flush=True)
        for group in classes:
            D=group[0];p,calls=iso(C,D)
            if p is not None:
                print('  equivalent to',D.name,'calls',calls,flush=True);group.append(C);equivs[C.name]={'rep':D.name,'perm':p};break
            if C.invariant==D.invariant:print('  invariant collision with',D.name,'non-equivalent, calls',calls,flush=True)
        else:classes.append([C])
    print('rank32 classes',[[C.name for C in g] for g in classes],flush=True)
    cert={'classes':[[C.name for C in g] for g in classes],'equivalences':equivs,'groups':{}}
    cs=[g[0] for g in classes]
    cs.append(Code('golay_delta379',delta_basis(379,12),24))
    for r in csv.DictReader(open('delta_orbits.tsv'),delimiter='\t'):
        if int(r['p'])==20 and int(r['typeII']) and int(r['min_distance'])==8:
            f=int(r['mask']);cs.append(Code('delta'+str(f),delta_basis(f,20),40))
    for C in cs:
        print('automorphism search',C.name,'n',C.n,'minword rank',C.rank,flush=True)
        cert['groups'][C.name]=automorphisms(C)
        with open('code_group_certificate.json','w') as f:json.dump(cert,f,separators=(',',':'))
    print('all group orders and witnesses verified')
if __name__=='__main__':main()
