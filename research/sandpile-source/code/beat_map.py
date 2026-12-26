"""How much each part of the pile contributes to the two beats (signed shares; this does not show a cause).  [Empirical]

./rings 2000 8 big;  mkdir -p fine;  ./rings 1200 8 fine/x fine;  python3 beat_map.py big fine/x PICTURE.png > ../data/beat_map.txt      (needs numpy, matplotlib)"""
import sys, numpy as np
from math import pi
big,fine,pic=sys.argv[1:]; A=np.genfromtxt(big+'.rings.tsv',skip_header=1)
def smooth(n): X=np.stack([n**2*np.log(n),n**2,n*np.log(n),n,np.log(n),np.ones_like(n)],1); return X/np.abs(X).max(0)
def go(D,n,t,name,f0s,lab):
    X=smooth(n); fl=lambda y:(y-X@np.linalg.lstsq(X/n[:,None],y/n[:,None],rcond=None)[0])/n[:,None]; P=fl(D); T=fl((4*t)[:,None])[:,0]; w=np.hanning(len(n)); print(name,'sum check %.3f'%(np.abs(P.sum(1)-T).max()/np.abs(T).max())); out={}
    for f0 in f0s:
        G=np.linspace(f0-.0015,f0+.0015,301); f=G[np.argmax([abs((T*w*np.exp(-2j*pi*q*n)).sum()) for q in G])]; e=w*np.exp(-2j*pi*f*n); Z=(T*e).sum(); s=((P*e[:,None]).sum(0)*np.conj(Z)).real/abs(Z)**2; out[f0]=s; o=np.argsort(-s)[:10]; print('  beat %.5f:'%f,', '.join('%s %.0f%%'%(lab(i),100*s[i]) for i in o))
    return out
D=np.fromfile(big+'.regions.bin').reshape(-1,301); n=A[:,0]
for a,b in ((100,800),(800,2000)): k=(n>=a)&(n<=b); go(D[k],n[k],A[k,1],f'rings {a}-{b}',(.7219,.7280),lambda i:'(%.3f, %.1f)'%(i//7*.025,i%7*7.5))
F=np.stack([np.fromfile(fine+f'.f{int(m)}',np.float32) for m in range(150,1201)]).astype(float); m=np.arange(150,1201.); k=(n>=150)&(n<=1200); o=go(F,m,A[k,1],'fine, rings 150-1200 (x/n, y/n)',(.7219,.7280),lambda i:'(%.2f, %.2f)'%(i//110*.01,i%110*.01))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import ListedColormap
C=ListedColormap(['#f4f1ea','#a9c8e8','#4a86c5','#12305c','#f28e2b','#e2653a','#b8332e','#7a1420']); r=1200; a=np.fromfile(fine+f'.p{r}',np.uint8).reshape(r+1,r+1); lo,hi,wd=740,900,300
def both(q): return np.concatenate([q[:0:-1],q])
fig,ax=plt.subplots(2,1,figsize=(11,7.9),layout='constrained'); ext=(-wd/r,wd/r,lo/r,hi/r)
ax[0].imshow(both(a[0:wd+1,lo:hi]).T[::-1],cmap=C,vmin=0,vmax=7,interpolation='nearest',extent=ext); ax[0].set_title('The pile at ring 1,200, just below the flat side',loc='left')
for x,y,s,tx,ty in ((0,.7205,'gateway',.0,.744),(.13,.690,'funnel',.13,.655),(-.13,.690,'funnel',-.13,.655)): ax[0].annotate(s,(x,y),(tx,ty),ha='center',fontsize=13,color='#111',bbox=dict(fc='white',ec='#111',boxstyle='round,pad=.3'),arrowprops=dict(arrowstyle='->',color='white',lw=2))
B=o[.7280].reshape(110,110)[:,:27].copy()/2; B[:,0]*=2; im=ax[1].imshow(both(B.T).T[62:75][::-1]*100,cmap='RdBu_r',vmin=-17,vmax=17,interpolation='nearest',extent=(-.265,.265,.615,.745)); ax[1].set_xlim(ext[0],ext[1]); ax[1].set_ylim(ext[2],ext[3]); ax[1].set_title('Share of each place in the 0.7280 beat, rings 150 to 1,200',loc='left'); fig.colorbar(im,ax=ax[1],orientation='horizontal',shrink=.6,label='share of the beat in % (blue: works against it)')
for x in ax: x.set_xlabel('distance from the axis / n'); x.set_ylabel('distance outwards / n')
plt.savefig(pic,dpi=90)
