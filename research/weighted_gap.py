from gap import cuts,regular,step
from itertools import product
from collections import Counter

def classify(core,t,d,budget=10000,accelerate=True):
    steps=jumps=0
    while True:
        if any(t+core[i+1]-2>d for i in cuts(core)):return 'shield',t,core,steps,jumps
        if t==d:
            if len(core)==1 and core[0]<=-7:return 'singleton',t,core,steps,jumps
            if len(core)==2 and all(x<=-7 for x in core) and core[0]!=core[1]:return 'double',t,core,steps,jumps
            return 'other',t,core,steps,jumps
        if steps>=budget:return 'unresolved',t,core,steps,jumps
        info=regular(core)
        if accelerate and info:
            gs,rs=info;h=min([d-t]+[core[i+1]-2 for i in rs])
            if h:
                v=list(core)
                for i,j in gs:
                    for k in range(i,j):v[k]-=h*(2 if j-i==1 else 1)
                for i in rs:v[i+1]-=h
                core=tuple(v);t+=h;jumps+=1;continue
        b=d-t+2;w=step((-1000000007,1,b)+core+(1,b,-1000000009))
        assert w[1:3]==(1,b-1) and w[-3:-1]==(1,b-1)
        core=w[3:-3];t+=1;steps+=1

def test():
    stats=Counter(); examples={}
    for d,e,x,y in product((5,6,10,20,40),(0,1,3),(7,8,12,30),(7,8,12,30)):
        if e>=d:continue
        core=(-x,1,e+2,-y)
        a=classify(core,0,d);b=classify(core,0,d,accelerate=False)
        assert a[:3]==b[:3],(core,d,a,b)
        stats[a[0]]+=1;examples.setdefault(a[0],(core,d,a[:3]))
        if d-e>=5:
            assert a[0]==('singleton' if x==y else 'double')
            if x==y:assert a[2]==(-(2*(x+2*e+7)+2*(d-e-5)),)
            else:assert a[2]==(-(x+2*e+7+d-e-5),-(y+2*e+7+d-e-5))
    for d,x,y,z,e,f in product((10,20,40),(7,8,12),(7,8,12),(7,8,12),(0,2),(5,7)):
        core=(-x,1,e+2,-y,1,f+2,-z)
        a=classify(core,0,d);b=classify(core,0,d,accelerate=False)
        # acceleration may skip an earlier shield only if already present; checked before jump.
        assert a[:3]==b[:3],(core,d,a,b)
        stats[a[0]]+=1;examples.setdefault(a[0],(core,d,a[:3]))
    print('PASS',sum(stats.values()),dict(stats));print('examples',examples)
    h=10**100
    assert classify((-7,1,2,-7),0,h)[0]=='singleton'
    assert classify((-7,1,2,-8),0,h)[0]=='double'
    print('PASS arbitrary precision')
if __name__=='__main__':test()
