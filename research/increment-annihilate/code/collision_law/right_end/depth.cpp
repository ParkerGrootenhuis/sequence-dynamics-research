// Lowest disturbed register per sweep, counted from step 100,000 on; also digits held by lanes 0..10.
#include "core.h"
int main(int c,char**v){for(int s=0;s<10;s++)for(int i=0;i<12;i++)MB[s]|=(u128)1<<(10*i+s);
 u64 N=atoll(v[1]);W w={1};for(int i=0;i<1000;i++)w=literal(w);static S s;load(s,w);s.t=1000;nextref=~0ull;run(s,100000);
 vector<u64>H(200,0),Lt(200,0);u16 a[CAP];double dig=0;u64 sw=0;
 while(s.t<N){int n=s.n;memcpy(a,s.x,2*(n+1));run(s,s.t+10);sw++;for(int j=0;j<=10;j++)dig+=__builtin_popcount(s.x[j]);
  int lb=199;for(int j=0;j<n&&j<s.n;j++){u16 f=a[j]^(j?a[j-1]>>9:0);if(((f^(f<<1))&1023)!=s.x[j]){lb=j;break;}}H[lb]++;Lt[lb]=s.t;}
 printf("sweeps %llu (steps 100000..%llu); mean digits in lanes 0..10: %.1f\n",(unsigned long long)sw,(unsigned long long)N,dig/sw);
 for(int j=0;j<45;j++)if(H[j])printf("lane %d (register %d): %llu, last at step %llu\n",j,j+1,(unsigned long long)H[j],(unsigned long long)Lt[j]);}
