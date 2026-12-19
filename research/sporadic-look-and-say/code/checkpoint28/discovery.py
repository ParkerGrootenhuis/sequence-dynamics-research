def build():
    def parent(i):
        return max(0,i-3)
    for j in range(1,12):
        V=range(j+1)
        def response(i):
            return [2*x[i]-sum(x[u] for u in V if u!=i and parent(max(u,i))==min(u,i)) for x in zip(*B)]
        E=[[int(i==u) for i in V] for u in V]
        B=E[:]
        initial=list(map(response,V))
        k=0
        while True:
            k+=1
            for sign in (-1,1):
                for t in range(j,0,-1):
                    for i in ((t,0) if sign<0 else (0,t)):
                        B[i]=[a-b for a,b in zip(B[i],response(i))]
            if list(map(response,V))==initial:break
        if B!=E:break
    return 11,[((i,-j) if i else (-j,))*(2+(i==parent(j))) for j in range(1,12) for i in range(j)]+[(tuple(range(1,j+1))+tuple(range(-1,-j-1,-1)))*k],None

result=build()
