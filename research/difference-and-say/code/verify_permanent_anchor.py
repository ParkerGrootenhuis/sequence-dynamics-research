"""Finite, exact invariant proof for the permanent rightmost value-3 anchor.
Run from this directory with the previous graph in continuation/graph.json.
No numerical solver, finite-period assumption, or external dependencies.
"""
from collections import deque, Counter
from pathlib import Path
import json
D=Path(__file__).resolve().parent
# Deterministic symbolic signal automata: every infinite path is allowed.
L={
 'T':{2:'U'}, 'U':{1:'T',2:'T'},       # (2,X)*, (X,2)*
 'P':{1:'P1',2:'P2'}, 'P1':{1:'P'}, 'P2':{2:'P'}, # equal pairs
 '3U':{3:'U'}, '13U':{1:'3U'},
}
# (multiplicity of permanent 3, external anchor value, external language)
Q={'A':(1,1,'T'),'B':(1,1,'3U'),'C':(1,2,'P'),
   'D':(2,1,'13U'),'E':(2,2,'P2'),'F':(3,1,'U')}
# state, observed input -> (next state, new inert singleton value or 0)
TABLE={('A',2):('E',2),('B',3):('F',0),('C',1):('D',1),
       ('C',2):('E',0),('D',1):('B',0),('E',2):('C',0),
       ('F',1):('A',0),('F',2):('C',2)}
def f(v,k):return 1+abs(k-v)
def singleton_inclusion(v,w,inp,out):
    # For all infinite input signals, check the output language and no insertion.
    q=deque([(1,inp,out)]);seen=set(q)
    while q:
        k,a,b=q.popleft(); y=f(v,k)
        assert y in L[b], (v,w,k,a,b,y)
        for z,aa in L[a].items():
            assert z in (v,w), ('non-inert',v,w,z)
            kk=1+int(y==v)+int(z==v)
            nxt=(kk,aa,L[b][y])
            if nxt not in seen:seen.add(nxt);q.append(nxt)
    return len(seen)
def included(a,b):
    q=deque([(a,b)]);seen=set(q)
    while q:
        a,b=q.popleft()
        for z,aa in L[a].items():
            assert z in L[b]
            nxt=(aa,L[b][z])
            if nxt not in seen:seen.add(nxt);q.append(nxt)
    return len(seen)
def verify_table():
    assert set(TABLE)=={(q,z) for q,(k,w,a) in Q.items() for z in L[a]}
    for (q,z),(qq,v) in TABLE.items():
        k,w,a=Q[q];kk,ww,b=Q[qq];aa=L[a][z]
        assert kk==1+int(k==1)+int(z==3)
        assert v==(z if z not in (3,w) else 0)
        assert ww==(v or w)
        n=singleton_inclusion(v,w,aa,b) if v else included(aa,b)
        print(q,'input',z,'->',qq,'peel',v,'product states',n)
    # Every transition alternates emitted 3 with emitted 1 or 2.
    assert all((Q[q][0]==1)!=(Q[qq][0]==1) for (q,z),(qq,v) in TABLE.items())
    # No two consecutive variable outputs can equal 1.
    for (q,z),(qq,v) in TABLE.items():
        for zz in L[Q[qq][2]]:
            qqq,vv=TABLE[qq,zz]
            assert not(Q[q][0]==3 and Q[qqq][0]==3)
    # There is at most one value-2 peel in any four successive transitions.
    def peel_paths(q,n):
        if not n:return [0]
        return [int(v==2)+k for (qq,z),(r,v) in TABLE.items() if qq==q for k in peel_paths(r,n-1)]
    assert all(max(peel_paths(q,4))<=1 for q in Q)
    print('PASS: all eight symbolic transitions; alternating output and no consecutive variable 1s; at most one value-2 peel per four steps')
def member(p,c,a):
    assert c
    seen=set();t=0
    while True:
        pos=t if t<len(p) else len(p)+(t-len(p))%len(c)
        state=(pos,a)
        if state in seen:return True
        seen.add(state);z=p[pos] if pos<len(p) else c[pos-len(p)]
        if z not in L[a]:return False
        a=L[a][z];t+=1
def classify(s):
    r,e,w,(p,c)=s;assert not e and r[-1][0]==3
    k=r[-1][1]
    q=[q for q,(kk,ww,a) in Q.items() if (k,w)==(kk,ww) and member(p,c,a)]
    assert len(q)==1,q
    return q[0]
def verify_archive():
    G=json.load(open(D/'continuation/graph.json'));S=G['states'];R=G['rows']
    old=json.load(open(D/'active_frontier_extended.json'));new=json.load(open(D/'active_frontier_new.json'))
    path=old['path']+new['path']+[new['state_id']];assert path[0]==30026 and len(path)==1318
    counts=Counter();q=classify(S[path[0]]);print('initial generation 870 state',path[0],q)
    p,c=S[path[0]][3];assert not p and len(c)==256 and all(z==2 for z in c[1::2]);n=len(c)//2
    u=sum(int(z==1)<<i for i,z in enumerate(c[::2]));h=0
    while u:u^=(u>>1)|((u&1)<<(n-1));h+=1
    assert h==104
    print('PASS: initial pair-level finite-difference height',h)
    for i,j in zip(path,path[1:]):
        r,e,w,(p,c)=S[i];z=(p or c)[0];qq=classify(S[j]);assert TABLE[q,z][0]==qq
        counts[q,z,qq]+=1;q=qq
    print('PASS: archived path',len(path),'states, final generation 2187 state',path[-1],q,'transition counts',dict(counts))
def verify_corridor():
    from itertools import product
    def evolve(r):
        out=[]
        for (v,k),(w,l) in zip(r,r[1:]):
            a=f(v,k);b=f(w,l);out.append((v,1+int(a==v)+int(b==v)))
            if b not in (v,w):out.append((b,1))
        return tuple(out)
    def pair(b):return ((1,2-b),(2,2+b))
    # Three pairs suffice for exact interior updates with a guarded right edge.
    for a,b,c in product((0,1),repeat=3):
        r=pair(a)+pair(b)+pair(c)
        o=evolve(r);assert o[:4]==((1,2),(2,2+a-b),(1,2),(2,2+b-c))
        oo=evolve(o);assert oo[:4]==pair(a^b)+pair(b^c)
    print('PASS: exact two-generation XOR corridor law, all eight three-bit neighborhoods')
    # Check a complete pair at the right boundary: next value 1 with free/fixed
    # binary driver, or next value 3 with 3,2 driver. No insertions at either step.
    def full(r,w,z):
        out=[]
        for (v,k),(vv,l) in zip(r,r[1:]+((w,0),)):
            a=f(v,k);b=f(vv,l) if l else z
            out.append((v,1+int(a==v)+int(b==v)))
            if b not in (v,vv):out.append((b,1))
        return tuple(out)
    for b in (0,1):
        for w,z in ((1,1),(1,2),(3,3)):
            o=full(pair(b),w,z);assert len(o)==2
            oo=full(o,w,2);assert oo==pair(b^(z!=2))
    print('PASS: boundary-compatible binary corridor remains inert for all time')
if __name__=='__main__':
    verify_table();verify_archive();verify_corridor()
