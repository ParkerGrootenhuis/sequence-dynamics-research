// Look for right sides that stay irregular as long as possible: beam search, adding 2 cells at a time at the far end.
// time = last step at which column 1 differs from 8 steps before; quiet = longest regular stretch before that.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std; typedef unsigned __int128 R; typedef uint64_t U;
struct A{ R r; int f,t,q; };
int main(int a,char**v){ const char*C=v[1]; int BE=atoi(v[2]),WM=atoi(v[3]),T=atoi(v[4]);
  auto ev=[&](A&z,int w0){ static thread_local vector<U> x; x.assign((w0+T)/64+4,0); x[0]=(U)z.r; x[1]=(U)(z.r>>64); int last=0,q=0; U h=0;
    for(int t=0;t<T;t++){ U b=x[0]&1; if(t>=8&&((h>>7)&1)!=b){ q=max(q,t-last); last=t; } h=h<<1|b; if(t-last>1500) break;
      int w=min((w0+t)/64+1,(T-t)/64+2); U car=C[(z.f+t)&3]-'0'; for(int k=0;k<=w;k++){U o=x[k]; x[k]=(o<<1|car)^(o|o>>1|x[k+1]<<63); car=o>>63;} }
    z.t=last; z.q=q; };
  vector<A> P; for(int r=0;r<256;r++) for(int f=0;f<4;f++) P.push_back({(R)r,f,0,0});
  for(int w=8;w<=WM;w+=2){ if(w>8){ vector<A> Q; for(auto&z:P) for(int e=0;e<4;e++) Q.push_back({z.r|((R)e<<(w-2)),z.f,0,0}); P.swap(Q);}
    #pragma omp parallel for schedule(dynamic,8)
    for(size_t i=0;i<P.size();i++) ev(P[i],w);
    sort(P.begin(),P.end(),[](const A&x,const A&y){return x.t>y.t;}); if((int)P.size()>BE) P.resize(BE);
    if(w%12==8) printf("%s width %3d best time %6d (quiet at most %d), 100th best %d\n",C,w,P[0].t,P[0].q,P[min((size_t)99,P.size()-1)].t),fflush(stdout); } }
