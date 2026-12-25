"""Test unrestricted iteration using the measured table of a generated frame."""
from symmetry import *
C,V,*_=build_data(True)
H,G,arr,labels,label=raw_lattice(C,V)
w,F=next(crosses(arr,label))
count=measure(labels,G,F)
count[0]+=len(G)*(len(G)+1)//2
for i in range(6):
    solutions=scan(count)
    m,_,rank=solutions[0]
    assert {x[0] for x in solutions}=={24} and len(solutions)==2**(i+1)-1
    print('extensions',i,'labels',len(count),'states',sum(map(int,count)),'exchangeable hyperplanes',len(solutions),'exception rank',rank)
    count=np.r_[count,np.full(len(count),m)]
