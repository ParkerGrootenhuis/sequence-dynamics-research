// Register balance in base b from 103: R(n) = R0 + births(left) - exits(right) - wraps, endpoint-free stretch.
#include <bits/stdc++.h>
using namespace std;typedef vector<int> W;
int main(int c,char**v){int b=atoi(v[1]);long N=atol(v[2]);W w={1,0,3},x;long wr=0,bad=0,mx=0;
 auto C=[&](W&w){long s=0;for(size_t i=1;i<w.size();i++)s+=(w[i-1]-w[i]+b)%b;return s;};auto A=[&](W&w){long s=1;for(size_t i=1;i<w.size();i++)s+=w[i-1]<w[i];return s;};
 long c0=C(w);
 for(long n=1;n<=N;n++){int f=w[0];x.clear();for(size_t i=0;i<w.size();){size_t j=i;while(j<w.size()&&w[j]==w[i])j++;if(j==i+1){if(w[i]==b-1){x.push_back(1);x.push_back(0);}else x.push_back(w[i]+1);}i=j;}w.swap(x);
  long c1=C(w);wr+=(c0+(f==b-1)-c1)/b;c0=c1;long R=A(w);mx=max(mx,R);
  long pred=2+n/(b-1)-(n+3)/b-wr; if(R!=pred)bad++;}
 printf("b=%d steps=%ld register-balance failures=%ld max registers=%ld wraps=%ld\n",b,N,bad,mx,wr);}
