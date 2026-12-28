// Can column 1 have period P (other than 4 or 8) for ANY right side, even if the columns further right never repeat?
// For each candidate word v for column 1: set of m-cell rows (cell m+1 arbitrary) that fit c and v repeated for ever
// in the past. It only shrinks as m grows; empty = impossible.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <map>
using namespace std; typedef uint64_t U; typedef uint32_t u;
int main(int a,char**V){ int P=atoi(V[1]),MM=atoi(V[2]); size_t cap=atol(V[3]);
  for(const char*C:{"0001","0011","0111"}){ vector<u> cand;
    struct Q{int t;u w;}; vector<Q> s{{0,0}}; auto c=[&](int t){return C[t%4]-'0';};
    while(!s.empty()){ Q q=s.back(); s.pop_back(); if(q.t==P){ if((q.w>>(P-1)&1)&&(int)(q.w&1)==c(P-1)) continue; cand.push_back(q.w); continue; }
      for(u b=0;b<2;b++){ if(q.t&&(q.w>>(q.t-1)&1)&&(int)b==c(q.t-1)) continue; s.push_back({q.t+1,q.w|b<<q.t}); } }
    vector<u> rep; u F=P==32?~0u:(1u<<P)-1; auto sh=[&](u x,int k){return k%P?((x>>k)|(x<<(P-k)))&F:x;};
    for(u v:cand){ bool mn=true; for(int k=4;k<P;k+=4) if(sh(v,k)<=v) mn=false; if(P>8||true) if(mn) rep.push_back(v); } // primitive words only
    vector<int> dead(rep.size(),0); vector<size_t> fin(rep.size(),0);
    #pragma omp parallel for schedule(dynamic,1)
    for(long i=0;i<(long)rep.size();i++){ u v=rep[i]; int m=4; vector<U> S; for(U x=0;x<16;x++) S.push_back(x);
      while(true){ U K=(1ull<<m)-1,H=1ull<<(m-1); bool big=false;
        while(true){ vector<U> A=S,B; for(int t=0;t<P;t++){ B.clear(); for(U x:A) if((x&1)==(v>>t&1)){ U z=((x<<1|(U)c(t))&K)^(x|(x>>1)); B.push_back(z); if(!(x&H)) B.push_back(z^H); }
            sort(B.begin(),B.end()); B.erase(unique(B.begin(),B.end()),B.end()); A.swap(B); if(A.empty()||A.size()>cap) break; }
          if(A.size()>cap){big=true;break;} if(A==S) break; S=A; if(S.empty()) break; }
        if(S.empty()){dead[i]=m;break;} if(big||m+2>MM){dead[i]=big?-m:0; fin[i]=S.size(); break;}
        vector<U> E; for(U x:S) for(U e=0;e<4;e++) E.push_back(x|e<<m); S=E; m+=2; } }
    map<int,int> h; for(int d:dead) h[d]++;
    printf("P=%d %s: %zu words;",P,C,rep.size()); int alive=0,md=0; for(auto&k:h){ if(k.first<=0) alive+=k.second; else md=max(md,k.first);} printf(" impossible %zu (all shown with m<=%d), still possible %d\n",rep.size()-alive,md,alive);
    int n=0; for(size_t i=0;i<rep.size();i++) if(dead[i]<=0&&n++<8){ printf("    "); for(int t=0;t<P;t++) putchar('0'+(rep[i]>>t&1)); printf("  %s, set size %zu\n",dead[i]<0?"cap reached":"alive at the largest m",fin[i]); }
    fflush(stdout); } }
