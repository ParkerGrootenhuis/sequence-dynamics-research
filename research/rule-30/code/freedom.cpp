// Which sequences can column 1 show, over all right sides? Upper bound: keep cells 1..m, cell m+1 arbitrary.
// Subset automaton: a state is the set of m-cell rows (at one phase) that fit the column-1 sequence so far.
// Prints the number of subsets and the growth rate of the number of sequences per step (1 = no real freedom).
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <array>
#include <unordered_map>
#include <string>
#include <vector>
#include <algorithm>
using namespace std; typedef uint32_t u; typedef uint64_t U;
int main(int a,char**v){ const char*C=v[1]; size_t cap=atol(v[2]);
 for(int k=3;k<a;k++){ int m=atoi(v[k]); u K=(1u<<m)-1,H=1u<<(m-1); vector<vector<u>> S; vector<int> ph; vector<array<int,2>> E; unordered_map<U,vector<int>> ix; size_t tot=0;
  auto add=[&](vector<u>&s,int f)->int{ if(s.empty()) return -1; U h=f+s.size()*0x9E3779B97F4A7C15ull; for(u x:s) h=(h^x)*0x100000001B3ull, h^=h>>29;
    for(int i:ix[h]) if(ph[i]==f&&S[i]==s) return i; ix[h].push_back(S.size()); tot+=s.size(); S.push_back(s); ph.push_back(f); return S.size()-1; };
  vector<u> all(1u<<m); for(u i=0;i<=K;i++) all[i]=i; add(all,0); bool full=true; vector<char> mark(1u<<m,0);
  for(size_t i=0;i<S.size();i++){ if(S.size()>cap||tot>400000000){full=false;break;} array<int,2> e; int f=ph[i],g=(f+1)&3; u c=C[f]-'0';
    for(u b=0;b<2;b++){ vector<u> n; for(u x:S[i]) if((x&1)==b){ u z=((x<<1|c)&K)^(x|(x>>1)); for(u y:{z,(x&H)?z:(z^H)}) if(!mark[y]){mark[y]=1;n.push_back(y);} }
      for(u y:n) mark[y]=0; sort(n.begin(),n.end()); e[b]=add(n,g); } E.push_back(e); }
  double r=0; if(full){ vector<double> x(S.size(),1),y; double lg=0; int N=4000,w=2000; for(int t=0;t<N;t++){ y.assign(S.size(),0); double M=0; for(size_t i=0;i<S.size();i++){ for(int q:E[i]) if(q>=0) y[i]+=x[q]; M=max(M,y[i]);} for(auto&z:y) z/=M; x.swap(y); if(t>=N-w) lg+=log(M);} r=exp(lg/w); }
  printf("%s m=%d subsets %zu%s growth per step %.4f\n",C,m,S.size(),full?"":" (stopped)",r); fflush(stdout); if(!full) break; } }
