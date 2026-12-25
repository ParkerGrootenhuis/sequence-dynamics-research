"""Independent literal replay for the mixed certificate."""
import mixed # set BASE before importing replay
from replay import *

def run():
 rows=json.load(open('mixed_leaves.json'));rng=random.Random(4101);stats=Counter();miss=[];witnesses=[]
 for i,row in enumerate(rows):
  u=witness(row,rng)
  if u is None:miss.append(i);continue
  witnesses.append((i,u))
  for offset in (0,10**100):
   v=tuple(x+offset for x in u)
   if not all(ev(b,v)==0 for b in row['eq']) or not all(ev(b,v)!=0 for b in row['ne']):continue
   w=(-10**210,1,11)+enc(row['trace'][0],v)+(1,11,-10**210-1)
   for t,expected in enumerate(row['trace']):
    assert w[3:-3]==enc(expected,v),(i,t,w,enc(expected,v))
    assert w[1:3]==(1,11-t) and w[-3:-1]==(1,11-t)
    if t<row['t']:w=step(w);stats['literal_steps']+=1
   stats['assignments']+=1
   if max(v)>10**90:stats['large_assignments']+=1
  stats['leaves']+=1
 for i in miss:
  assert any((g:=reduce(gcd,map(abs,b[:-1]),0)) and b[-1]%g for b in rows[i]['eq']),i
 print('PASS',dict(stats),'integer-infeasible leaves',miss)
 json.dump(witnesses,open('mixed_witnesses.json','w'),separators=(',',':'))
if __name__=='__main__':run()
