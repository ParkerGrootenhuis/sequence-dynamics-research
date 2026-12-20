import csv
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
getcontext().prec=45
def maxima():
    b={1:F(1,3),2:F(1,3)}
    for row in list(csv.reader(open('bounds.csv')))[1:]:
        d,x,y,*_=map(int,row)
        b[d]=F(x,y)
    return b
if __name__=='__main__':
    b=maxima()
    print('depth,common_bias,common_over_final,relative_fraction')
    for i,row in enumerate(list(csv.reader(open('faces.csv')))[1:]):
        n,mode,a,c,z,h,k,w,p,q,r,num=map(int,row)
        assert (n,mode)==(3+i//2,i%2)
        assert p*a+q*c==r*z and p*h+q*k==r*w and min(p,q)>0
        assert 2*p>q*b[n]
        u,v=(b[n-1],b[n]) if mode else (F(1),F(1))
        assert 2*c*z*u>=a*(3*z-a)*v and 2*k*w*u<=h*(3*w-h)*v
        def dec(x):return D(x.numerator)/D(x.denominator)
        A=dec(2*p*u+3*q*v)
        t=4*r/(A+(A*A-8*q*r*dec(u*v)).sqrt())
        assert 0<t<1
        if not mode:common=t
        else:print(n,*[format(x,'.10f') for x in [common,common/dec(b[n]),t]],sep=',')
    assert i==37
