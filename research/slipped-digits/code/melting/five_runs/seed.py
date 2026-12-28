# FIVE_RUN_TAILS.md, by ChatGPT, 27 December 2026. Section 5: the digits that are given beyond place S.
from uniform import tails
def run(V,K,N,D,e):
 z=N+D;s=z+e;h=e+D
 if h<43 or s%5!=2:return
 def k(i):return K[-i%5]
 def v(i):return V[-i%5]
 L=[];E=[];B=[];Y=[];U=[]
 cap=min(z+29,s+9)
 def go(i,u,r,b):
  if i>=cap: return True
  t=i-u
  if t>=z and t-z==len(B):
   w=v(t+h) if t<s else E[t-s]
   j=t-N-r
   assert 0<=j<len(L)
   c=L[j-1] if j else k(-1)
   prev=Y[-1] if Y else v(t+h-1)
   if w==prev or (b and w==(Y[-2] if len(Y)>1 else v(t+h-2))) or (not b and c not in (w,prev)):return
   Y.append(w)
   for ins in (0,1):
    if ins and (b or c!=w):continue
    B.append('1' if ins else str(1+(c==w)+(L[j]==w)))
    if go(i,u,r+ins,ins):return True
    B.pop()
   Y.pop()
   return
  w=v(i)
  c=B[t-z-1] if t>z else k(t+h-1)
  f=B[t-z] if t>=z else k(t+h)
  prev=i>0 and i-1 in U
  if (prev and w==v(i-2)) or (not prev and c not in (w,v(i-1))):return
  for ins in (0,1):
   if ins and (prev or c!=w or u>=e):continue
   if not i and not ins:continue
   (U if ins else E).append(i if ins else w)
   L.append('1' if ins else str(1+(c==w)+(f==w)))
   if go(i+1,u+ins,r,b):return True
   L.pop();(U if ins else E).pop()
 if go(0,0,0,0):return (V,K,N,D,e,U,B)
if __name__=='__main__':
 for V,K in tails():
  for n in range(4,50,5):
   for d in range(1,60):
    for e in range(1,51):
     x=run(V,K,n,d,e)
     if x:raise AssertionError(x)
 print('ok')
