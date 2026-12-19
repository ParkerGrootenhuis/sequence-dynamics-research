from itertools import groupby
def emit(d,k):
    if d==2: return ''
    if k==1:
        if d==1: return '11'
        if d%2==0: return str(d)
    return str(k+1)+str(d)

def trial(nmax):
    s='1'
    births=losses=grow=shrink=deleted=0
    for n in range(nmax+1):
        if n<24 or n in (100,1000,nmax):print(n,s,len(s),births,losses,grow,shrink,deleted)
        if n==nmax:break
        parts=[]
        for d,l in groupby(s):
            k=len(list(l))
            u=emit(int(d),k)
            births+=max(0,len(u)-k)
            losses+=max(0,k-len(u))
            deleted+=not u
            parts.append(u)
        t=''.join(parts)
        grow+=len(t)>len(s)
        shrink+=len(t)<len(s)
        assert len(t)==1+births-losses
        s=t
if __name__=='__main__':trial(65536)
