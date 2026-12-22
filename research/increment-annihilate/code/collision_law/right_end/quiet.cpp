// Find stretches where lanes 0..15 update linearly, then measure lane periods there.
#include "core.h"
int main(){for(int s=0;s<10;s++)for(int i=0;i<12;i++)MB[s]|=(u128)1<<(10*i+s);
 W w={1};for(int i=0;i<1000;i++)w=literal(w);static S s;load(s,w);s.t=1000;nextref=~0ull;run(s,10000000);
 const int K=16,WIN=1600;deque<array<u16,K>>buf;int found=0;u16 a[CAP];
 while(found<5&&s.t<3000000000ull){int n=s.n;memcpy(a,s.x,2*(n+1));array<u16,K> r{};for(int j=0;j<K;j++)r[j]=s.x[j];run(s,s.t+10);
  int lb=99;for(int j=0;j<K;j++){u16 f=a[j]^(j?a[j-1]>>9:0);if(((f^(f<<1))&1023)!=s.x[j]){lb=j;break;}}
  if(lb<K){buf.clear();continue;}buf.push_back(r);
  if((int)buf.size()==WIN){found++;printf("quiet window ending at step %llu. Period of lanes 0..j (sweeps), predicted 2^ceil(log2(10(j+1))):\n ",(unsigned long long)s.t);
   for(int j=0;j<K;j++){int P=-1;for(int p=1;p<WIN/2&&P<0;p++){bool ok=true;for(int q=p;q<WIN&&ok;q++)for(int i=0;i<=j&&ok;i++)ok=buf[q][i]==buf[q-p][i];if(ok)P=p;}
    int pred=1;while(pred<10*(j+1))pred*=2;printf(" %d:%d%s",j,P,P==pred?"":"(!)");}puts("");buf.clear();}}
}
