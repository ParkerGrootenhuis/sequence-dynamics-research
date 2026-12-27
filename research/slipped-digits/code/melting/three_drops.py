# SIX_WINDOWS.md, section 5, by ChatGPT. Unchanged but for these lines.  The pattern with three drops.   python3 three_drops.py
"""Three drops, including cyclic past and future. Synthetic quiet strips only."""
assert __debug__
def block(t):
 if t < -1:
  v,w=('00000000','13131313') if t%2 else ('10101010','12121212')
  return v,v,w,0
 if t==-1:return '11111111','00000000','12321232',1
 if t==0:return '11001100','00110011','32123212',1
 if t==1:return '00100010','11101110','12123212',1
 v,w=[('10000111','12132132'),('11101110','13121312'),('11011101','21232121')][(t-2)%3]
 return v,v,w,0
def L(e,i):return 2+int(e[(i+1)%8])-int(e[i%8])
def emit(e,w,i):return int(w[(i-int(e[i%8]))%8])
for t in range(-6,9):
 e,f,w,k=block(t)
 h,j,_,_=block(t+1)
 for i in range(8):
  assert w[i]!=w[i-1]
  assert emit(e,w,i)==L(h,i)
  assert emit(f,w,i)==L(j,i-k)
 print(t,*[''.join(str(L(v,i)) for i in range(8)) for v in (e,f)],k)
 if t==0:assert sum(L(e,i)!=L(f,i) for i in range(8))==4
# Position checks for disjoint bands. X text alternates, Y is opposite.
for width in (8,256,4096):
 S=4*width+500
 x=2*S
 a=b=4
 d=1
 y=x+b+d
 schedules=[[1,3,5,7] for _ in range(2)]
 bands=[]
 for t in range(-12,13):
  e,f,w,k=block(t)
  assert y-b-x==d and (a+b)%8==0
  bands.append((t,x,y,a,b,d))
  for p,inc in [(t%2,k),(1-t%2,7*k)]:
   schedules[p].extend(x+width+60+2*i for i in range(inc))
  x,y=x+S-a,y+S-b
  a,b=b+7*k,a+k
  d-=k
 assert sum(map(len,schedules))==32
 for t,x,y,a,b,d in bands:
  for i in (-width-40,0,width+40):
   assert sum(j<=x+i for j in schedules[t%2])==a
   assert sum(j<=y+i for j in schedules[1-t%2])==b
  e,f,w,k=block(t)
  for i in range(-width,width):
   assert w[i%8]==w[(x+i-a-(y-d))%8]
   assert w[i%8]==w[(y-d+i-b-x)%8]
 # Separate literal check. Store by text and absolute group number.
 rows=[{},{}]
 for t,x,y,a,b,d in bands:
  e,f,w,k=block(t)
  for p,start,q,bits in ((t%2,x,a,e),(1-t%2,y-d,b,f)):
   for i in range(-width-40,width+41):
    n=start+i
    assert n not in rows[p]
    rows[p][n]=(int(w[i%8]),L(bits,i),int(bits[i%8]))
 for t,x,y,a,b,d in bands[:-1]:
  for p,start in ((t%2,x),(1-t%2,y-d)):
   for n in range(start-width,start+width):
    w,L0,bit=rows[p][n]
    j=n-sum(m<=n for m in schedules[p])
    assert rows[1-p][j][0]==w
    assert rows[1-p][S+j][1]==rows[p][n-bit][0]
    # Every group containing a digit writes L0-1 counts.
    for c in range(j+bit,j+bit+L0-1):
     assert rows[1-p][S+c][1]==w
print('absolute group checks passed')
