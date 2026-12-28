// Right sides that never form the wall? Look for those where EVERY column repeats with time period P.
// Pairs of neighbouring columns: (u,v) -> (left(u,v),u) is a map on finitely many pairs, so (c,w) extends
// to the right for ever inside period P exactly when it lies on a cycle of this map.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <functional>
#include <algorithm>
using namespace std; typedef uint32_t u;
int main(int a,char**V){ int P=atoi(V[1]); u F=P==32?~0u:(1u<<P)-1; long cap=atol(V[2]);
  auto nx=[&](u x){return ((x>>1)|(x<<(P-1)))&F;};            // bit t = time t; nx = one step later
  for(const char*C:{"0001","0011","0111"}){ u c=0; for(int t=0;t<P;t++) if(C[t%4]=='1') c|=1u<<t;
    auto compat=[&](u l,u x){ return ((nx(x)^l^F)&x)==0?true:false; };   // x=1 now => next = NOT l
    // DFS over right neighbours to a small depth prunes hopeless w
    function<void(u,int,u,function<bool(u)>)> dummy;
    vector<u> cand; { // words w with w(t)=1 => w(t+1)=!c(t)
      function<void(int,u)> go=[&](int t,u w){ if(t==P){ if(((nx(w)^c^F)&w)==0) cand.push_back(w); return; }
        for(u b=0;b<2;b++){ if(t&&(w>>(t-1)&1)&&b==(c>>(t-1)&1)) continue; go(t+1,w|b<<t);} }; go(0,0); }
    long on=0,und=0; printf("P=%d centre %s: %zu candidate columns;",P,C,cand.size());
    vector<pair<u,long>> hit;
    #pragma omp parallel for schedule(dynamic)
    for(long i=0;i<(long)cand.size();i++){ u x=c,y=cand[i]; u tx=x,ty=y; long n=0,pw=1,lam=0; bool ret=false,cyc=false;
      while(n<cap){ u z=nx(x)^(x|y); y=x; x=z; n++; lam++; if(x==c&&y==cand[i]){ret=true;break;} if(x==tx&&y==ty){cyc=true;break;} if(lam==pw){tx=x;ty=y;pw*=2;lam=0;} }
      #pragma omp critical
      { if(ret){on++; hit.push_back({cand[i],n});} else if(!cyc) und++; } }
    sort(hit.begin(),hit.end());
    printf(" on a cycle %ld, undecided %ld\n",on,und);
    for(size_t k=0;k<hit.size()&&k<6;k++){ printf("    column 1 = "); for(int t=0;t<P;t++) putchar('0'+(hit[k].first>>t&1)); printf("  pattern repeats every %ld columns\n",hit[k].second); }
    fflush(stdout); } }
