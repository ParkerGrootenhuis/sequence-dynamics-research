from fractions import Fraction as R
from csv import reader
def rows(name):
    with open(name) as f:
        r=reader(f)
        next(r)
        return [list(map(int,row)) for row in r]
bs,js=rows('bounds.csv'),rows('joint.csv')
assert len(bs)==len(js)==19
bias={1:R(1,3),2:R(1,3)}
diff=[]
print('depth,symmetric_over_max,joint_over_max')
for d,(a,b) in enumerate(zip(bs,js),3):
    i,x,y,z,t,l,m=a
    k,p,q=b
    assert d==i==k
    bias[d]=v=R(x,y)
    s,j=R(z,t),R(p,q)
    assert v-s==R(l,m) and v>0
    assert v*(1-bias[d-1]/3)<=s<=v
    upper=R(1)
    for r in (d-2,d-1):upper*=(3+bias[r])/(3-bias[r])
    assert v/(1+upper)<=j<=v
    if s!=v:diff.append(d)
    if d>3:assert j<=prev
    prev=j
    print(d,format(float(s/v),'.9f'),format(float(j/v),'.9f'),sep=',')
assert diff==[11,13,18,19,20]
