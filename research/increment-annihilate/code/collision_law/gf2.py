# factor X^b+X+1 over GF(2), order of X
def deg(a):return a.bit_length()-1
def mod(a,m):
    while deg(a)>=deg(m):a^=m<<(deg(a)-deg(m))
    return a
def dv(a,m):
    q=0
    while deg(a)>=deg(m):s=deg(a)-deg(m);q|=1<<s;a^=m<<s
    return q
def mulm(a,b,m):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a=mod(a<<1,m)
    return mod(r,m)
def factor(f):
    out=[];d=2
    while deg(f)>0:
        if 2*deg(d)>deg(f):out.append(f);break
        if mod(f,d)==0:out.append(d);f=dv(f,d)
        else:d+=1
    return out
def pw(e,m):
    r=1;a=2
    while e:
        if e&1:r=mulm(r,a,m)
        a=mulm(a,a,m);e>>=1
    return r
def pf(n):
    s=[];p=2
    while p*p<=n:
        if n%p==0:
            s.append(p)
            while n%p==0:n//=p
        p+=1
    return s+([n] if n>1 else [])
def order(f):
    n=2**deg(f)-1
    if deg(f)==1:return 1
    for p in pf(n):
        while n%p==0 and pw(n//p,f)==1:n//=p
    return n
if __name__=='__main__':
    from math import lcm
    for b in list(range(2,20))+[33,34]:
        F=factor((1<<b)|3);o=[order(f) for f in F]
        print(b,'degrees',[deg(f) for f in F],'orders',o,'order of X',lcm(*o),'polys',[bin(f) for f in F] if b==10 else '')
