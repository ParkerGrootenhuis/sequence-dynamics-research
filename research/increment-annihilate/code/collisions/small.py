from predict import literal,charge
from trials import second_word
if not __debug__:raise RuntimeError('Enable assertions')
for b in (6,10,18,34,66):
    w=(1,0,3)
    t2=6*b*b-16*b+6
    events=[]
    for n in range(1,t2+5):
        v=literal(w,b)
        assert w[0]!=w[1] and w[-1]!=w[-2]
        loss=charge(w,b)+(w[0]==b-1)-charge(v,b)
        if loss:
            assert loss==b
            events.append(n)
        w=v
        if n==t2 and b>=10:assert w==second_word(b)
        if n>=t2:assert charge(w,b)==(5*b-13 if n<t2+4 else 4*b-12)
    assert events==[2*b*b-6*b+2,t2,t2+4]
    print(b,events)
