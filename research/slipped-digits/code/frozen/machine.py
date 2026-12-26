"""python3 machine.py S : for which J is every row (endless both ways) without a new run for J steps frozen? And can a row become frozen?
Slip S as a machine that reads a row from right to left. State: digit of the last cell read and the counts of the last S+1 cells.
Reading a new cell (v,k) on the left gives the new cells: maybe an inserted (d,1), then (v,count)."""
import sys, itertools
from collections import defaultdict, deque
S=int(sys.argv[1]); D=(1,2,3); LET=[(v,k) for v in D for k in D]
STATES=[(v,ks) for v in D for ks in itertools.product(D,repeat=S+1)]          # ks[0]=count of the nearest cell
def read(q,cell):
    x,ks=q; v,k=cell
    if v==x: return None
    look=(k,)+ks; c=look[S]; d=look[S+1]; out=[]
    if d!=v and d!=x: out.append((d,1))
    out.append((v,1+(c==v)+(d==v))); return (v,look[:S+1]),out
# S=1: look=(k_i,k_{i+1},k_{i+2}); c=k_{i+1}, d=k_{i+2}
def trim(nodes,edges):
    """keep nodes that lie on a two-way infinite path"""
    nodes=set(nodes); out=defaultdict(list); inn=defaultdict(list)
    for a,l,b in edges: out[a].append((l,b)); inn[b].append(a)
    od={n:0 for n in nodes}; idg={n:0 for n in nodes}
    for a,l,b in edges: od[a]+=1; idg[b]+=1
    dead=deque(n for n in nodes if not od[n] or not idg[n]); gone=set(dead)
    while dead:
        n=dead.popleft()
        for l,b in out[n]:
            idg[b]-=1
            if not idg[b] and b not in gone: gone.add(b); dead.append(b)
        for a in inn[n]:
            od[a]-=1
            if not od[a] and a not in gone: gone.add(a); dead.append(a)
    keep=nodes-gone; return keep,[(a,l,b) for a,l,b in edges if a in keep and b in keep]
def merge(nodes,edges):
    """join states with the same future (Moore)"""
    cls={n:0 for n in nodes}; out=defaultdict(dict)
    for a,l,b in edges: out[a][l]=b
    while True:
        sig={n:(cls[n],tuple(sorted((l,cls[b]) for l,b in out[n].items()))) for n in nodes}; ids={}; new={n:ids.setdefault(sig[n],len(ids)) for n in nodes}
        if len(ids)==len(set(cls.values())): break
        cls=new
    return set(cls.values()),sorted({(cls[a],l,cls[b]) for a,l,b in edges})
def quiet():
    e=[]
    for q in STATES:
        for cell in LET:
            r=read(q,cell)
            if r and r[1]==[cell]: e.append((q,cell,r[0]))
    return merge(*trim(STATES,e))
def pull(nodes,edges):
    """rows whose next row is in the language"""
    nx={(a,l):b for a,l,b in edges}; e=[]; N=[(q,n) for q in STATES for n in nodes]
    for q,n in N:
        for cell in LET:
            r=read(q,cell)
            if not r: continue
            m=n
            for o in r[1]:
                m=nx.get((m,o))
                if m is None: break
            if m is not None: e.append(((q,n),cell,(r[0],m)))
    return merge(*trim(N,e))
def scc(nodes,edges):
    out=defaultdict(list)
    for a,l,b in edges: out[a].append(b)
    idx={};low={};st=[];on=set();res=[];c=[0]
    for s in nodes:
        if s in idx: continue
        work=[(s,iter(out[s]))]; idx[s]=low[s]=c[0]; c[0]+=1; st.append(s); on.add(s)
        while work:
            n,it=work[-1]
            for b in it:
                if b not in idx: idx[b]=low[b]=c[0]; c[0]+=1; st.append(b); on.add(b); work.append((b,iter(out[b]))); break
                elif b in on: low[n]=min(low[n],idx[b])
            else:
                work.pop()
                if work: low[work[-1][0]]=min(low[work[-1][0]],low[n])
                if low[n]==idx[n]:
                    comp=set()
                    while True:
                        x=st.pop(); on.discard(x); comp.add(x)
                        if x==n: break
                    if len(comp)>1 or n in out[n]: res.append(comp)
    return res
def same(a,b):                                   # same language of finite pieces: compare subset machines
    def det(N,E):
        o=defaultdict(lambda: defaultdict(set))
        for x,l,y in E: o[x][l].add(y)
        return frozenset(N),o
    (s,o),(t,p)=det(*a),det(*b); seen={(s,t)}; todo=[(s,t)]
    while todo:
        x,y=todo.pop()
        for l in LET:
            u=frozenset().union(*[o[n].get(l,()) for n in x]) if x else frozenset(); w=frozenset().union(*[p[n].get(l,()) for n in y]) if y else frozenset()
            if bool(u)!=bool(w): return False
            if u and (u,w) not in seen: seen.add((u,w)); todo.append((u,w))
    return True
def pull_still(nodes,edges):
    nx=None if nodes is None else {(a,l):b for a,l,b in edges}; e=[]; N=[(q,n) for q in STATES for n in ([0] if nodes is None else nodes)]
    for q,n in N:
        for cell in LET:
            r=read(q,cell)
            if not r or len(r[1])>1: continue
            m=0 if nodes is None else nx.get((n,r[1][0]))
            if m is not None: e.append(((q,n),cell,(r[0],m)))
    return merge(*trim(N,e))
if __name__=='__main__':
    JMAX=int(sys.argv[2]) if len(sys.argv)>2 else 12
    # the machine against the rule on random circles
    import random; random.seed(1)
    for _ in range(3000):
        n=random.randint(S+2,12); v=[random.choice(D) for _ in range(n)]
        if any(v[i]==v[i-1] for i in range(n)): continue
        k=[random.choice(D) for _ in range(n)]; a=[]
        for i in range(n):
            c=k[(i+S)%n]; d=k[(i+S+1)%n]; a.append((v[i],1+(c==v[i])+(d==v[i])))
            if d!=v[i] and d!=v[(i+1)%n]: a.append((d,1))
        q=(v[0],tuple(k[i%n] for i in range(S+1))); b=[]
        for i in range(n-1,-1,-1): q,o=read(q,(v[i],k[i])); b+=o
        b=b[::-1]; assert sorted(a)==sorted(b) and any(a==b[i:]+b[:i] for i in range(len(b)))
    QN,QE=quiet(); print('S=%d: frozen rows: machine with %d states and %d moves'%(S,len(QN),len(QE)),flush=True)
    A=(None,None)
    for j in range(1,JMAX+1):
        A=pull_still(*A); eq=same(A,(QN,QE)) if QN else not A[0]
        if eq: break
    print('S=%d: rows without a new run for %d steps are frozen: %s'%(S,j,eq)+('' if QN else ' (there are none)'),flush=True)
    if QN: print('S=%d: rows that are frozen after one step were frozen before: %s'%(S,same(pull(QN,QE),(QN,QE))),flush=True)
