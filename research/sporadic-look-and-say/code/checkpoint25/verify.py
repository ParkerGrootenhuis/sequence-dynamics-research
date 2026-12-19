"""Independently replay every retained witness, using graph labels in the words."""
import json
from pathlib import Path
d=Path(__file__).resolve().parent
read=lambda name:json.loads((d/name).read_text())
a=read('certificate.json')
b=read('presentation.json')
E={frozenset(t) for t in b['edges']}
adj=lambda x,y:{x,y} in E
assert set(a['roots'])==set(map(str,range(26)))
total=0
for key,row in a['roots'].items():
    root=int(key)
    m=row['map']
    assert sorted(m)==list(range(26)) and m[15]==root
    assert E=={frozenset([m[i],m[j]]) for i,j in E}
    center,*arms=row['tripod']
    tree=set()
    for length in [4,4,3]:
        x=center
        for y in arms[:length]:
            tree.add(frozenset([x,y]))
            x=y
        arms=arms[length:]
    assert tree==set(map(frozenset,row['generators']))
    assert row['tripod']==[m[i] for i in [0,1,2,3,4,6,7,8,9,11,12,13]]
    F={t for t in E if root not in t and all(not adj(root,v) for v in t)}
    assert tree<=F and len(F)==36 and len(tree)==11
    found=set()
    for pair,c,j in row['witnesses']:
        assert c[0]==root and len(set(c))==len(c)==12
        for i,x in enumerate(c):
            assert {z for z in c if adj(x,z)}=={c[i-1],c[(i+1)%12]}
        def apply(word,k):
            for v in reversed(word):
                t=c.index(v)
                if k==t:k=(t+1)%12
                elif k==(t+1)%12:k=t
            return k
        def action(w):return [apply(w,i) for i in range(12)]
        def target(w):return {apply(w,0),apply(w,1)}
        p,q=([c[i] for i in a[u]] for u in ['p','q'])
        assert len(p)==len(q)==6 and target(p)==target(q)=={0,7}
        x=c[j]
        assert x!=root and not adj(root,x)
        g=q[::-1]+p
        h=[x]+g+[x]
        assert target(g)==target(h)=={0,1}
        assert action(g+h[::-1]) in (action(pair),action(pair[::-1]))
        found.add(frozenset(pair))
        total+=1
    assert found==F
print(total,'edge certificates verified in local symmetric groups, including',26*11,'selected edges')
