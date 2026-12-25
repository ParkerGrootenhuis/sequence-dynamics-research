"""Verify a rank-minimal 24-vector seed for norm-selected Leech differences.
Candidate chosen by determinant-filtered trial search. No table data used.
This is a derivation certificate rather than an exhaustive closure-round search.
"""
import random,json
from collections import Counter
from itertools import combinations,product
import numpy as np
from lattice_rewrite import build, odd, bits, diff, norm
from seed_search import independent_octads
from sympy import Matrix

def candidate(octads):
    rng=random.Random(20261217)
    for trial in range(10000):
        coords=rng.sample(range(24),12)
        pos=[rng.choice(range(24)) for b in octads]
        seeds=[odd(i,0) for i in coords]+[odd(i,b) for b,i in zip(octads,pos)]
        # Floating determinant is only a proposal filter; exact determinant is authoritative.
        if round(abs(np.linalg.det(np.array(seeds,dtype=float)))/2**36)!=1:continue
        if abs(int(Matrix(seeds).det()))==2**36:
            print('first determinant-one candidate at trial',trial,flush=True)
            return seeds,coords,pos
    raise AssertionError('no candidate')

def pack(a):return np.asarray(a,dtype=np.int8).tobytes()
def unpack(a):return tuple(map(int,np.frombuffer(a,dtype=np.int8)))

def structured_target(keys, octads):
    """Find a sign-conjugate 37-seed using the same independent octads,
    any distinguished indices, and any complete odd codeword family.
    Return actual target and its symbolic description.
    """
    mask=(1<<24)-1;pop={}
    for k in keys:
        if not k[0]&1:continue
        # encoded signed bytes; only abs3 coordinate has value 3 or 253
        i=next(j for j,b in enumerate(k) if b in (3,253))
        c=(sum((b>=128)<<j for j,b in enumerate(k)))^(1<<i)
        pop[c]=pop.get(c,0)|(1<<i)
    for c,m in sorted(pop.items()):
        if m!=mask:continue
        pos=[]
        for b in octads:
            choices=pop.get(c^b,0)&(mask^b)
            if not choices:break
            pos.append((choices&-choices).bit_length()-1)
        if len(pos)!=12:continue
        for b in octads:
            inside=pop.get(c^b,0)&b
            if inside:
                j=(inside&-inside).bit_length()-1
                target={pack(odd(i,c)) for i in range(24)}
                target|={pack(odd(i,c^a)) for a,i in zip(octads,pos)}
                target.add(pack(odd(j,c^b)))
                assert len(target)==37
                return target,{'codeword':c,'octads':octads,'outside_indices':pos,'inside_octad':b,'inside_index':j}
    return None

def save_certificate(keys,seen,parents,seeds,target,description):
    needed=set(target)
    todo=list(target)
    while todo:
        k=todo.pop()
        for p in parents.get(k,()):
            if p not in needed:needed.add(p);todo.append(p)
    ordered=[pack(v) for v in seeds]+[k for k in keys[len(seeds):] if k in needed]
    idx={k:i for i,k in enumerate(ordered)}
    steps=[[idx[p] for p in parents[k]] for k in ordered[len(seeds):]]
    cert={'seed':[list(v) for v in seeds],'target_description':description,
          'steps':steps,'target_indices':[idx[k] for k in sorted(target)]}
    assert len(idx)==len(ordered)
    with open('seed24_certificate.json','w') as f:json.dump(cert,f,separators=(',',':'))
    print('compact certificate steps',len(steps),'target depth',max(seen[t] for t in target),flush=True)

def find_target(seeds, target, C, V):
    keys=[pack(v) for v in seeds];seen={v:0 for v in keys}
    target={pack(v) for v in target}
    shell={pack(v) for v in V}
    assert len(keys)==24 and set(keys)<=shell
    # Keep one witness per generated vector, verify every witness.
    count=0;start=0;round_no=0;parents={};description=None
    octads=independent_octads()
    def record(v,u,w):
        nonlocal count
        if v in seen:return False
        assert u in seen and w in seen and v in shell
        assert diff(unpack(u),unpack(w))==unpack(v) and norm(unpack(v))==32
        seen[v]=1+max(seen[u],seen[w]);keys.append(v);parents[v]=(u,w);count+=1
        return True
    while not target.issubset(seen):
        found=structured_target(keys,octads)
        if found:
            target,description=found
            print('alternative sign-conjugate 37-seed found after wave',round_no,'points',len(keys),flush=True)
            break
        # First, try to derive each still-missing target directly from known pairs.
        n0=len(keys); ar=np.frombuffer(b''.join(keys),dtype=np.int8).reshape(-1,24).astype(np.int16)
        for t in sorted(target-set(seen)):
            q=np.frombuffer(t,dtype=np.int8).astype(np.int16)
            # ||u-t||^2=32 iff u.t=16; only inspect eligible candidates.
            for i in np.flatnonzero(ar@q==16):
                v=(ar[i]-q).astype(np.int8).tobytes()
                if v in seen:
                    record(t,keys[int(i)],v);break
        # Meet-in-the-middle targeted two-step derivations: t=(u-w)-v,
        # where all three parents are already known and u-w is a shell point.
        if len(keys)>=2500:
            ar=np.frombuffer(b''.join(keys),dtype=np.int8).reshape(-1,24).astype(np.int16)
            for t in sorted(target-set(seen)):
                q=np.frombuffer(t,dtype=np.int8).astype(np.int16)
                done=False
                for j in np.flatnonzero(ar@q==-16)[:256]:
                    m=q+ar[j]
                    mid=m.astype(np.int8).tobytes()
                    for i in np.flatnonzero(ar@m==16):
                        w=(ar[i]-m).astype(np.int8).tobytes()
                        if w in seen:
                            record(mid,keys[int(i)],w)
                            record(t,mid,keys[int(j)])
                            done=True;break
                    if done:break
        print('round',round_no,'generated',len(keys),'targets',len(target&set(seen)),flush=True)
        if target.issubset(seen):break
        # Expand using new vs old pairs in the snapshot. Stop each wave once
        # enough points are available for a new targeted check.
        n=len(keys);assert start<n,'closure stalled';arr=np.frombuffer(b''.join(keys),dtype=np.int8).reshape(-1,24).astype(np.int16)
        before=n
        for lo in range(start,n,64):
            i,j=np.where(arr[lo:min(n,lo+64)]@arr.T==16);i+=lo
            good=j<i # each unordered pair once, both differences generated
            i,j=i[good],j[good]
            vals=(arr[i]-arr[j]).astype(np.int8)
            for a,b,v in zip(i,j,vals):
                u,w=keys[int(a)],keys[int(b)];v=v.tobytes()
                record(v,u,w)
                # also generate negative: exactly the reverse difference
                record((-np.frombuffer(v,dtype=np.int8)).tobytes(),w,u)
            # If already many known, one chunk is enough to try target retrieval.
            if len(keys)>=20000 and len(keys)-before>=2000:break
        # If chunk loop was cut short, retain the first unprocessed row.
        start=min(n,lo+64)
        if start==n and len(keys)==before:raise AssertionError('stabilized short of targets')
        round_no+=1
        assert len(keys)<=len(V)
    assert target.issubset(seen)
    if description is None:
        found=structured_target(keys,octads);assert found is not None
        target,description=found
    d=max(seen[t] for t in target)
    save_certificate(keys,seen,parents,seeds,target,description)
    print('verified target seed of size',len(target),'derived in at most',d,'rounds; distinct certified points',len(keys),'difference derivations',count,flush=True)
    # By the already proved 37-seed theorem, closure contains the full shell.
    print('entire Leech shell certified by depth',d+22,'or earlier; upper bound only',flush=True)
    return seen

def main():
    C,V,*_=build();octads=independent_octads();seeds,coords,pos=candidate(octads)
    chosen={b:next(i for i in range(24) if not b>>i&1) for b in octads}
    target=set([odd(i,0) for i in range(24)]+[odd(i,b) for b,i in chosen.items()]+[odd(bits(octads[0])[0],octads[0])])
    assert len(target)==37
    assert len(set(seeds))==24 and all(v in V for v in seeds)
    print('zero-codeword indices',coords,'independent octad distinguished indices',pos,flush=True)
    print('independent octads',[hex(b) for b in octads],flush=True)
    det=abs(int(Matrix(seeds).det()));print('integer basis determinant',det,'expected',2**36,flush=True)
    assert det==2**36
    find_target(seeds,target,C,V)
    print('minimum exact: 24 via rank lower bound; all assertions passed',flush=True)
if __name__=='__main__':main()
