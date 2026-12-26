"""Rings 801-2000 against data/predictions_2000.md, which was written from rings 1-800 only.  [Empirical]

Usage: python3 rings_test.py > ../data/rings_test.txt      (needs numpy; reads data/rings_2000.tsv)"""
import os, numpy as np
from math import pi
data=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data',''); A=np.genfromtxt(data+'rings_2000.tsv',skip_header=1); O=np.loadtxt(data+'b328506.txt'); print('rings',len(A),'; the first 800 terms agree with b328506.txt:',bool((A[:800,1]==O[:,1]).all()))
n=A[:,0]; t=A[:,1]; N=A[:,2]; g=A[:,6]; mean=A[:,8]; new=n>800; q=n>=120
d=g-(.72171*n-2.16); print('1. distance from the frozen line, rings 801-2000: %.2f..%.2f'%(d[new].min(),d[new].max()),'; by blocks of 200:',' '.join('%.2f/%+.2f/%.2f'%(d[k].min(),d[k].mean(),d[k].max()) for k in [(n>a)&(n<=a+200) for a in range(800,2000,200)]),'; no gateway:',(g[q]<0).sum())
a,b=np.polyfit(n[new],g[new],1); print('2. slope on new rings %.5f'%a,', on 120-2000 %.5f offset %.2f'%tuple(np.polyfit(n[q],g[q],1)),'; mean position: slope %.5f'%np.polyfit(n[new],mean[new],1)[0])
for lo in (120,800): k=n>=lo; s=min((np.ptp(g[k]-x*n[k]),x) for x in np.linspace(.715,.728,13001)); print(f'3. narrowest strip from {lo}: {s[0]:.3f} at {s[1]:.5f}')
h=np.diff(g[n>=800]); print('4. moves:',dict(zip(*[x.astype(int).tolist() for x in np.unique(h,return_counts=True)]))); runs=[];c=0
for x in h:
    if x==1: c+=1
    else: runs.append(c); c=0
print('   between stays:',dict(zip(*[x.tolist() for x in np.unique(runs[1:],return_counts=True)])))
gap=np.diff(t); m=n[:-1]
def flat(k): return gap[k]/(np.polyval(np.polyfit(m[k],gap[k]/np.log(m[k]),4),m[k])*np.log(m[k]))-1
def waves(fs,x): return np.stack([w(2*pi*f*x) for f in fs for w in (np.cos,np.sin)],1)
def beats(x,y,count):
    F=np.linspace(0,.5,20001); w=np.hanning(len(x)); E=np.exp(-2j*pi*np.outer(F,x)); fs=[]; r=y
    for _ in range(count): fs.append(F[np.abs(E@(w*r)).argmax()]); W=waves(fs,x); r=y-W@np.linalg.lstsq(W,y,rcond=None)[0]
    return fs,1-r.var()/y.var()
tr=(m>=100)&(m<800); ne=m>=800; rt=flat(tr); rn=flat(ne); print('5. irregularity: %.2f%% before, %.2f%% new'%(100*rt.std(),100*rn.std()))
f2,e2=beats(m[ne],rn,2); f8,e8=beats(m[ne],rn,8); print('   strongest beats, new rings:',' '.join('%.4f'%(1-f) for f in f8),'; first two explain %.0f%%, eight %.0f%%'%(100*e2,100*e8))
f6,_=beats(m[tr],rt,6); co=np.linalg.lstsq(waves(f6,m[tr]),rt,rcond=None)[0]; p=waves(f6,m)@co; print('   six old beats',' '.join('%.4f'%(1-f) for f in f6),': correlation with all new gaps %.2f'%np.corrcoef(p[ne],rn)[0,1],'; by blocks:',' '.join('%.2f'%np.corrcoef(p[(m>=x)&(m<x+200)],rn[(m[ne]>=x)&(m[ne]<x+200)])[0,1] for x in range(800,2000,200)))
B=4*pi*t/N-np.log(N); print('6. mass law B:',' '.join(f'{x}:{B[x-1]:.5f}' for x in (400,800,1000,1200,1400,1600,1800,2000)),'; N/n^2 at 2000: %.4f'%(N[-1]/4e6),', over 2 pi: %.4f'%(N[-1]/4e6/2/pi))
D=A[:,4]; print('7. edge formula false from 124:',int((A[n>=124][:,5]==0).sum()),'; least depth:',' '.join(f'{a+1}-{b}: {D[(n>a)&(n<=b)].min():.0f} (median {np.median(D[(n>a)&(n<=b)]):.0f}, most {D[(n>a)&(n<=b)].max():.0f})' for a,b in ((200,400),(400,800),(800,1600),(1000,2000))))
print('identity: largest relative error from ring 100 %.1e'%np.abs(A[99:,3]/(4*t[99:])-1).max())