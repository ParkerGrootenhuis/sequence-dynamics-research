import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'checkpoint04'))
from mixing import *
from collections import Counter
B=Algebra();enc,sg,ph=frame_adapt(B);e=axis128(B);W=walsh_coefficients(B,e,0)
for x in [0,1,2,3]+[k for k in range(2,4096,2) if len(B.byshift[k])==64][:2]+[k for k in range(2,4096,2) if not B.byshift[k]][:2]:
    keys,Q,d=tau_block(B,e,W,x)
    print('x',x,'count',len(keys),'den',d)
    print('columns by type and nnz',Counter((k[0],tuple(sorted(Counter(keys[i][0] for i in np.flatnonzero(Q[:,j])).items()))) for j,k in enumerate(keys)))
    for j in ([0,1,2,23,24,25,50,299,300,301,302,303,304,305,306,307,308,852,853,854] if x==0 else [0,1,2,3,4,7,24,25,63,64,65,66,67,68,69,70,71,72,86,87]):
        if j<len(keys):
            k=keys[j];w=B.shell[k[1]] if k[0]==1 else None
            print('  ',k,'shell',w, '->',[(keys[i],int(Q[i,j])) for i in np.flatnonzero(Q[:,j])][:12])
