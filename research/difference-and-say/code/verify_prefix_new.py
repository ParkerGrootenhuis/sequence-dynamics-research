from verify_corridor_signal_closure import *
from verify_continuation import split as independent_split, step as anchored_step
from collections import Counter
import time
@lru_cache(None)
def altcell(r,w,sig):
    s=(r,False,w,sig);seen={};out=[];em=[];M=0
    while s not in seen:
        assert len(seen)<1000 and len(s[0])<=100
        seen[s]=len(out);M=max(M,len(s[0]));out.append(f(s[0][0]))
        s,*other=independent_split(s);em.extend(other)
    a=seen[s]
    return norm(tuple(out[:a]),tuple(out[a:])),tuple(em),M,len(out),len(out)-a

def dag_check(filename,E,safe):
    data=load(filename);U=tup(data['states']);rows=data['rows'];ids={s:i for i,s in enumerate(U)}
    assert len(U)==len(ids)==len(rows)
    assert all(s not in safe and not inert(s) for s in U)
    def idx(s):return -1 if s in safe or inert(s) else ids[s]
    assert [idx(s) for s in E]==data['roots']
    ns=0
    for i,s in enumerate(U):
        child=direct(s)
        c=[child] if len(rows[i])==1 else reference_split(child)
        assert [idx(a) for a in c]==rows[i],i
        ns+=len(rows[i])>1
    g=nx.DiGraph();g.add_nodes_from(range(len(U)));g.add_edges_from((i,j) for i,row in enumerate(rows) for j in row if j>=0)
    assert nx.is_directed_acyclic_graph(g)
    d={-1:0};b={-1:1}
    for i in reversed(list(nx.topological_sort(g))):d[i]=1+max(d[j] for j in rows[i]);b[i]=sum(b[j] for j in rows[i])
    print('PASS',filename,len(U),'states,',ns,'split rows; DAG depth',max(d.values()),'max terminal multiplicity',max(b.values()),flush=True)
    safe.update(U);assert all(s in safe or inert(s) for s in E)

def main():
    safe,_=safe_set();safe.update(tup(load('inner_emission_closure.json')['states']));safe.update(tup(load('corridor_signal_dag.json')['states']))
    P=tup(load('corridor_signal_verified.json')['unknown_prefixes']);X=load('prefix_cell_explore.json');assert not X['failed'];data=tup(X['data']);assert len(data)==len(P)==139
    E=set();n=0;M=0;Tmax=0;periods=Counter()
    for i,((r,edge,w,sig),(j,rows)) in enumerate(zip(P,data)):
        assert i==j and not edge and len(r)==len(rows)
        for (v,k),row in zip(reversed(r),rows):
            assert row[:4]==(v,k,w,sig)
            o,e,m,t,p=altcell(((v,k),),w,sig);assert (o,m,t,p)==row[4:]
            E.update(e);n+=1;M=max(M,m);Tmax=max(Tmax,t);periods[len(o[1])]+=1
            sig=o;w=v
        if i%25==24:print('verified archived prefixes',i+1,flush=True)
    assert E==set(tup(X['emissions']));assert set(tup(X['unknown']))=={a for a in E if a not in safe and not inert(a)}
    print('PASS all',len(P),'archived prefixes;',n,'physical cells, max tracked runs',M,'max repeat time',Tmax,'output periods',dict(periods),'emissions',len(E),'unknown',len(X['unknown']),flush=True)
    dag_check('prefix_cell_dag.json',sorted(E),safe)
    Y=tup(load('corridor_signal_catalogue.json')['signals']);Z=load('three_tail_explore.json');A=tup(Z['prefixes']);assert len(A)==9 and not Z['fail']
    # Direct integer encoding check: nine short words with a single original 3.
    # T-compatible prefixes preserve one of these nine plus good pairs.
    add=0;edges=[];outpairs=set()
    for i,r in enumerate(A):
        assert r[0][0]==3 and sum(v==3 for v,k in r)==1
        for z in (1,2):
            s=(r,False,1,((z,2),(2,)));o=(f(r[0]),);s=direct(s);o+=(f(s[0][0]),);s=direct(s);p=s[0];g=[]
            while len(p)>=2 and p[-2:] in (pair(0),pair(1)):g.insert(0,2-p[-2][1]);p=p[:-2]
            assert p in A;add=max(add,len(g));edges.append((i,z,A.index(p),g,o));outpairs.add(o)
    assert add==1
    print('PASS nine-state one-3 compatible-prefix invariant,',len(edges),'edges, at most one new good pair per two generations; output pairs',sorted(outpairs),flush=True)
    E=set();O=set();M=0;Tmax=0;periods=Counter()
    for i,j,out,m,t,p in tup(Z['rows']):
        o,e,mm,tt,pp=altcell(A[i],1,Y[j]);assert (o,mm,tt,pp)==(out,m,t,p)
        E.update(e);O.add(o);M=max(M,m);Tmax=max(Tmax,t);periods[len(o[1])]+=1
    assert len(Z['rows'])==len(A)*len(Y)==666 and E==set(tup(Z['emissions']))
    print('PASS all',len(Z['rows']),'normalized-tail one-3 cells, max tracked runs',M,'max repeat time',Tmax,'output periods',dict(periods),'distinct output signals',len(O),'emissions',len(E),flush=True)
    dag_check('three_tail_dag.json',sorted(E),safe)
    # Singleton 2 under any compatible prefix remains one binary run.
    for k in (1,2,3):
        for z in (1,2):
            s=(((2,k),),False,1,((z,2),(2,)));s=direct(s);assert len(s[0])==1;s=direct(s);assert len(s[0])==1 and s[0][0][0]==2
    E=set();M=0;Tmax=0
    for sig in Y:
        for k in (1,2,3):
            o,e,m,t,p=altcell(((2,k),),1,sig);E.update(e);M=max(M,m);Tmax=max(Tmax,t)
    assert all(s in safe or inert(s) for s in E)
    print('PASS 222 singleton-2 tail cases; all emissions safe, max tracked runs',M,'max repeat time',Tmax,flush=True)
    print('All archived prefixes safe. Arbitrary compatible-prefix one-3 cells and singleton-2 cells safe uniformly at rho by induction in notes.',flush=True)
    json.dump({'one3_edges':edges,'archive_cells':n,'one3_states':A,'tail_cases':666},open(D/'prefix_new_verified.json','w'))
if __name__=='__main__':main()
