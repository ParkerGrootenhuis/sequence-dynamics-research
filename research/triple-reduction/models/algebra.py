"""Exact equations of the order-one Markov approximation. Requires SymPy."""
import sympy as s
T=[[(0,1),(3,0)],[(0,0),(2,1)],[(3,0),(1,0)],[(2,1),(0,1)]]
a,b,p,u=s.symbols('a b p u')
M=[s.zeros(8) for _ in range(2)]
for i in range(8):
    state,previous=divmod(i,2)
    for bit in (0,1):
        nextstate,out=T[state][bit]
        M[out][i,nextstate*2+bit]=([1-a,a] if previous==0 else [b,1-b])[bit]
A=(M[0]+M[1]).T-s.eye(8)
A[-1,:]=s.ones(1,8)
v=s.simplify(A.inv()@s.Matrix([0]*7+[1]))
ones=s.ones(8,1)
pout=s.factor((v.T@M[1]@ones)[0])
c01=s.factor((v.T@M[0]@M[1]@ones)[0])
e1=a*a-a*b-4*a-3*b*b+6*b
e2=a*a*b-a*a+4*a*b*b-10*a*b+4*a-b*b+2*b
assert s.cancel(pout-a/(a+b)+e1/(2*(a+b)*(a+2*b-4)))==0
assert s.cancel(c01-a*b/(a+b)+e2/(2*(a+b)*(a+2*b-4)))==0
G=s.groebner([e1,e2,p*(a+b)-a,a*u-1],u,a,b,p)
poly=s.factor(G.polys[-1].as_expr())
assert poly==(p-1)*(111*p**3-164*p**2+72*p-9)
print('Output pulse density:',pout)
print('Output 01 frequency:',c01)
print('Polynomial:',poly)
for r in s.nroots(111*p**3-164*p**2+72*p-9):
    ar=(-3885*r**3+6961*r**2-3325*r+453)/51
    br=(-5106*r**3+8987*r**2-4778*r+897)/153
    print('p,a,b:',r,ar,br)
