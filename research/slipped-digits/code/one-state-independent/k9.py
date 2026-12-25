# Length 9: full split for the digit targets, simple bound |quadratic part| <= (two-sided average of |T(.,v)|) * b_9 for the count targets.
import numpy as np, pickle, time
import fast2
from fast import F
class Fq(F):
    def quad(s,Z,want_nk=True):
        if Z.shape[0]<800 and Z.shape[0] in full: return F.quad(s,Z,want_nk)
        s.Zc=np.ascontiguousarray(Z[:,:s.nc]); s.Zd=np.ascontiguousarray(Z[:,s.nc:]); f=np.array([np.abs(s.T4(Z,[j],[1.])).sum(0) for j in range(s.nd)]); z=np.zeros((1,s.nc1)); return f,0.,z,0.
full={768,384}      # rows of b_9 and b_8
fast2.F=Fq
if __name__=='__main__':
    fast2.run(9,['b9','b8','a8','a7'],modes=('max',),its=6,reg=1e-3)
