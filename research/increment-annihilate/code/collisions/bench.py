from predict import jump
import sys
with open('predicted.txt','w') as out:
 for b in (6,10,18,34,66):
    u,e,q,s=jump((1,0,3),b,500000)
    print(b,len(u),sum(m for _,m in e if m>0),sum(m==-1 for _,m in e),q,s,flush=True)
    for t,m in e:print(b,t,m,file=out)
    print(b,0,*u,file=out,flush=True)
