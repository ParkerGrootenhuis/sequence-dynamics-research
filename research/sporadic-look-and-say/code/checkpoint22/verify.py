"""Verification only. Run after constructor.py; historical comparison is optional."""
import argparse,json
from pathlib import Path
from collections import Counter
from itertools import combinations
from random import Random
import numpy as np
from constructor import Six,A,L,T,Q,MASK,parity,canon,gf_basis,xor_map,mul,onvec,permute,bits,shell
from griess import product,inner

def verify(S):
    B,D=S.B,S.D
    assert Counter(c.bit_count() for c in B.C)=={0:1,8:759,12:2576,16:759,24:1}
    octads=[c for c in B.C if c.bit_count()==8]
    pentads=Counter(sum(1<<i for i in p) for c in octads for p in combinations(bits(c),5))
    assert len(pentads)==42504 and set(pentads.values())=={1}
    assert len(B.shell)==98280 and len(B.keys)==196884
    V=shell(24,B.C)
    assert len(V)==196560
    assert all(sum(x*x for x in v)==32 for v in V)
    assert set(B.shell.values())=={v for v in V if v==canon(v)}
    for p,v in B.shell.items():
        assert B.label(v)==p and not parity((p&MASK)&(p>>12))
        m=v[0]%2
        assert all(x%2==m for x in v) and sum(v)%8==4*m
        assert sum((((x-m)//2)%2)<<j for j,x in enumerate(v)) in B.C
    arr=np.array(list(B.shell.values()),dtype=np.int64)
    assert np.all((arr@B.inv.T)%B.den==0)
    assert len(set(B.keys))==196884
    print('code weights, all pentads, all shortest lines, residue labels and dimension checked',flush=True)
    assert D['coordinate_order']==244823040
    o=D['sign_octad'];orb={o};todo=[o]
    while todo:
        for p in D['coordinate_permutations']:
            w=permute(todo[-1],p)
            if w not in orb:orb.add(w);todo.insert(0,w)
        todo.pop()
    assert len(orb)==759 and len(gf_basis(orb))==12
    assert len(D['sextet'])==6 and len(set(sum(D['sextet'],[])))==24
    for a,b in combinations(D['sextet'],2):assert sum(1<<i for i in a+b) in B.C
    print('coordinate group, octad orbit and sextet checked',flush=True)
    for j,d in enumerate(D['lifts']):
        P=d['pauli_images'];M=np.array(d['twice_matrix_columns'],dtype=np.int64)
        assert np.array_equal(M@M.T,4*np.eye(24,dtype=np.int64))
        for i,g in enumerate(P):
            assert mul(g,g)==(0,0,0)
            for k,h in enumerate(P):
                gh,hg=mul(g,h),mul(h,g)
                assert gh[1:]==hg[1:] and (gh[0]^hg[0])==(abs(i-k)==12)
        assert all(np.array_equal(onvec(g,S.v[j]),S.v[j]) for g in P[12:])
        assert int(S.v[j]@S.v[j])==d['ground_norm']
        # Exhaustively check every shortest line is mapped correctly.
        trans=arr@M
        assert np.all(trans%2==0)
        for p,w in zip(B.shell,trans//2):
            assert B.shell[xor_map(d['residue_images'],p)]==canon(tuple(map(int,w)))
        print('lift',j,'all 98280 shortest lines, Pauli relations, spin normalization checked',flush=True)
    independent=[D['pauli_seed']]
    i=0
    while i<len(independent):
        for d in D['lifts']:
            y=xor_map(d['residue_images'],independent[i])
            if len(gf_basis(independent+[y]))>len(independent):independent.append(y)
        i+=1
    assert len(independent)==24 and any(parity(((u&MASK)&(v>>12))^((v&MASK)&(u>>12))) for u in independent for v in independent)
    # Whole frame exchange: every basis column, blockwise exact metric and involution checks.
    total=neg=0
    for x in range(4096):
        K=([A(j,k) for j in range(24) for k in range(j,24)] if x==0 else [])+[L(p) for p in sorted(B.byshift[x])]+[T(j,x) for j in range(24)]
        pos={k:j for j,k in enumerate(K)}
        M=np.zeros((len(K),len(K)),dtype=np.int64)
        for j,k in enumerate(K):
            for u,c in S.S.sparse(k).items():M[pos[u],j]=c
        assert np.array_equal(M@M,64*np.eye(len(K),dtype=np.int64))
        w=np.array([inner(B,{k:1},{k:1}) for k in K])
        assert np.array_equal(w[:,None]*M,M.T*w[None,:])
        total+=len(K);neg+=(8*len(K)-int(np.trace(M)))//16
    assert total==196884
    print('Pauli orbit rank 24; frame exchange all',total,'columns, involution and metric, negative rank',neg,flush=True)
    # Repeat prior checkpoint's exact rational product sample, rather than claiming a full proof.
    R=Random(2026);pools=[[k for k in B.keys if k[0]==i] for i in range(3)]
    count=0
    for g in range(6):
        U={A(i,i):1 for i in range(24)}
        assert S.apply(g,U)==U
        nonzero=0
        for a in range(3):
            for b in range(a,3):
                for trial in range(20):
                    k=R.choice(pools[a]);l=R.choice(pools[b])
                    if a==b==1 and trial<10:
                        v=B.shell[k[1]]
                        for _ in range(5000):
                            l=R.choice(pools[b])
                            if abs(sum(i*j for i,j in zip(v,B.shell[l[1]])))==16:break
                    x={k:Q(1)};y={l:Q(1)};u=S.apply(g,x);v=S.apply(g,y)
                    assert inner(B,x,x)==inner(B,u,u)
                    assert inner(B,x,y)==inner(B,u,v)
                    p=product(B,x,y)
                    assert S.apply(g,p)==product(B,u,v),(g,k,l)
                    count+=1;nonzero+=bool(p)
        print('generator',g,'120 exact rational product samples;',nonzero,'nonzero',flush=True)
    print('verified',count,'sample products, not exhaustive algebra preservation',flush=True)

def historical(S,root):
    # This part alone imports research history. Compare source-level exact data
    # and inherited reference implementation on all mixing columns and sampled products.
    import sys
    sys.path.insert(0,str(root/'checkpoint10'))
    from greedy_bridge import discover as old_discover,shell as old_shell,algebra,frame_adapt
    from apply_six import Six as OldSix
    from mixing import scaled_prod
    N,C=old_discover();data=old_shell(N,C)
    algebra.build=lambda:data
    B=algebra.Algebra();frame_adapt(B)
    old=OldSix(B,descriptor='six_generators_greedy.json')
    assert S.B.C==B.C and S.B.shell==B.shell and S.B.keys==B.keys
    for k,v in json.loads(json.dumps(S.D)).items():assert v==old.D[k],k
    for k in B.keys:assert S.S.sparse(k)==old.S.sparse(k)
    R=Random(42)
    for g in range(6):
        for k in R.sample(B.keys,300):
            assert S.image(g,k)==old.image(g,k),(g,k)
    for _ in range(500):
        k,l=R.sample(B.keys,2)
        assert product(S.B,{k:1},{l:1})==scaled_prod(B,k,l),(k,l)
    print('historical exact equality: code, complete labeled shell, all basis keys, all descriptor fields, all 196884 frame-exchange columns; 1800 action and 500 product spot checks',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--historical',type=Path);args=p.parse_args()
    S=Six()
    verify(S)
    if args.historical:historical(S,args.historical.resolve())
