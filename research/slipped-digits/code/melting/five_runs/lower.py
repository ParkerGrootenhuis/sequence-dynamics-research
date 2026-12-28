# FIVE_RUN_TAILS.md, by ChatGPT, 27 December 2026. Section 6: a walk of S + 8 places, for S = 27, 32, ..., 302.
# Reproduce the winning branch using the exact cursor priority.
def witness(S,verbose=False):
 a,b=5,S+3
 V,K='12132','13222'
 v=lambda t:V[(2-t)%5]
 k=lambda t:K[(2-t)%5]
 A={0,S-14,S-12,S-7,S+1,S+3,S+5}
 B={S-12,S-4,S-2,S+3}
 D=[{},{}];L=[{},{}]
 for t in range(-S-30,-3):
  for r in range(2):
   D[r][t]=v(t);L[r][t]=k(t)
 for r,u in enumerate((a,b)):
  for t in range(-3,u-3):D[r][t]=v(t)
 I=[A,B];g=[b,a];depth=[-3,-3];count=0
 while True:
  for r in sorted([0,1],key=lambda r:depth[r]):
   t=depth[r];j=t+g[r]-sum(h<t for h in I[r])
   if t in D[r] and j-S in L[1-r]:break
  else:assert False
  w=D[r][t];c=L[1-r][j-S-1];h=L[1-r][j-S]
  if w==D[r][t-1] or (t-1 not in I[r] and c not in (w,D[r][t-1])):
   assert (depth,r,w,D[r][t-1],c,j-S-1)==([S+9,S+8],1,'2','1','3',8)
   assert count==11
   if verbose:print(S,depth,r,w,D[r][t-1],c,j-S-1)
   return
  if t in I[r]:
   assert c==w and t-1 not in I[r]
   L[r][t]='1';count+=1
  else:
   assert D[1-r][j-1]!=w
   D[1-r][j]=w
   L[r][t]=str(1+(c==w)+(h==w))
  depth[r]+=1
for s in range(27,303,5):witness(s,s in (27,57,302))
