"""Show direct predictions of the next wraps from seed 103."""
from pascal import first,at_hit,encode
from predict import literal,charge
import sys
b=int(sys.argv[1]) if len(sys.argv)>1 else 10
limit=int(sys.argv[2]) if len(sys.argv)>2 else 2000
if b<4 or limit<1:raise ValueError('Use base >=4 and a positive step limit')
w=(1,0,3);n=0
print('step,wraps,boundary,length')
while n<limit and w:
    boundary=False
    if encode(w,b) is None or not w[0]:
        t=1
        v=literal(w,b)
        boundary=len(w)>1 and (w[0]==w[1] or w[-1]==w[-2])
        loss=charge(w,b)+(w[0]==b-1)-charge(v,b)
    else:
        t=first(w,b,limit-n)
        if t is None:break
        v=at_hit(w,b,t)
        loss=charge(w,b)+(t+w[0]-1)//(b-1)-charge(v,b)
        assert loss>0
    if not boundary:assert loss>=0 and loss%b==0
    n+=t;w=v
    if loss or boundary:print(n,'NA' if boundary else loss//b,int(boundary),len(w),sep=',')
