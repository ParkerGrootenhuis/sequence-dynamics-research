from run_chain import run
import sys,time
H=int(sys.argv[1]);n=int(sys.argv[2]);t=time.time()
R=run(H,n,int(sys.argv[3]),1300)
T=[x['t'] for x in R];open(f'chain_{H+2}.txt','w').write('\n'.join(f"{x['t']} {2+x['trip']}" for x in R))
g={}
for i,x in enumerate(T,1):
    for k in range(4,12):
        A=2**k-1;l=(x-A*H*H)/H
        if 0<=l<2*2**k:g.setdefault(k,[]).append((round(l),x-A*H*H-round(l)*H))
for k,v in g.items():print(H,k,len(v),v[0],v[-1])
print('n',len(T),round(time.time()-t))
