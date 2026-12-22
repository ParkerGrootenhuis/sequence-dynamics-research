// Pure linear register chain at sweep level (fusions ignored), from the real state.
// Exact fusion test: the solver's step-by-step window around every flagged pair.
#include "core.h"
int main(){for(int s=0;s<10;s++)for(int i=0;i<12;i++)MB[s]|=(u128)1<<(10*i+s);
 W w={1};for(int i=0;i<1000;i++)w=literal(w);static S s;load(s,w);s.t=1000;nextref=~0ull;
 for(u64 T:{10000000ull,123456780ull,987654320ull,1999999990ull}){
  run(s,T);int K=s.n;vector<u16>x(s.x,s.x+K+1),d(s.d,s.d+K+1);x[K]=0;d[K]=0;static S r;r=s;
  int agree=K,first=-1,firstat=-1;vector<int>hits;
  for(int q=1;q<=1024;q++){
   // exact fusion check on the present pure state
   for(int j=1;j<K;j++){u16 a=x[j],rr=x[j-1],u=a-1,vv=u-1;bool h=rr<=(u16)(a^u)||(u16)((vv&~u)|rr)==1023;if(!h)continue;
     int lo=max(1,j-3);if(lo+6>K)break;u128 A=0,D=0;for(int i=5;i>=0;i--){A=A<<10|x[lo+i];D=D<<10|d[lo+i];}
     int wr=0;int m=window(A,D,6,x[lo-1]>>9&1,wr);if(m<0||wr>0){if(first<0||j<first){first=j;firstat=q;}hits.push_back(j);break;}}
   vector<u16>y(K+1);for(int j=0;j<K;j++){u16 f=x[j]^(j?x[j-1]>>9:0);y[j]=(f^(f<<1))&1023;}
   doom(x.data(),d.data(),K);x=y;x.push_back(0);x.resize(K+1);
   run(r,r.t+10);int m=0;while(m<K&&r.x[m]==x[m])m++;agree=min(agree,m);}
  sort(hits.begin(),hits.end());
  printf("step %llu, %d lanes: real run matches the pure engine on lanes 0..%d for 1024 sweeps. Pure engine's lowest fusion: lane %d (first at sweep %d)\n",(unsigned long long)T,K,agree-1,first,firstat);}
}
