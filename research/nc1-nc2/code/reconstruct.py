from pathlib import Path
import json
D=Path(__file__).parent
for s in (1,2):
 for name in ('full','core'):
  a=None;M=1
  for row in open(D/f'bm{s}_{name}.out'):
   p,n,*b=map(int,row.split());assert len(b)==n+1
   if a is None:a=[0]*len(b)
   assert len(a)==len(b)
   inv=pow(M,-1,p);a=[x+M*((y-x)*inv%p) for x,y in zip(a,b)];M*=p
  a=[x if 2*x<=M else x-M for x in a]
  print(s,name,'degree',len(a)-1,'maxabs',max(map(abs,a)),'nonzero',sum(x!=0 for x in a),'trailingzeros',next(i for i,x in enumerate(reversed(a)) if x), 'ends',a[:8],a[-8:],flush=True)
  (D/f'poly{s}_{name}.json').write_text(json.dumps(a))
  with open(D/f'poly{s}_{name}.csv','w') as f:
   f.write('degree,coefficient\n');f.writelines(f'{n-i},{x}\n' for i,x in enumerate(a))
