import json,sys
cs=json.load(open(sys.argv[1]));f=sum((c%2)<<i for i,c in enumerate(cs[::-1]))
def mod(a,b):
 while a.bit_length()>=b.bit_length(): a^=b<<(a.bit_length()-b.bit_length())
 return a
def gcd(a,b):
 while b:a,b=b,mod(a,b)
 return a
def div(a,b):
 q=0
 while a.bit_length()>=b.bit_length():
  i=a.bit_length()-b.bit_length();q^=1<<i;a^=b<<i
 assert a==0
 return q
sqtab=[sum(((b>>j)&1)<<(2*j) for j in range(8)) for b in range(256)]
def sq(a):return int.from_bytes(b''.join(sqtab[b].to_bytes(2,'little') for b in a.to_bytes((a.bit_length()+7)//8,'little')),'little')
if gcd(f,sum(((f>>i)&1)<<(i-1) for i in range(1,f.bit_length(),2)))!=1:print('not squarefree');sys.exit()
v=f;x=2;d=0;ds=[]
while 2*(d+1)<=v.bit_length()-1:
 d+=1;x=mod(sq(x),v);g=gcd(v,x^2)
 if g!=1:
  k=(g.bit_length()-1)//d;assert k*d==g.bit_length()-1;ds += [d]*k;v=div(v,g);x=mod(x,v);print(d,k,flush=True)
print('remaining degree',v.bit_length()-1)
