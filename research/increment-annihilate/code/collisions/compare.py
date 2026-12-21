from pascal import first,at_hit,candidate,encode
from predict import literal,charge
from itertools import groupby
def verify(b,horizon):
    # Discover events first. Compare only after generating the predictions.
    w=(1,0,3);n=0;pred=[];direct=0
    while n<horizon:
        if encode(w,b) is None:
            v=literal(w,b)
            if w[0]==w[1] or w[-1]==w[-2]:pred.append((n+1,-1))
            elif charge(w,b)+(w[0]==b-1)>charge(v,b):
                pred.append((n+1,(charge(w,b)+(w[0]==b-1)-charge(v,b))//b))
            n+=1;w=v
            continue
        t=first(w,b,horizon-n)
        if t is None:break
        if t>b:
            assert candidate(w,b,t)
            direct+=1
        v=at_hit(w,b,t)
        loss=charge(w,b)+(t+w[0]-1)//(b-1)-charge(v,b)
        assert loss>0 and loss%b==0
        pred.append((n+t,loss//b))
        w=v;n+=t
    expected=[]
    for row in open('reference.txt'):
        a,c,x=map(int,row.split()[:3])
        if a==b and 0<c<=horizon:expected.append((c,x))
    assert pred==expected,(b,next(((p,q) for p,q in zip(pred,expected) if p!=q),None),len(pred),len(expected))
    print(b,horizon,len(pred),direct,flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for b in (6,10,18,34,66):verify(b,500000)
