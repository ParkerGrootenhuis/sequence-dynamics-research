"""Separate verifier. Uses sets, direct path enumeration and geometric coordinates."""
import json
from collections import Counter
from itertools import combinations,product
from pathlib import Path
D=Path(__file__).resolve().parent
def read(name):return json.loads((D/name).read_text())
def graph(m):
    b=[set() for _ in range(3*m+1)]
    for offset in [0,m,2*m]:
        j=0
        for i in range(1,m+1):
            b[j].add(offset+i);b[offset+i].add(j);j=offset+i
    return b
def extend(b,s):
    return [r|({len(b)} if i in s else set()) for i,r in enumerate(b)]+[set(s)]
def lines(b,k):
    def walk(p):
        if len(p)==k:
            if p[0]<p[-1]:yield p
            return
        for x in sorted(b[p[-1]]-set(p)):
            if not b[x].intersection(p[:-1]):yield from walk(p+[x])
    for x in range(len(b)):yield from walk([x])
def valid(b,k):
    return not any(b[i]&b[j] for i,r in enumerate(b) for j in r) and not next(lines(b,k+1),None)
def closing(b,p):
    return [x for x in b[p[0]]&b[p[-1]]-set(p) if b[x].intersection(p)=={p[0],p[-1]}]
def profiles(b,p):
    off=set(range(len(b)))-set(p)
    pos={p[0],p[-1]}|{i for i in off if len(b[i].intersection(p))==1}
    neg=set(p[1:-1])|{i for i in off if not b[i].intersection(p)}
    return pos,neg
def options(b,p):
    pos,neg=profiles(b,p)
    opts=[pos]
    for i in set(range(len(b)))-pos-neg:opts+=[s|{i} for s in opts]
    return [s for s in opts if valid(extend(b,s),len(p))]
def independent(m):
    b=graph(m);L=2*m+1
    while True:
        assert valid(b,L)
        pool=[];req=[]
        for p in lines(b,L):
            if closing(b,p):continue
            opt=options(b,p)
            if not opt:return None
            assert len(opt)==1
            if opt[0] not in pool:pool.append(opt[0]);req.append(p)
        if not pool:break
        for u,v in combinations(pool,2):
            assert not valid(extend(extend(b,u),v|{len(b)}),L)
        for s in pool:b=extend(b,s)
    return b

def plane(b):
    # Find a projective frame then construct all other coordinates by joins.
    color={0:0};todo=[0]
    while todo:
        i=todo.pop()
        for j in b[i]:
            if j not in color:color[j]=1-color[i];todo.append(j)
            assert color[j]!=color[i]
    assert len(color)==len(b)
    sides=[sorted(i for i in color if color[i]==k) for k in [0,1]]
    for side in sides:
        assert all(len(b[i]&b[j])==1 for i,j in combinations(side,2))
    frame=next(f for f in combinations(sides[0],4) if all(not(b[i]&b[j]&b[k]) for i,j,k in combinations(f,3)))
    q=len(b[0])-1
    def cross(a,b):
        v=[(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3])%q for i in range(3)]
        s=pow(next(e for e in v if e),-1,q)
        return tuple(e*s%q for e in v)
    coord=dict(zip(frame,[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]))
    while len(coord)<len(b):
        old=len(coord)
        for side in sides:
            for i,j in combinations([x for x in side if x in coord],2):
                k,=b[i]&b[j];v=cross(coord[i],coord[j])
                assert coord.setdefault(k,v)==v
        assert len(coord)>old
    for side in sides:
        assert len({coord[i] for i in side})==q*q+q+1==len(side)
    for i in sides[0]:
        for j in sides[1]:
            assert (j in b[i])==(sum(x*y for x,y in zip(coord[i],coord[j]))%q==0)
    return dict(order=q,sides=sides,coordinates=coord)

def census(b):
    stats={}
    for k in range(2,len(b)+1):
        h=Counter()
        for p in lines(b,k):
            extensions=sum(1 for i in {p[0],p[-1]} for x in b[i]-set(p) if b[x].intersection(p)=={i})
            h[extensions,len(closing(b,p))]+=1
        if not h:break
        stats[k]=[[*key,val] for key,val in sorted(h.items())]
    return stats

def words(r,b):
    # Verify the defining words and write explicit ordinary relators on
    # the original tripod generators only. A list is a word equal to 1.
    N=len(b);L=len(r['cycles'][0])-1
    cs={frozenset(c) for c in r['cycles']}
    assert len(cs)==len(r['cycles'])
    found=set()
    for p in lines(b,L):
        z,=closing(b,p);found.add(frozenset(p+[z]))
    assert found==cs
    for c in r['cycles']:
        assert len(set(c))==len(c)
        for i,v in enumerate(c):assert b[v].intersection(c)=={c[i-1],c[(i+1)%len(c)]}
    def swap(p):return p+p[-2::-1]
    # Test the path word as adjacent transpositions on numbered slots.
    slots=list(range(L+1))
    for i in swap(list(range(L))):slots[i],slots[i+1]=slots[i+1],slots[i]
    assert slots==[L]+list(range(1,L))+[0]
    reps=[[i] for i in range(r['seed'])]
    def expand(w):return [u for i in w for u in reps[i]]
    for p in r['definitions']:
        z=len(reps)
        assert max(p)<z and closing(b,p)==[z] and frozenset(p+[z]) in cs
        assert all(b[i].intersection(p)==set(p[max(0,j-1):j]+p[j+1:j+2]) for j,i in enumerate(p))
        reps.append(expand(swap(p)))
    assert len(reps)==N
    rel=[[i,i] for i in range(N)]
    rel+=[[i,j]*(3 if j in b[i] else 2) for i,j in combinations(range(N),2)]
    rel+=[swap(c[:-1])+[c[-1]] for c in r['cycles']]
    new=[expand(w) for w in rel]
    assert all(max(w)<r['seed'] and len(w)%2==0 for w in new)
    (D/'tripod_relators.json').write_text(json.dumps(dict(generators=r['seed'],word_equals_identity=new),separators=(',',':'))+'\n')
    return {'definition_lengths':list(map(len,reps)),'relators':len(rel),'expanded_letters':sum(map(len,new))}
def main():
    audit={}
    for r in read('growth.json'):
        m=r['m'];b=independent(m)
        if b is None:
            assert r['status']=='impossible';print('arm',m,'impossible');continue
        assert r['graph']==[sum(1<<j for j in row) for row in b]
        info=dict(vertices=len(b),degrees=dict(Counter(map(len,b))),census=census(b))
        if m in (3,5):info['geometry']=plane(b)
        if m==5:
            spec=read('presentation.json')
            assert spec['edges']==[[i,j] for i,row in enumerate(b) for j in sorted(row) if i<j]
            info['presentation']=words(spec,b)
            assert len(b)==26 and len(spec['cycles'])==468
            # Countermodel without minimization: duplicate one vertex's neighbors.
            twin=extend(b,b[0])
            assert valid(twin,2*m+1) and all(closing(twin,p) for p in lines(twin,2*m+1))
            info['twin_control']=len(twin)
        print('arm',m,'size',len(b),'maximal paths',info['census'][2*m+1],'plane order',info.get('geometry',{}).get('order'),info.get('presentation',''))
        audit[m]=info
    (D/'audit.json').write_text(json.dumps(audit,indent=2)+'\n')
if __name__=='__main__':main()
