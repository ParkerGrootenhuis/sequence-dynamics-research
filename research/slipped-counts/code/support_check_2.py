"""Second check of the proof in ../INFINITE_RANK.md, written separately from support_check.py.

Builds the words c0 v0 c1 v1 ... and reads their runs directly. Repeats the finite lemma, runs every growing
pattern of the proof for all lengths 8 to 200, and tests the two cases of its last part on all short words and
on random circles. Tests of a proof, not a proof. Standard library only.  Usage: python3 support_check_2.py
"""
from itertools import groupby,product,permutations
import sys
def step(c,v):
    """c has one more symbol than v (flanks). Returns fully determined (counts,digits): from the run of v0 to the run of v_last."""
    w=[];tag=[]
    for i in range(len(v)):w+=[c[i],v[i]];tag+=[-1,i]
    w.append(c[-1]);tag.append(-1)
    out=[];p=0
    for s,g in groupby(w):
        n=len(list(g));out.append((n,s,[t for t in tag[p:p+n] if t>=0]));p+=n
    # drop a leading / trailing run that holds no old digit (outside the determined block)
    if not out[0][2]:out=out[1:]
    if not out[-1][2]:out=out[:-1]
    return ''.join(str(n) for n,_,_ in out),''.join(s for _,s,_ in out)
per=lambda p,n:(p*(n//len(p)+2))[:n]
# --- finite lemma, own closure (windows <=8), flanked version plus digit-only version
C={'11','12','21'};V={''.join(p) for k in(2,3) for p in permutations('123',k)}
fac=lambda w:{w[i:j] for i in range(len(w)) for j in range(i+2,min(i+8,len(w))+1)}
def inner(c,v): # counts only in the inner gaps: use dummies outside, drop end-run counts
    a,b=step('0'+c+'0',v);return a[1:-1],b
for t in range(8):
    nc,nv=set(C),set(V);bl={}
    for v in V:bl.setdefault(len(v),[]).append(v)
    for c in C:
        for v in bl.get(len(c)+1,[]):
            a,b=inner(c,v);nc|=fac(a);nv|=fac(b)
    C,V=nc,nv;print(t+1,len(C),len(V),end='; ')
print();assert {'12121212','21212121'}<=C and {'12121212','13131313'}<=V
ok=lambda m,x:print(('ok   ' if x else 'FAIL ')+m) or x
al=[]
# --- induction step for every m 8..200
good=[True]*9
for m in range(8,201):
    tab={('12','13'):('211','123'),('21','13'):('211','132'),('12','31'):('112','321'),('21','31'):('121','312')}
    dig=set();cnt=set()
    for (pc,pd),(ec,ed) in tab.items():
        a,b=step(per(pc,m),per(pd,m-1));good[0]&=len(a)>=m+2 and a==per(ec,len(a)) and b==per(ed,len(b))
        for s in(0,1):dig.add(b[s:s+m+1])
        cnt.add(a[:m+2])
    good[1]&=dig=={per(p,m+1) for p in('123','231','312','132','321','213')} and cnt=={per(p,m+2) for p in('112','121','211')}
    # 2: all phases and both orientations of 123 in counts, length m+1
    got=set()
    for pc in('112','121','211'):
        for pd in('123','231','312','132','321','213'):
            a,b=step(per(pc,m+2),per(pd,m+1));got.add(a[:m+1])
    good[2]&={per(p,m+1) for p in('123','231','312','132','321','213')}<=got
    # 3
    a,b=step(per('213',m+1),per('123',m));good[3]&=a in(per('12',len(a)),per('21',len(a))) and len(a)>=m+2
    a,b=step(per('231',m+1),per('123',m));good[4]&=set(a)=={'1'} and len(a)>=m
    for f in('12','21'):
        a,b=step(per(f,m+1),per(f,m));good[4]&=a=='2'*m
    # 4,5 extension; end digits only, so use inner gaps
    for w0,pre,cc in(('12','3','2'*m),('21','3','1'*m),('31','2','1'*m),('13','2','3'+'1'*(m-1))):
        a,b=inner(cc,pre+per(w0,m));good[5]&=b==pre+per(w0[::-1],m+1)
    a,b=step('2'*m,'2'+per('13',m-2));good[6]&=a.startswith('3'+'1'*(m-1))
    # section 3
    for q in('312','321'):
        a,b=inner('2'*m,'3'+per(q[1:],m));good[7]&=b.startswith('3'+per('21',m))
    a,b=step('1'*(m+1),'3'+per('21',m-1));good[7]&=('1'+per('13',m-1)) in a
    a,b=step('1'+per('13',m),per('13',m));good[7]&=a=='3'+'2'*(m-1)
    for w0,cc in(('32','2'*m),('23','3'+'2'*(m-1))):
        a,b=inner(cc,'1'+per(w0,m));good[8]&=b=='1'+per(w0[::-1],m+1)
for n,g in zip(['table of four phases','all phases at the new length','counts 123, both orientations','alternating counts 1,2','constant counts 1 and 2','left extension of 12 and 13 words','count word 3 1^(m-1)','words 321212.., 1131313.., 3 2^k','left extension of 23 words'],good):al.append(ok(n,g))
# --- section 4: blocks avoiding 1, exhaustively
bad=0
for k in range(1,7):
    for v in product('123',repeat=k):
        if any(a==b for a,b in zip(v,v[1:])):continue
        for c in product('123',repeat=k+1):
            a,_=step(''.join(c),''.join(v))
            if '1' not in a and (len(a)!=k or a.count('3')>1):bad+=1
al.append(ok('counts avoiding 1 hold at most one 3 and no insertion',bad==0))
# case A: every alternating 23 output word of length n>=4 has its middle on consecutive old digits, gaps avoid 1
bad=0
for v in product('123',repeat=5):
    if any(a==b for a,b in zip(v,v[1:])):continue
    for c in product('123',repeat=4):
        src=[];d=[]
        for i in range(5):
            d.append(v[i]);src.append(i)
            if i<4 and c[i] not in v[i:i+2]:d.append(c[i]);src.append(None)
        for n in range(4,len(d)+1):
            for s in range(len(d)-n+1):
                w=''.join(d[s:s+n])
                if w in(per('23',n),per('32',n)):
                    mid=src[s+1:s+n-1]
                    if None in mid or mid!=list(range(mid[0],mid[0]+n-2)) or any(c[i]=='1' for i in range(mid[0],mid[-1])):bad+=1
al.append(ok('case A: middle digits old, gaps avoid 1',bad==0))
# case B on periodic rows
import random
random.seed(1);g=True
def cyc(c,v): # circle: c[i] before v[i]
    n=len(v);d='';k=''
    for i in range(n):
        k+=str(1+(c[i]==v[i])+(c[(i+1)%n]==v[i]));d+=v[i];x=c[(i+1)%n]
        if x not in(v[i],v[(i+1)%n]):d+=x;k+='1'
    return k,d
def longest(d):
    i=d.index('2');d=d[i:]+d[:i];return max(len(x) for x in d.split('2'))
for t in range(300):
    v=random.choice('123');
    while len(v)<40 or v[-1]==v[0]:v+=random.choice([x for x in '123' if x!=v[-1]])
    k,d=cyc('2'*len(v),v);g&=all((d[i]=='2')!=(d[i-1]=='2') for i in range(len(d)))
    k2,d2=cyc('2'*len(d),d);g&=k2 in(per('13',len(d)),per('31',len(d)))
    for f in('13','31'):
        _,e=cyc(per(f,len(d)),d);j=e.index('2');g&=(e[j:]+e[:j]) in(per('213',len(e)),per('231',len(e)))
al.append(ok('case B: constant 2, then alternating, then period 3',g))
d='213';g=True;seen=[]
for t in range(8):
    L=longest(d);best=0
    D=d*2
    for f in('13','31'):
        _,e=cyc(per(f,len(D)),D);best=max(best,longest(e)) if True else 0
        if longest(e)==best:keep=e
    g&=best>=L+1;d=keep
    for p in range(1,len(d)+1):
        if len(d)%p==0 and d[:p]*(len(d)//p)==d:d=d[:p];break
    seen.append((longest(d),len(d)))
al.append(ok('case B: longest block without 2 keeps growing '+str(seen),g))
print('all checks passed' if all(al) else 'SOMETHING FAILED')
sys.exit(not all(al))
