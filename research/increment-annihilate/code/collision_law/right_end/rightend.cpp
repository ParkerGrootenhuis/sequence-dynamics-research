// Right end in the sweep frame (every 10 steps). Lane 0 = rightmost register.
#include "core.h"
int main(int c,char**v){for(int s=0;s<10;s++)for(int i=0;i<12;i++)MB[s]|=(u128)1<<(10*i+s);
 u64 burn=atoll(v[1]),sweeps=atoll(v[2]);const int K=40;
 W w={1};for(int i=0;i<1000;i++)w=literal(w);static S s;load(s,w);s.t=1000;nextref=~0ull;
 run(s,burn);
 vector<array<u16,K>> X(sweeps),Dm(sweeps);vector<int> lowbad(sweeps);
 int minbad=999;vector<long> badcount(K+1,0);
 for(u64 q=0;q<sweeps;q++){array<u16,K> a{},d{};for(int j=0;j<K&&j<s.n;j++){a[j]=s.x[j];d[j]=s.d[j];}X[q]=a;Dm[q]=d;
  run(s,s.t+10);
  // lowest lane whose new value differs from the linear prediction
  int lb=K;for(int j=0;j<K&&j<s.n;j++){u16 f=a[j]^(j?a[j-1]>>9:0);u16 p=(f^(f<<1))&1023;if(p!=s.x[j]){lb=j;break;}}
  lowbad[q]=lb;badcount[lb]++;minbad=min(minbad,lb);}
 printf("sweeps %llu from step %llu. Lowest lane ever hit by a nonlinear event: %d\n",(unsigned long long)sweeps,(unsigned long long)burn,minbad);
 printf("nonlinear events by lowest affected lane:");for(int j=0;j<=K;j++)if(badcount[j])printf(" %d:%ld",j,badcount[j]);puts("");
 auto per=[&](auto get,u64 maxp)->long{for(u64 p=1;p<=maxp;p++){bool ok=true;for(u64 q=p;q<sweeps&&ok;q++)ok=get(q)==get(q-p);if(ok)return p;}return -1;};
 printf("lane: period of lane (sweeps) | period of its input bit | doubled? | period of lanes 0..j | doomed digits ever\n");
 long pin=1;
 for(int j=0;j<K;j++){
  long pj=per([&](u64 q){return X[q][j];},20000);
  long pi=j?per([&](u64 q){return (X[q][j-1]>>9)&1;},20000):1;
  long pall=per([&](u64 q){u64 h=0;for(int i=0;i<=j;i++)h=h*1000003+X[q][i]*2+Dm[q][i]*7;return h;},20000);
  int dd=0;for(u64 q=0;q<sweeps;q++)dd|=Dm[q][j];
  printf("%2d: %6ld | %6ld | %s | %6ld | %s\n",j,pj,pi,pj<0||pi<0?"?":pj==pi?"same":pj==2*pi?"x2":"other",pall,dd?"yes":"no");
  if(pj<0)break;}
}
