from pascal import *
from predict import literal,jump,charge
import csv
def second_word(b):
    return (b-4,b-6,b-3,1,1,1,0,*range(b-1,1,-1),1,1,0,*range(b-1,2,-1),*range(b-1,8,-4))
def trials(b,count):
    s=(1,0,3);total=0
    for num in range(1,count+1):
        t=first(s,b,20*b*b)
        assert t
        if t>b:assert candidate(s,b,t)
        v=at_hit(s,b,t)
        if b<=66:
            w,ev,_,_=jump(s,b,t)
            assert w==v and ev==[(t,1)],(b,num,ev)
        total+=t
        if num==2 and b>=10:assert v==second_word(b)
        yield total
        s=v
        while encode(s,b) is None:
            a=literal(s,b)
            assert charge(s,b)+(s[0]==b-1)==charge(a,b)
            s=a;total+=1
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    print('base,first,second,third,fourth,fifth')
    for m in range(2,14):
        b=(1<<m)+2
        events=list(trials(b,5))
        assert events==[2*b*b-6*b+2,6*b*b-16*b+6,6*b*b-16*b+10,7*b*b-21*b+15,15*b*b-40*b+14 if b>6 else 228]
        print(b,*events,sep=',',flush=True)
