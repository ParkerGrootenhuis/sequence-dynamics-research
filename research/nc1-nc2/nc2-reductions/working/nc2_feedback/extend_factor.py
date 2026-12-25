from cover_factor import *
import random

def trfactor(A,fn):
 U,V=fn(transpose(A));return transpose(V,len(A)),transpose(U,len(V))
def loadrows(A):return [{int(i):int(k) for i,k in r.items()} for r in A]

def main():
 g=json.load(open(D/'positive_cover_factorization.json'));A=loadrows(g['edges']);w=g['weights'];init={int(i):k for i,k in g['initial'].items()};history=g['factors'];prefix=g['prefix'];shift=g['shift'];best=len(A);stale=0;print('start',shift,len(A),flush=True)
 for r in range(50):
  candidates=[('columns',factor(A,'cols')),('rows',factorrow(A)),('cover-row',cover(A)),('cover-col',cover(A,True)),('row-sub',row_sub(A)),('col-sub',trfactor(A,row_sub)),('trans-cover-row',trfactor(A,cover)),('trans-cover-col',trfactor(A,lambda a:cover(a,True)))]
  opts=[]
  for name,(U,V) in candidates:
   if len(V)>len(A):continue
   B=mul(V,U)
   if len(V)==len(A) and B==A:continue
   if len(V)==len(A) and sum(map(len,B))>min(40000,1.5*sum(map(len,A))):continue
   opts.append((name,U,V,B))
  if not opts:break
  opts.sort(key=lambda x:(len(x[2]),sum(map(len,x[3]))))
  # A same-size move can alter the sparse representation; occasionally choose alternative direction.
  if len(opts[0][2])==len(A) and stale>1:
   name,U,V,B=opts[stale%len(opts)]
  else:name,U,V,B=opts[0]
  assert mul(U,V)==A
  prefix.append(sum(k*w[i] for i,k in init.items()));init=mul([init],U)[0];w=vec(V,w);history.append({'method':name,'U':U,'V':V});shift+=1;A=B
  if len(A)<best:
   stale=0;best=len(A);print('shift',shift,'method',name,'dim',len(A),'edges',sum(map(len,A)),flush=True)
   json.dump({'source':g['source'],'shift':shift,'prefix':prefix,'weights':w,'initial':init,'edges':A,'factors':history},open(D/'positive_extended_factorization.json','w'),separators=(',',':'))
  else:
   stale+=1
   if stale>=8:break
 print('best',best,'ending shift',shift,flush=True)
if __name__=='__main__':main()
