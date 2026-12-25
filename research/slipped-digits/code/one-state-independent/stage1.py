# Stage 1 (lengths 4-7, least-squares split, averages by linear programming) from the published start; saves the box. Usage: stage1.py margin
from system import *
mg=float(sys.argv[1]); Kmax=7
a={n:2. for n in range(1,40)}; b={n:2. for n in range(1,40)}; a.update({1:.0112,2:.0464}); b.update({1:.0042,2:.0083,3:.0181}); dl=.00101
jobs=[(K,kd,n,mu) for K in range(4,Kmax+1) for kd in 'ab' for n in range(1,K+(kd=='b')) for mu in ((1e-2,1e-3) if K<7 else (1e-3,))]
if __name__=='__main__':
    with Pool(2) as pool:
        tabs=pool.map(build,jobs,chunksize=4)
        for rd in range(12):
            ev=pool.map(evaluate,[(o,a[o.K-2]) for o in tabs],chunksize=2); old=dict(a)
            for it in range(400):
                p=(dict(a),dict(b),dl)
                for r in ev:
                    v=bound(r,a,b,dl,mg); q=a if r['kind']=='a' else b; q[r['n']]=min(q[r['n']],v)
                for n in range(30,1,-1): a[n-1]=min(a[n-1],a[n]); b[n-1]=min(b[n-1],b[n])
                dl=min(dl,mg*(.162*a[1]+.42*b[1]+a[1]*b[1]))
                if (a,b,dl)==p: break
            if rd>1 and all(old[n]-a[n]<1e-3*a[n] for n in a): break
    up=lambda x:x*1.001
    pickle.dump(dict(a={n:up(a[n]) for n in range(1,7)},b={n:up(b[n]) for n in range(1,8)},dl=up(dl)),open(f'stage1_{mg:g}.pkl','wb'))
    print(f'margin {mg}: |dlam|<={dl:.2e}  a',' '.join(f'{n}:{a[n]:.3g}' for n in range(1,8)),' b',' '.join(f'{n}:{b[n]:.3g}' for n in range(1,8)),flush=True)
