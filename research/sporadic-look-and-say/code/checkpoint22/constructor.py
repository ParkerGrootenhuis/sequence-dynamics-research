"""Checkpoint 22: standalone conditional Monster generator and algebra.
No prior checkpoint, stored Golay code, Leech lattice or generator tables are inputs.
Python 3.10+, numpy, sympy. Specialized frame formulas apply to the selected branch.
A, L and T denote the symmetric, shell-line and twisted sectors.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, count, product
from functools import reduce
from math import comb, isqrt, lcm
from random import Random
import json
from pathlib import Path
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from sympy.combinatorics import Permutation, PermutationGroup

MASK = (1 << 12)-1

# 1. First rootless balanced perfect binary extension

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

def discover():
    for n in count(3,2):
        r=(n-1)//2
        for t in range(1,r):
            volume=sum(comb(n,i) for i in range(t+1))
            if volume>1<<r: break
            if volume!=1<<r: continue
            k=2*t-1
            sums=[{0} for _ in range(k+1)]
            columns=[]
            for _ in range(n):
                h=0
                while h in sums[k]: h+=1
                columns.append(h)
                for j in range(k,0,-1):
                    sums[j].update(x^h for x in sums[j-1])
            b,rank=kernel(columns)
            if rank!=r: continue
            gs=[parity_extend(w,n) for w in b]
            if any(w.bit_count()%4 for w in gs): continue
            if any((x&y).bit_count()%2 for i,x in enumerate(gs) for y in gs[:i]): continue
            if 2*len(b)!=n+1: continue
            C=set(xor_span(gs))
            N=n+1
            if any(c.bit_count()==4 for c in C) or (N+8*(N%16!=0))//8<=2: continue
            return N,C,columns

# 2. Lattice and its quadratic residue space

def odd(i,c):
    return tuple((-3 if j==i else 1)*(-1 if c>>j&1 else 1) for j in range(24))

def bits(c): return [j for j in range(24) if c>>j&1]

def dot(a,b): return sum(x*y for x,y in zip(a,b))

def gf_basis(vs):
    piv={}
    for v in vs:
        while v:
            i=v.bit_length()-1
            if i in piv: v^=piv[i]
            else: piv[i]=v; break
    return list(piv.values())

def shell(N,C):
    O={odd(i,c) for i in range(N) for c in C}
    E2=set(); E8=set()
    d=min(c.bit_count() for c in C if c)
    for i,j in combinations(range(N),2):
        for a,b in product((-4,4),repeat=2):
            w=[0]*N;w[i]=a;w[j]=b;E2.add(tuple(w))
    for c in C:
        if c.bit_count()!=d:continue
        J=bits(c)
        for signs in product((-2,2),repeat=d):
            if sum(signs)%8:continue
            w=[0]*N
            for i,x in zip(J,signs):w[i]=x
            E8.add(tuple(w))
    return O|E2|E8

def construct(C):
    gs=[tuple(4 if j==i else -4 if j==23 else 0 for j in range(24)) for i in range(23)]
    gs.append(tuple(8 if j==23 else 0 for j in range(24)))
    gs.extend(tuple(2*((c>>i)&1) for i in range(24)) for c in gf_basis(C))
    gs.append(odd(0,0))
    H=hermite_normal_form(Matrix(gs).T)
    basis=[tuple(map(int,H[:,i])) for i in range(24)]
    G=[[dot(a,b)//8 for b in basis] for a in basis]
    def q(x):
        ii=bits(x)
        return (sum(G[i][i]//2 for i in ii)+sum(G[i][j] for i,j in combinations(ii,2)))%2
    def b(x,y):
        return sum(G[i][j] for i in bits(x) for j in bits(y))%2
    W=[1<<i for i in range(24)];pairs=[]
    while W:
        v=next(v for k in (1,2,3) for subset in combinations(W,k) if not q(v:=reduce(int.__xor__,subset)))
        w=next(w for w in W if b(v,w))
        if q(w):w^=v
        pairs.append((v,w))
        W=gf_basis(x^(v if b(x,w) else 0)^(w if b(x,v) else 0) for x in W)
    def coords(x):
        return sum(b(x,w)<<i for i,(v,w) in enumerate(pairs)),sum(b(x,v)<<i for i,(v,w) in enumerate(pairs))
    return H,coords

def mul(g,h):
    s,a,b=g; t,c,d=h
    return (s^t^((b&c).bit_count()%2),a^c,b^d)

def A(i,j):return (0,min(i,j),max(i,j))
def L(v):return (1,v)
def T(i,x):return (2,i,x)
def parity(x):return x.bit_count()&1
def canon(v):return max(tuple(v),tuple(-x for x in v))
def clean(d):return {k:v for k,v in d.items() if v}

class Algebra:
    def __init__(self):
        N,C,self.columns=discover()
        if N!=24: raise ValueError("frame/algebra formulas require the 24-coordinate branch")
        self.C=C
        H,coords=construct(C)
        I=H.inv(); self.den=lcm(*(int(x.q) for x in I))
        self.inv=np.array(I*self.den,dtype=np.int64);self.H=np.array(H,dtype=np.int64)
        self.cols=[]
        # Original greedy coordinate construction has a zero phase graph.
        # Swap X and Z labels to put all coordinate-frame lines in the Z subspace.
        for i in range(N):
            a,b=coords(1<<i);self.cols.append(b|(a<<12))
        arr=np.array(sorted(v for v in shell(N,C) if v==canon(v)),dtype=np.int64)
        binary=(arr@self.inv.T//self.den)%2
        labels=np.zeros(len(arr),dtype=np.int64)
        for i,c in enumerate(self.cols):labels^=binary[:,i]*c
        self.shell={int(k):tuple(map(int,v)) for k,v in zip(labels,arr)}
        if any((p&MASK) for p,v in self.shell.items() if max(map(abs,v))==4):
            raise ValueError("nonzero frame phase requires general adaptation")
        self.byshift=defaultdict(list)
        for p in self.shell:self.byshift[p&MASK].append(p)
        self.keys=[A(i,j) for i,j in combinations_with_replacement(range(N),2)]+[L(p) for p in self.shell]+[T(i,x) for i in range(N) for x in range(1<<12)]
    def label(self,v):
        vals=self.inv@np.asarray(v,dtype=np.int64)
        return reduce(int.__xor__,(c for j,c in enumerate(self.cols) if (vals[j]//self.den)%2),0)

# 3. Find code permutations by incidence refinement and stabilizer orbits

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
    def __init__(self,C,basis,n):
        self.n=n;self.bs=basis;self.piv=gf_pivots(basis)
        d=min(v.bit_count() for v in C if v)
        blocks=sorted(v for v in C if v.bit_count()==d)
        self.inc=[sum((v>>i&1)<<j for j,v in enumerate(blocks)) for i in range(n)]
        self.all=(1<<len(blocks))-1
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
    forced=[];groups=[(C.all,C.all)];order=1;witnesses=[]
    while len(forced)<C.n:
        aa,_=signatures(C,C,groups,forced)
        single=[v[0] for v in aa.values() if len(v)==1]
        if single:
            for i in sorted(single):
                forced.append((i,i));groups=split(C,C,groups,i,i)
            continue
        s=min(aa,key=lambda t:(len(aa[t]),aa[t][0]));i=aa[s][0]
        size=1
        for j in aa[s][1:]:
            p,_=iso(C,C,forced+[(i,j)])
            if p is not None:
                size+=1;witnesses.append(p)
        order*=size
        forced.append((i,i));groups=split(C,C,groups,i,i)
    return order,witnesses

def permutation_pair(C):
    order,candidates=automorphisms(C)
    Random(2026).shuffle(candidates)
    for p in candidates:
        for q in candidates:
            if PermutationGroup([Permutation(p),Permutation(q)]).order()==order:
                return order,p,q
    raise ValueError("need more than two permutation generators")

# 4. Lattice symmetries and their Clifford lifts

def sextet(C):
    # Choose the first tetrad, and find all tetrads whose union with it is an octad.
    t=15
    T=[t]+[c^t for c in C if c.bit_count()==8 and c&t==t]
    T=sorted(T)
    return [bits(t) for t in T]

def transform(v,T,flip=0,order=0):
    # Sign change on one tetrad plus a blockwise reflection H=J/2-I.
    w=list(v)
    if order==0:
        for i in T[flip]: w[i]=-w[i]
    for t in T:
        s=sum(w[i] for i in t)
        for i in t: w[i]=s//2-w[i]
    if order==1:
        for i in T[flip]: w[i]=-w[i]
    return tuple(w)

def xor_map(cols,x):
    y=0
    while x:
        t=x&-x; y^=cols[t.bit_length()-1];x^=t
    return y

def inverse(cols):
    p={}
    for i,v in enumerate(cols):
        w=1<<i
        while v:
            j=v.bit_length()-1
            if j not in p:p[j]=(v,w);break
            z,t=p[j];v^=z;w^=t
    ans=[]
    for i in range(24):
        v=1<<i;w=0
        while v:
            z,t=p[v.bit_length()-1];v^=z;w^=t
        ans.append(w)
    return ans

def lift(gens,g):
    s,a,b=g;v=(s,0,0);m=a|(b<<12)
    while m:
        bit=m&-m;v=mul(v,gens[bit.bit_length()-1]);m^=bit
    return v

idx=np.arange(4096,dtype=np.int64)
par=np.array([1-2*parity(i) for i in range(4096)],dtype=np.int8)
signs=par[idx[:,None]&idx[None,:]]

def onvec(g,v):
    s,a,b=g
    return (signs[b]*v)[idx^a]*(-1 if s else 1)

def descriptor(B,fn,name):
    hcols=[B.label(fn(tuple(map(int,B.H[:,i])))) for i in range(24)]
    J=[xor_map(hcols,x) for x in inverse(B.cols)]
    gens=[(0,v&MASK,v>>12) for v in J]
    for x in range(4096):
        v=np.zeros(4096,dtype=np.int64);v[x]=1
        for g in gens[12:]:
            v+=onvec(g,v)
            if not np.any(v):break
        if np.any(v):break
    v//=np.gcd.reduce(np.abs(v));norm=int(v@v)
    M=[list(fn(tuple(2*int(j==i) for j in range(24)))) for i in range(24)]
    return dict(name=name,twice_matrix_columns=M,residue_images=J,pauli_images=gens,ground_norm=norm,ground_support=[(int(i),int(v[i])) for i in np.flatnonzero(v)])

def descriptors(B):
    order,p,q=permutation_pair(Code(B.C,gf_basis(B.C),24))
    o=min(c for c in B.C if c.bit_count()==8)
    tetrads=sextet(B.C)
    def pf(g):
        inv=[g.index(i) for i in range(24)]
        return lambda v:tuple(v[j] for j in inv)
    funcs=[('cycle',pf(p)),('permutation',pf(q)),('octad sign',lambda v:tuple((-1 if o>>i&1 else 1)*x for i,x in enumerate(v))),('sextet',lambda v:transform(v,tetrads))]
    return dict(coordinate_order=order,coordinate_permutations=[p,q],sign_octad=o,sextet=tetrads,
        lifts=[descriptor(B,f,name) for name,f in funcs],pauli_seed=1)

# 5. Frame exchange and six sparse rational group actions

class Triality:
    def __init__(self,B,i=0):
        self.B=B;self.special=i
        self.frame={}
        self.odd={}
        for p,v in B.shell.items():
            a=p&MASK
            if a==0:
                j,k=[j for j,x in enumerate(v) if x]
                self.frame[j,k,1 if v[j]*v[k]>0 else -1]=p
            elif a&1:
                j=next(j for j,x in enumerate(v) if abs(x)==3)
                self.odd[a,j]=p
        self.even_codes={}
        for x in range(0,4096,2):
            c=sum(1<<j for j in range(24) if j!=i and ((self.frame[min(i,j),max(i,j),-1]>>12)&x).bit_count()%2)
            self.even_codes[x]=c
    def sparse(self,k):
        """Return 8 times image, using only geometry and residue labels."""
        B=self.B;i=self.special
        if k[0]==0:
            j,l=k[1:]
            if j==l:return {k:8}
            return {L(self.frame[j,l,-1]):4,L(self.frame[j,l,1]):-4}
        if k[0]==1:
            p=k[1];x=p&MASK;v=B.shell[p]
            if x==0:
                j,l=[j for j,y in enumerate(v) if y]
                return {A(j,l):-8 if v[j]*v[l]>0 else 8,L(self.frame[j,l,-1]):4,L(self.frame[j,l,1]):4}
            if x&1:
                j=next(j for j,y in enumerate(v) if abs(y)==3)
                return {T(j,x):8*(-1 if j==i or v[i]*v[j]<0 else 1)}
            # All sign patterns on the same octad modulo global negation.
            return {L(q):(-1 if ((i in [j for j,a in enumerate(v) if a])+sum(a*b<0 for a,b in zip(v,B.shell[q]))//2)%2 else 1) for q in B.byshift[x]}
        j,x=k[1:]
        if x&1:
            p=self.odd[x,j];v=B.shell[p]
            return {L(p):8*(-1 if j==i or v[i]*v[j]<0 else 1)}
        c=self.even_codes[x]
        return {k:8*(-1 if ((c.bit_count()//4)+(c>>j&1))%2 else 1)}

class Six:
    def __init__(self,B=None):
        self.B=Algebra() if B is None else B
        self.D=descriptors(self.B)
        self.S=Triality(self.B)
        self.v=[];self.norm=[]
        for d in self.D['lifts']:
            v=np.zeros(4096,dtype=np.int64)
            for i,c in d['ground_support']:v[i]=c
            self.v.append(v);s=isqrt(d['ground_norm'])
            if s*s!=d['ground_norm']:raise ValueError("non-rational spin normalization")
            self.norm.append(s)
    def image(self,g,k):
        if g==5:return {u:Q(c,8) for u,c in self.S.sparse(k).items()}
        if g==4:
            p=self.D['pauli_seed'];a,b=p&MASK,p>>12
            if k[0]==0:return {k:Q(1)}
            if k[0]==1:
                u=k[1];return {k:Q(-1 if parity(((u&MASK)&b) ^ ((u>>12)&a)) else 1)}
            j,x=k[1:];return {T(j,x^a):Q(-1 if parity(b&x) else 1)}
        d=self.D['lifts'][g];M=d['twice_matrix_columns'];P=d['pauli_images']
        if k[0]==0:
            i,j=k[1:];u=M[i];v=M[j];out={}
            for a in range(24):
                for b in range(a,24):
                    c=u[a]*v[b]+v[a]*u[b];den=8 if a==b else 4
                    if c:out[A(a,b)]=Q(c,den)
            return out
        if k[0]==1:
            p=k[1];s,a,b=lift(P,(0,p&MASK,p>>12));return {L(a|(b<<12)):Q(-1 if s else 1)}
        j,x=k[1:];spin=onvec(lift(P,(0,x,0)),self.v[g]);out={}
        for i,c in enumerate(M[j]):
            if c:
                for y in np.flatnonzero(spin):out[T(i,int(y))]=Q(c*int(spin[y]),2*self.norm[g])
        return out
    def apply(self,g,v):
        R=defaultdict(Q)
        for k,c in v.items():
            for u,b in self.image(g,k).items():R[u]+=c*b
        return clean(R)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    S=Six()
    if args.output:
        args.output.write_text(json.dumps(S.D,indent=2)+'\n')
    print("code words",len(S.B.C),"shortest lines",len(S.B.shell),"dimension",len(S.B.keys))
    print("coordinate permutation group order",S.D['coordinate_order'],"six generators constructed")
