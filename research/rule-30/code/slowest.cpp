// Finite right sides that take longest to settle: last step at which column 1 differs from 8 steps before.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std; typedef uint64_t U;
int main(int a,char**v){ int B=atoi(v[1]),T=atoi(v[2]); for(const char*C:{"0001","0011","0111"}){
  vector<int> L((size_t)4<<B);
  #pragma omp parallel for schedule(dynamic,256)
  for(long i=0;i<(long)L.size();i++){ U x[80]={0}; x[0]=i>>2; int f=i&3,last=0; U h=0;
    for(int t=0;t<T;t++){ U b=x[0]&1; if(t>=8&&((h>>7)&1)!=b) last=t; h=h<<1|b;
      int w=min((B+t)/64+1,min(78,(T-t)/64+1)); U car=C[(f+t)&3]-'0'; for(int k=0;k<=w;k++){U o=x[k]; x[k]=(o<<1|car)^(o|o>>1|x[k+1]<<63); car=o>>63;} }
    L[i]=last; }
  printf("%s: %zu cases; share still unsettled after",C,L.size()); for(int s=100;s<=1500;s+=200) printf(" %d: %.6f",s,(double)count_if(L.begin(),L.end(),[&](int z){return z>s;})/L.size());
  printf("\n   slowest right side by width:"); for(int b=2;b<=B;b+=2){ size_t j=max_element(L.begin(),L.begin()+((size_t)4<<b))-L.begin(); printf(" %d:%d",b,L[j]); }
  printf("  still changing near the end: %ld\n",(long)count_if(L.begin(),L.end(),[&](int z){return z>T-200;})); fflush(stdout);} }
