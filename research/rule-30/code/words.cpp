// How many different sequences can column 1 show in n steps, over EVERY right side, for a given centre column?
// Column 1 for n steps depends on cells 1..n only, so all 2^n right sides are run, 64 at a time.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
using namespace std; typedef uint64_t U;
static const U M[6]={0xAAAAAAAAAAAAAAAAull,0xCCCCCCCCCCCCCCCCull,0xF0F0F0F0F0F0F0F0ull,0xFF00FF00FF00FF00ull,0xFFFF0000FFFF0000ull,0xFFFFFFFF00000000ull};
int main(int c,char**v){ int n=atoi(v[1]);
  for(int k=2;k<c;k++){ const char*C=v[k];int p=strlen(C);
    vector<U> S(1ull<<(n-6),0);              // word: first step = highest bit
    #pragma omp parallel for schedule(static)
    for(long long w=0;w<(1ll<<(n-6));w++){ U x[40],o[40]; for(int i=0;i<n;i++) x[i]= i<6?M[i]:(w>>(i-6)&1?~0ull:0);
      for(int t=0;t<n;t++){ o[t]=x[0]; U l=C[t%p]=='1'?~0ull:0; for(int i=0;i<n-1-t;i++){ U z=x[i]; x[i]=l^(z|x[i+1]); l=z; } }
      for(int j=0;j<64;j++){ U q=0; for(int t=0;t<n;t++) q=q<<1|(o[t]>>j&1);
        U b=1ull<<(q&63); if(!(__atomic_load_n(&S[q>>6],__ATOMIC_RELAXED)&b)) __atomic_fetch_or(&S[q>>6],b,__ATOMIC_RELAXED); } }
    vector<U> N(n+1,0); vector<char> dummy;
    { vector<uint32_t> cur; for(U i=0;i<S.size();i++) for(U z=S[i];z;z&=z-1) cur.push_back(i<<6|__builtin_ctzll(z));
      for(int m=n;m>=1;m--){ N[m]=cur.size(); size_t j=0; for(auto q:cur){ uint32_t h=q>>1; if(!j||cur[j-1]!=h) cur[j++]=h; } cur.resize(j);} }
    printf("%-5s",C); for(int m=1;m<=n;m++) printf(" %llu",(unsigned long long)N[m]); printf("   last ratio %.3f, 4-step ratio %.3f\n",(double)N[n]/N[n-1],(double)N[n]/N[n-4]); fflush(stdout); } }
