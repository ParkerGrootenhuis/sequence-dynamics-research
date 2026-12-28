// Drive the right side of Rule 30 with a repeating centre column c. Does column 1 end up repeating?
// Graph: nodes (cells 1..m, phase of c); cell m+1 is an arbitrary input, so it covers EVERY right side.
// A strongly connected part is GOOD if column 1 is forced to repeat inside it. A node is SAFE if every
// loop reachable from it is good: from there column 1 repeats eventually, whatever lies further right.
// If all nodes are safe, column 1 eventually repeats for every right side.
// Then all 2^B small right sides (white beyond), in every phase, are run until they reach a safe node.
// Usage: lock COLUMN MMAX B T
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <numeric>
#include <vector>
#include <algorithm>
using namespace std; typedef uint32_t u; typedef uint64_t U;
int p,m; const char*C; u MASK;
// bit i = cell i+1
static inline void nx(u v,u&a,u&b){ u s=v/p,f=v%p; u r=(s<<1|(u)(C[f]-'0'))&MASK; u g=(f+1)%p;
  a=(r^(s|(s>>1)))&MASK; b=(r^(s|(s>>1)|(1u<<(m-1))))&MASK; a=a*p+g; b=b*p+g; }
int main(int c,char**v){ C=v[1];p=strlen(C);int MM=atoi(v[2]),B=atoi(v[3]),T=atoi(v[4]); vector<char> safe;
  for(m=2;m<=MM;m+=(m<MM-1?2:1)){ MASK=(1u<<m)-1; u N=p<<m; vector<u> idx(N,0),low(N),comp(N,~0u),st; vector<char> pos(N,0);
    vector<pair<u,int>> dummy; vector<u> cs; u t=0,nc=0; vector<char> cg; vector<int> dep(N,-1); u good=0,bad=0; U badn=0;int maxper=0;
    safe.assign(N,0);
    for(u r=0;r<N;r++) if(!idx[r]){ cs.push_back(r); idx[r]=low[r]=++t; st.push_back(r);
      while(!cs.empty()){ u x=cs.back(),a[2]; nx(x,a[0],a[1]);
        if(pos[x]<2){ u y=a[(int)pos[x]++]; if(!idx[y]){idx[y]=low[y]=++t;st.push_back(y);cs.push_back(y);} else if(comp[y]==~0u) low[x]=min(low[x],idx[y]); }
        else { cs.pop_back(); if(!cs.empty()) low[cs.back()]=min(low[cs.back()],low[x]);
          if(low[x]==idx[x]){ vector<u> S; u y; do{ y=st.back();st.pop_back();comp[y]=nc;S.push_back(y);}while(y!=x);
            bool triv=true,ok=true; for(u z:S){ u q[2];nx(z,q[0],q[1]); for(u w:q){ if(comp[w]==nc) triv=false; else if(!cg[comp[w]]) ok=false; } }
            if(!triv){ int g=0; vector<u> Q={x}; dep[x]=0; for(size_t i=0;i<Q.size();i++){ u q[2];nx(Q[i],q[0],q[1]);
                for(u w:q) if(comp[w]==nc){ if(dep[w]<0){dep[w]=dep[Q[i]]+1;Q.push_back(w);} else g=gcd(g,abs(dep[Q[i]]+1-dep[w])); } }
              vector<int> lab(g,-1); bool fine=true; for(u z:S){ int&l=lab[dep[z]%g],b=(z/p)&1; if(l<0)l=b; else if(l!=b) fine=false; }
              if(fine){ good++; int q=1; for(;q<g;q++) if(g%q==0){ bool e=true; for(int i=0;i<g;i++) e&=lab[i]==lab[(i+q)%g]; if(e)break; } maxper=max(maxper,q);}
              else {bad++; badn+=S.size(); ok=false;} }
            cg.push_back(ok); for(u z:S) safe[z]=ok; nc++; } } } }
    U s=accumulate(safe.begin(),safe.end(),(U)0);
    printf("%-6s m=%2d good loops %u (column 1 period up to %d), bad %u with %llu nodes, safe %.5f%s\n",C,m,good,maxper,bad,(unsigned long long)badn,(double)s/N,s==N?"  <== PROVED for every right side":"");fflush(stdout);
    if(s==N) break; if(m==MM) break; }
  if(m>MM)m=MM; MASK=(1u<<m)-1; U tot=0,un=0,sum=0;int worst=0; vector<u> left;
  int W=(B+T)/64+2; vector<U> x(W);
  for(u r=0;r<(1u<<B);r++) for(int f=0;f<p;f++){ fill(x.begin(),x.end(),0); x[0]=r; int t=0; tot++;
    for(;t<T;t++){ if(safe[((u)x[0]&MASK)*p+(f+t)%p]) break; int w=min(W-1,(B+t)/64+1); U car=C[(f+t)%p]-'0';
      for(int i=0;i<=w;i++){ U o=x[i],hi=i+1<W?x[i+1]:0; x[i]=((o<<1)|car)^(o|(o>>1)|(hi<<63)); car=o>>63; } }
    if(t==T){un++; if(left.size()<8)left.push_back(r*p+f);} else {sum+=t;worst=max(worst,t);} }
  printf("%-6s runs: %llu right sides x phases, not settled after %d steps: %llu; settled: average step %.1f, last %d\n",C,(unsigned long long)tot,T,(unsigned long long)un,tot>un?(double)sum/(tot-un):0.,worst);
}
