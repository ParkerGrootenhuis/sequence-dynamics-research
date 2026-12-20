from fractions import Fraction as F
print('depth,price_ratio,paired_price,forced_share,certified_relative_drop,drop_over_bias_squared')
for row in open('results.txt'):
 d,i,p,q,a,b,f,t,m,k=map(int,row.split())
 price=F(2*a,b*(2*p-q))
 if i:
  bias=F(2*p-q,q)
  print(d,*('%.9g'%float(v) for v in (price/prev,price,F(f,t),price*f/t,price*f/t/bias)),sep=',')
 else:prev=price
rows=[list(map(int,r.split())) for r in open('results.txt')]
assert [(r[0],r[1]) for r in rows]==[(d,i) for d in range(3,22) for i in (0,1)]
for d,i,p,q,a,b,f,t,m,k in rows:
 if i:
  assert 1<=k<=3
  assert F(2*a*f,b*t*(2*p-q))>=F(2*p-q,125*q)
for line in open('twins.txt'):
 d,m,l,r,z,shared=map(int,line.split())
 if l!=r:
  assert not shared
  _,_,p,q,a,b,*_=rows[2*(d-3)]
  assert F(r-l,r)==F(2*a,b*(2*p-q))
