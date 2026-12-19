from pathlib import Path
import sys,json
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
R=Path(__file__).resolve().parents[1];S=Path(__file__).parent
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19'),str(S)]
from geometry_collisions import native
from companion_balance import code
arr,labels,G,J,den,m,label,det=native(4,3,5)
field,BB,CC=code(4,3,5);bits=lambda b:tuple(v for x in b for v in (x&1,x>>1))
gs=[bits(field.scale(a,b)) for b in BB for a in (1,2)]
H=hermite_normal_form(Matrix.hstack(2*Matrix.eye(12),Matrix(gs).T))
Hi=H.inv();W=np.kron(np.eye(6,dtype=np.int64),np.array([[0,-1],[1,-1]],np.int64))
Id=np.eye(12,dtype=np.int64)
success=[]
# Orthogonal rotation in the complex line through a shortest vector
# by ω, -ω, or negative identity; verify actual lattice preservation.
for v in arr:
    B=np.array([v,W@v]).T
    Bm=Matrix(B.tolist());Jm=Matrix(J.tolist());P=Bm*(Bm.T*Jm*Bm).inv()*Bm.T*Jm
    for T0 in (W,-W,-Id):
        T=Matrix(Id.tolist())+Matrix((T0-Id).tolist())*P
        U=Hi*T*H
        if all(x.q==1 for x in U):
            assert abs(U.det())==1
            success.append((v.tolist(),T.tolist()))
            break
print('integral complex-line rotations',len(success),'of',len(arr),flush=True)
if success:print('first example',success[0],flush=True)
