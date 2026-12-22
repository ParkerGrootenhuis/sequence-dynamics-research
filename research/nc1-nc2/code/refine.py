"""Certify the refined Perron-root brackets with integer Horner arithmetic."""
import json
from pathlib import Path
D=Path(__file__).resolve().parent
roots={1:(1422928778675,1422928778677,14229287786760532396523537),2:(1486343964363,1486343964364,14863439643631055840489708)}
for s,(lo,hi,L) in roots.items():
 a=json.loads((D/f'rem{s}.json').read_text());n=len(a)-1
 # Interval Horner evaluation of derivative over original Perron bracket.
 b=[c*(n-i) for i,c in enumerate(a[:-1])];v=w=b[0];q=1
 for c in b[1:]:
  q*=10**12
  v,w=v*(lo if v>=0 else hi)+c*q,w*(hi if w>=0 else lo)+c*q
 assert v>0 and w>=v
 # Refined interval lies in original bracket; derivative strictly positive there.
 assert lo*10**13<=L<L+1<=hi*10**13
 def eval_at(k):
  v=a[0];q=1
  for c in a[1:]:q*=10**25;v=v*k+c*q
  return v
 assert eval_at(L)<0<eval_at(L+1)
 print(f'PASS NC{s}: unique Perron root in [{L}/10^25, {L+1}/10^25]')
