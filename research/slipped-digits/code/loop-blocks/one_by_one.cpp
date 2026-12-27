// The building blocks of slip S, found one by one: the slower check of families.cpp. It compares runs directly, without the
// families and without the table of pasts and futures. The argument is in ../../LOOP_BLOCKS.md, parts 1 and 2.
//   g++ -O3 -march=native -fopenmp -std=c++17 -o one_by_one one_by_one.cpp && ./one_by_one S [FILE]
// S = 1 to 5: under a second. S = 6: half a minute with 12 threads. FILE gets the blocks.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V;               // run = 3*(len-1)+(digit-1)
int S,W,E; vector<char> ok; vector<V> out_; V fc,bc,lastrun,code; 
int L(int x){return x/3+1;} int D(int x){return x%3+1;}
bool fits(const V&w){int j=w.size()-1,m=w.size(); 
 for(j=1;j<m;j++){ if(D(w[j])==D(w[j-1]))return 0; if(j+S<m&&L(w[j+S])!=D(w[j-1])&&L(w[j+S])!=D(w[j]))return 0;
  if(j+S+1<m&&L(w[j])!=1+(L(w[j+S])==D(w[j]))+(L(w[j+S+1])==D(w[j])))return 0;} return 1;}
bool loop(const V&r){int n=r.size(); if(n<2)return 0; for(int j=0;j<n;j++){int p=D(r[(j+n-1)%n]),d=D(r[j]),a=L(r[(j+S)%n]),b=L(r[(j+S+1)%n]); if(p==d||(a!=p&&a!=d)||L(r[j])!=1+(a==d)+(b==d))return 0;} return 1;}
V canon(const V&r){V b=r,q=r; for(size_t i=1;i<r.size();i++){rotate(q.begin(),q.begin()+1,q.end()); b=min(b,q);} return b;}
struct Dfs{ vector<char> fv,bv; V r,path; int start; set<V> found; long long nodes=0;
 bool seqok(int a0,int a1,int b0,int b1){ // r[a0..a1)+r[b0..b1): every window of E runs allowed
  int n=a1-a0+b1-b0; long c=0,P=1; for(int i=0;i<E-1;i++)P*=9; for(int t=0;t<n;t++){int x=t<a1-a0?r[a0+t]:r[b0+t-(a1-a0)]; c=(c%P)*9+x; if(t>=E-1&&!ok[c])return 0;} return 1;}
 bool cut(){int m=r.size(),k=m-W; for(int i=W;i<=k-W;i++) if(D(r[i-1])!=D(r[k])&&D(r[k-1])!=D(r[i])&&seqok(i-W,i,k,m)&&seqok(k-W,k,i,i+W))return 1; return 0;}
 void close(){int n=path.size(); V c(r.begin(),r.begin()+n); if(!loop(c)){puts("BAD");exit(1);} 
  V q(2*n); for(int i=0;i<2*n;i++)q[i]=c[i%n]; for(int i=0;i<n;i++)for(int k=2;k<=n-2;k++) if(loop(V(q.begin()+i,q.begin()+i+k))&&loop(V(q.begin()+i+k,q.begin()+i+n)))return; found.insert(canon(c));}
 void go(int v){ nodes++;
  for(int y:out_[v]){ if(y==start){close();continue;} if(fc[y]<=fc[start]||fv[fc[y]]||bv[bc[y]])continue;
   r.push_back(lastrun[y]); if(!cut()){path.push_back(y);fv[fc[y]]=bv[bc[y]]=1;go(y);fv[fc[y]]=bv[bc[y]]=0;path.pop_back();} r.pop_back(); } } };
int main(int c,char**a){ S=atoi(a[1]); W=S+2;E=S+3; long N=1;for(int i=0;i<E;i++)N*=9; ok.assign(N,0); long NW=N/9;
 vector<long> ed; { vector<V> R{{}}; for(int t=0;t<E;t++){vector<V> Q; for(auto&w:R)for(int x=0;x<9;x++){V u=w;u.push_back(x); if(fits(u))Q.push_back(u);} R.swap(Q);} for(auto&w:R){long k=0;for(int x:w)k=k*9+x;ed.push_back(k);} }
 for(;;){vector<char> f(NW),l(NW); for(long e:ed){f[e/9]=1;l[e%NW]=1;} vector<long> k; for(long e:ed)if(l[e/9]&&f[e%NW])k.push_back(e); if(k.size()==ed.size())break; ed.swap(k);}
 map<long,int> id; for(long e:ed){ok[e]=1; id.emplace(e/9,0); id.emplace(e%NW,0);} int n=0; for(auto&p:id){p.second=n++; code.push_back(p.first); lastrun.push_back(p.first%9);} out_.resize(n); vector<vector<pair<int,int>>> fo(n),ba(n);
 for(long e:ed){int x=id[e/9],y=id[e%NW]; out_[x].push_back(y); fo[x].push_back({e%9,y}); ba[y].push_back({e/NW,x});}
 auto refine=[&](vector<vector<pair<int,int>>>&g){V k(n,0);int m=1; for(;;){map<vector<pair<int,int>>,int> M; V q(n); for(int i=0;i<n;i++){auto s=g[i]; for(auto&p:s)p.second=k[p.second]; sort(s.begin(),s.end()); s.push_back({-1,k[i]}); q[i]=M.emplace(s,M.size()).first->second;} k=q; if((int)M.size()==m)return make_pair(k,m); m=M.size();}};
 auto F=refine(fo),B=refine(ba); fc=F.first;bc=B.first; 
 set<V> all; long long nodes=0;
 #pragma omp parallel for schedule(dynamic,1) reduction(+:nodes)
 for(int s=0;s<n;s++){ Dfs d; d.fv.assign(F.second,0);d.bv.assign(B.second,0); long q=code[s]; V w(W); for(int i=W-1;i>=0;i--){w[i]=q%9;q/=9;} d.r=w; d.start=s; d.path={s}; d.fv[fc[s]]=d.bv[bc[s]]=1; d.go(s); nodes+=d.nodes;
  #pragma omp critical
  {all.insert(d.found.begin(),d.found.end());} }
 map<int,int> h; for(auto&x:all)h[x.size()]++; printf("%zu blocks\n  runs:count",all.size()); for(auto&p:h)printf(" %d:%d",p.first,p.second); puts("");
 if(c>2) {FILE*f=fopen(a[2],"w"); for(auto&x:all){for(int y:x)for(int i=0;i<L(y);i++)fputc('0'+D(y),f); fputc('\n',f);} fclose(f);} }