"""State check.  After the collision (j*,k*) the next-firing row of every site must equal
   O_{j}(k)          k<k*      (O = old epoch rows, N = new epoch rows)
   0                 k=k*
   O_{j+1}(k+b)      k>k*
on its snapshot row j=j*+q, k in [k*+(q-1)b-1, k*+q b-2].  Also all gaps < b afterwards, both
endpoints interior.  Checked for every H=2^m from H0 to Hbig.  Rows have exponents j-rho*H and
j-rho'*H that differ by a multiple of H and are bounded by R, so coefficients near a lattice point
aH+c depend only on (a,c), and are periodic (period s=2^r>=R) away from |c|<=C.  Once Hbig>=2(C+s) the
finite table is the same for every larger H, giving the statement for all H>=H0."""
from chain import mulpow
def check(S,i,H0,Hmax=None):
    o,n=S[i],S[i+1];mc=max(abs(c) for s in(o,n) for a,c in s['pts'])
    cells=max(max(a for a,c in s['pts']) for s in(o,n))+3
    R=2*cells+12;s=1
    while s<R:s*=2
    C=mc+2*s+2*cells+20;Hbig=H0
    while Hbig<2*(C+s):Hbig*=2
    H=H0;big={}
    while H<=2*Hbig:
        b=H+2;L=(cells+4)*b+200+4*mc;M=(1<<L)-1
        P=0
        for a,c in o['pts']:P^=1<<(a*H+c)
        Pn=0
        for a,c in n['pts']:Pn^=1<<(a*H+c)
        js=n['j'][0]*H+n['j'][1];ks=n['k'][0]*H+n['k'][1];tr=n['trip']
        O=lambda j:mulpow(P,j-o['rho']*H,L);N=lambda j:mulpow(Pn,j-n['rho']*H,L)
        x=O(js);y=O(js+1)
        assert x>>ks&((1<<b)-1)==(1<<b)-1 and y>>(ks+b)&1 and ks>0 and (x>>(ks-1)&1)==tr
        snap=0;top=(cells+1)*b
        q=-(ks//b)-2
        while True:
            lo=max(0,ks+(q-1)*b-1);hi=ks+q*b-2
            if hi>=0:
                j=js+q;A=O(j);B=O(j+1)>>b
                w=((A&((1<<ks)-1))|((B>>(ks+1))<<(ks+1)))
                win=((1<<(hi+1))-1)^((1<<lo)-1)
                assert (w^N(j))&win==0,('state mismatch',H,q)
                snap|=w&win
                if lo>top:
                    # rows are honest polynomials here, zero beyond their degree
                    if j<max(o['rho'],n['rho'])*H:q+=1;continue
                    # honest polynomials now: degree grows by 1 per row, windows move up by b
                    assert max(A.bit_length(),N(j).bit_length())<min(lo,L-b);break
            q+=1
        # gaps, and collision endpoints not at either end
        assert snap&((1<<ks)-1) and snap>>(ks+1)
        g=0;last=None;z=snap;gl=set()
        while z:
            l=z&-z;p=l.bit_length()-1
            if last is not None:g=max(g,p-last)
            last=p;z^=l
        assert g<b,('gap',H,g);big[H]=g-H if g>H//2 else None
        H*=2
    assert big[Hbig]==big[2*Hbig]
    return Hbig
