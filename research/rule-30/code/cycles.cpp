// Is there an infinite right side for which column 1 never gets period 4 or 8? Look among those where every column
// has time period P. Walk to the right: given neighbouring columns (u,v), the next column w must satisfy
// v(t+1) = u(t) XOR (v(t) OR w(t)) for all t mod P. Going left is a map, so (c,v) belongs to a pattern that
// extends for ever exactly if the walk can come back to (c,v) itself. Depth-first, with a cap on the nodes.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std; typedef uint32_t u; typedef uint64_t U;
int P; u F; static inline u nx(u x){return ((x>>1)|(x<<(P-1)))&F;} static inline u pv(u x){return ((x<<1)|(x>>(P-1)))&F;}
// words w with: w=val on mask fix; and w(t)=1 => w(t+1) = NOT v(t)
static void ext(u v,u fix,u val,vector<u>&out){ out.clear();
  struct Q{int t;u w;}; static thread_local vector<Q> s; s.clear(); s.push_back({0,0});
  while(!s.empty()){ Q q=s.back(); s.pop_back(); if(q.t==P){ if(!((nx(q.w)^v^F)&q.w)) out.push_back(q.w); continue; }
    for(u b=0;b<2;b++){ if((fix>>q.t&1)&&(val>>q.t&1)!=b) continue; if(q.t&&(q.w>>(q.t-1)&1)&&b==(v>>(q.t-1)&1)) continue; s.push_back({q.t+1,q.w|b<<q.t}); } } }
int main(int a,char**V){ P=atoi(V[1]); F=(P==32?~0u:(1u<<P)-1); U cap=atof(V[2]);
  for(const char*C:{"0001","0011","0111"}){ u c=0; for(int t=0;t<P;t++) if(C[t%4]=='1') c|=1u<<t; vector<u> cand; ext(c,0,0,cand);
    // one representative under shifts by 4
    vector<u> rep; for(u v:cand){ u x=v; bool mn=true; for(int k=4;k<P;k+=4){ for(int i=0;i<4;i++) x=nx(x); if(x<v) mn=false; } if(mn) rep.push_back(v); }
    vector<pair<u,U>> hit; long capped=0; U maxn=0;
    #pragma omp parallel for schedule(dynamic,1)
    for(long i=0;i<(long)rep.size();i++){ u v0=rep[i]; struct N{u a,b;U d;}; vector<N> st{{c,v0,0}}; vector<u> w; U n=0; bool done=false;
      while(!st.empty()&&n<cap){ N q=st.back(); st.pop_back(); n++; ext(q.b,F&~q.b,q.a^nx(q.b),w);
        for(u z:w){ if(q.b==c&&z==v0){
            #pragma omp critical
            hit.push_back({v0,q.d+1}); done=true; break; } st.push_back({q.b,z,q.d+1}); } if(done) break; }
      #pragma omp critical
      { if(!done&&!st.empty()) capped++; if(n>maxn) maxn=n; } }
    sort(hit.begin(),hit.end());
    printf("P=%d centre %s: %zu columns up to shift, on an endless pattern: %zu, stopped by the cap: %ld (largest walk %llu)\n",P,C,rep.size(),hit.size(),capped,(unsigned long long)maxn);
    for(auto&h:hit){ int q=4; for(;q<P;q+=4) if(P%q==0){ u x=h.first; for(int i=0;i<q;i++) x=nx(x); if(x==h.first) break; }
      printf("    column 1 = "); for(int t=0;t<q;t++) putchar('0'+(h.first>>t&1)); printf("  (period %d)%s, pattern repeats every %llu columns\n",q,q>8?"  <== NEVER SETTLES":"",(unsigned long long)h.second); }
    fflush(stdout); } }
