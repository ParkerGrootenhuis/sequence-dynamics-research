"""Uniform symbolic witnesses for every arm m >= 6. See proof in report."""
def check(m):
    # The second forbidden path needs five internal C-arm vertices.
    if m-1 < len(range(1,6)):return False
    A=lambda i:i
    B=lambda i:m+i
    C=lambda i:2*m+i
    X,Y,Z,W=range(3*m+1,3*m+5)
    edges=set()
    def join(i,j):edges.add(tuple(sorted((i,j))))
    def adj(i,j):return tuple(sorted((i,j))) in edges
    for arm in A,B,C:
        for i in range(1,m+1):join(arm(i),arm(i-1) if i>1 else 0)
    for x,u,v,w in [(X,A,B,C),(Y,A,C,B),(Z,B,C,A)]:
        for i in [u(m),v(m),w(1)]:join(x,i)
    def induced(p):
        assert len(p)==len(set(p))
        inside=set(p)
        assert {e for e in edges if e[0] in inside and e[1] in inside}=={tuple(sorted(e)) for e in zip(p,p[1:])}
    p=[A(i) for i in range(3,m+1)]+[X,B(m),Z,A(1),0]+[B(i) for i in range(1,m-1)]
    assert len(p)==2*m+1
    induced(p)
    outside=set(range(W))-set(p)
    assert not any(adj(i,p[0]) and adj(i,p[-1]) for i in outside)
    spans={i:sum(adj(i,j) for j in p) for i in outside}
    assert {i for i,k in spans.items() if k==1}=={C(m)}
    assert {i for i,k in spans.items() if k>=2}=={A(2),B(m-1),C(1),Y}
    must=[A(3),B(m-2),C(m)]
    assert {i for i,k in spans.items() if k>=2 and not any(adj(i,j) for j in must)}=={C(1)}
    for i in must:join(W,i)
    q=[A(1),A(2),A(3),W]+[B(i) for i in range(m-2,0,-1)]+[Y,A(m),X]+[C(i) for i in range(1,m-2)]
    assert len(q)==2*m+2
    induced(q)
    join(W,C(1))
    r=[A(i) for i in range(4,m+1)]+[Y]+[B(i) for i in range(1,m-1)]+[W]+[C(i) for i in range(1,6)]
    assert len(r)==2*m+2
    induced(r)
    return True
if __name__=='__main__':
    for m in list(range(6,101))+[200,500,1000]:assert check(m)
    print('two symbolic obstruction templates checked for 6..100, 200, 500, 1000')
