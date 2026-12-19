def build():
    b=0
    while True:
        b+=1
        def parent(i):
            return max(0,i-b)
        V=range(2*b+1)
        def response(i):
            return [2*x[i]-sum(x[u] for u in V if u!=i and parent(max(u,i))==min(u,i)) for x in zip(*B)]
        E=[[int(i==u) for i in V] for u in V]
        B=E[:]
        initial=list(map(response,V))
        w=tuple(range(1,len(V)))+tuple(range(-1,-len(V),-1))
        k=0
        while True:
            k+=1
            for t in reversed(w):
                for i in ((-t,0) if t<0 else (0,t)):
                    B[i]=[a-b0 for a,b0 in zip(B[i],response(i))]
            if list(map(response,V))==initial:break
        if B!=E:break
    n=len(w)
    return n-1,[((i,-j) if i else (-j,))*(2+(i==parent(j))) for j in range(1,n) for i in range(j)]+[w*k],None

result=build()
