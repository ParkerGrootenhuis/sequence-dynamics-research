"""Exact finite checks for arbitrary-length compatible-prefix corridor closure.
Uses direct integer encoding for evolution, original reference cuts, and exact
signal phase arithmetic. See NEXT_CORRIDOR_SIGNAL_START_HERE.md for induction.
"""
from verify_unbounded_reset import safe_set, pair, H, T, tup, inert, D
from verify_continuation import norm, advance
from verify_nested_anchor import independent
from grammar_reference import split as reference_split
from itertools import groupby, product
from functools import lru_cache
from collections import Counter
import json,networkx as nx

def load(name):return json.load(open(D/name))
def f(r):return 1+abs(r[0]-r[1])
def value(s):return (s[0] or s[1])[0]
def direct(s):
    r,e,w,sig=s;z=value(sig);a=[]
    for i,(v,k) in enumerate(r):
        y=f((v,k))
        if i or e or y==v:a.append(y)
        a.append(v)
    if z and z!=w:a.append(z)
    rr=tuple((v,len(list(g))) for v,g in groupby(a))
    return rr,e,w,advance(sig)

def normalize_compatible(sig):
    """Return (even length of maximal (X,2)* prefix, exact normalized tail).
    Tail None means compatible forever. Phase repeat makes this exact even
    when the input has an odd cycle or a preperiod extending to a pair edge.
    """
    seen=set();i=0
    while sig not in seen:
        seen.add(sig);s=advance(sig)
        if value(sig) not in (1,2) or value(s)!=2:return i,norm(*sig)
        sig=advance(s);i+=2
    return None,None

@lru_cache(None)
def cell(r,w,sig):
    s=(r,False,w,sig);seen={};out=[];em=[];M=0
    while s not in seen:
        assert len(seen)<1000 and len(s[0])<=100,('unclosed',r,w,sig)
        seen[s]=len(out);M=max(M,len(s[0]));out.append(f(s[0][0]))
        s,*other=reference_split(direct(s));em.extend(other)
    a=seen[s]
    return norm(tuple(out[:a]),tuple(out[a:])),tuple(em),M,len(out),len(out)-a

@lru_cache(None)
def transfer(b,sig):
    """Transfer full signal through a good pair, keeping the exact prefix."""
    n,tail=normalize_compatible(sig);assert tail is not None
    r=pair(b);out=[]
    for i in range(n):
        out.append(f(r[0]));r,_,_,sig=direct((r,False,1,sig))
    assert r in (pair(0),pair(1)) and norm(*sig)==tail
    v,em,M,t,P=cell(r,1,tail)
    return norm(tuple(out)+v[0],v[1]),em

def main():
    safe,_=safe_set();safe.update(tup(load('inner_emission_closure.json')['states']))
    X=load('corridor_signal_catalogue.json');Y=tup(X['signals']);Yset=set(Y)
    assert len(Y)==len(Yset)==74
    assert all(normalize_compatible(s)==(0,s) for s in Y)
    # Exact compatible pair transfer for arbitrary prefix duration.
    for b,z in product((0,1),(1,2)):
        s=(pair(b),False,1,((z,),(2,)));assert f(s[0][0]) in (1,2)
        s=direct(s);assert len(s[0])==2 and f(s[0][0])==2
        s=direct(s);assert s[0]==pair(b^(z==1))
    print('PASS all four compatible pair transitions preserve two runs and compatible output',flush=True)
    # Independently check finite suffix driver construction.
    S=tup(load('bounded_events_128.json')['states']);q=H(S[0])
    for _ in range(93):q=T(q)
    r=q[-48:];seen=set();drivers=set();suffix_em=set();suffix_other=set();max_suffix_cell=0
    while r not in seen:
        seen.add(r);a=r;out=[]
        for m in 'CDB':
            out.append(f(a[0]));a,e=independent(a,m);assert not e and len(a)==48
        out.append(f(a[0]));a,e=independent(a,'F');assert e and len(e[0][0])==8 and e[0][2]==1
        suffix_other.update(e[1:])
        p,w,s=e[0][0],e[0][2],e[0][3]
        sig,em,M,t,P=cell(p,w,s);max_suffix_cell=max(max_suffix_cell,M)
        drivers.add(norm(tuple(out)+sig[0],sig[1]));suffix_em.update(em)
        r,e=independent(r,'C');assert not e
        r,e=independent(r,'E');assert not e
    Z=load('corridor_suffix_drivers.json');assert len(seen)==len(drivers)==32 and drivers==set(tup(Z['signals']))
    assert all(s in safe or inert(s) for s in suffix_em|suffix_other)
    assert len(suffix_other)==86
    assert all(normalize_compatible(s)[1] in Yset for s in drivers)
    print('PASS all 32 fixed suffix phases: exact drivers through first H cut; suffix left-piece emissions safe; max tracked suffix-cell runs',max_suffix_cell,'other safe suffix emissions',len(suffix_other),flush=True)
    # Check seeds and every row of the normalized transfer graph.
    A=tup(load('unbounded_reset_result.json')['unknown_H_emissions'])
    seeds={normalize_compatible(s[3])[1] for s in A}|{normalize_compatible(s)[1] for s in drivers}
    assert len(seeds)==X['seeds']==52 and seeds<=Yset
    E=set();edges=[];maxM=maxt=maxP=0;hist=Counter()
    for sig in Y:
        for b in (0,1):
            out,em,M,t,P=cell(pair(b),1,sig);n,o=normalize_compatible(out)
            assert o in Yset
            edges.append((Y.index(sig),b,Y.index(o),n));E.update(em);maxM=max(maxM,M);maxt=max(maxt,t);maxP=max(maxP,P);hist[len(out[1])]+=1
    assert len(edges)==148 and maxM==X['max_cell_runs']==15 and maxt==X['max_cell_time']==122
    unknown={s for s in E if s not in safe and not inert(s)}
    assert unknown==set(tup(X['unknown'])) and len(unknown)==19
    print('PASS',len(Y),'normalized signals,',len(edges),'transfers,',len(E),'distinct emitted states,',len(unknown),'new roots; max tracked runs',maxM,'max steps to repeat',maxt,'max cycle length',maxP,'output periods',dict(hist),flush=True)
    # Independently check the descendants of every new emitted state.
    G=load('corridor_signal_dag.json');U=tup(G['states']);rows=G['rows'];ids={s:i for i,s in enumerate(U)}
    assert len(U)==len(ids)==len(rows)==78
    assert all(s not in safe and not inert(s) for s in U)
    def idx(s):return -1 if s in safe or inert(s) else ids[s]
    assert [idx(s) for s in tup(X['unknown'])]==G['roots']
    for i,s in enumerate(U):assert [idx(s) for s in reference_split(direct(s))]==rows[i]
    g=nx.DiGraph();g.add_nodes_from(range(len(U)));g.add_edges_from((i,j) for i,row in enumerate(rows) for j in row if j>=0)
    assert nx.is_directed_acyclic_graph(g)
    depth={-1:0};exits={-1:1}
    for i in reversed(list(nx.topological_sort(g))):depth[i]=1+max(depth[j] for j in rows[i]);exits[i]=sum(exits[j] for j in rows[i])
    safe.update(U);assert all(s in safe or inert(s) for s in E)
    print('PASS',len(U),'new DAG states, max depth',max(depth.values()),'max terminal multiplicity',max(exits.values()),'all transfer emissions safe',flush=True)
    # Exact finite reduction of archived long H-emission roots to short prefixes.
    prefixes=[];n_pairs=0
    for r,e,w,sig in A:
        assert not e and w==1
        while len(r)>=2 and r[-2:] in (pair(0),pair(1)):
            b=2-r[-2][1];sig,em=transfer(b,sig);assert all(s in safe or inert(s) for s in em);assert normalize_compatible(sig)[1] in Yset
            r=r[:-2];n_pairs+=1
        if r:prefixes.append((r,False,1,sig))
    unresolved={s for s in prefixes if s not in safe and not inert(s)}
    print('PASS archived reduction:',len(A),'roots,',n_pairs,'good-pair transfers;',len(set(prefixes)),'distinct remaining prefixes, max runs',max(len(s[0]) for s in prefixes),'max driver preperiod',max(len(s[3][0]) for s in prefixes),';',len(unresolved),'prefixes not in known safe set',flush=True)
    json.dump({'prefixes':prefixes,'unknown_prefixes':sorted(unresolved),'transfers':edges,'archived_pairs':n_pairs},open(D/'corridor_signal_verified.json','w'))
    print('All compatible-prefix corridor descendants bounded uniformly at rho per initial pair. General non-corridor prefix bound remains open.',flush=True)
if __name__=='__main__':main()
