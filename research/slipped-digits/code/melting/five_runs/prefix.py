# FIVE_RUN_TAILS.md, by ChatGPT, 27 December 2026. Section 5: at most two insertions at the beginning.
from uniform import pre,tails
assert len(list(tails()))==20
for V,K in tails():
 for p,r,b in pre(V,K):
  assert r<=2
  if r==2 and not b:
   assert K[(p+3+r)%5] not in (V[p],V[(p+1)%5])
print('ok')
