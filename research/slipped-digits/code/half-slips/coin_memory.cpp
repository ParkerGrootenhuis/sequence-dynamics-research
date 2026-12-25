// The coin flip at alpha = -1/2: each run writes "count digit" or "digit count" with chance 1/2.
// Law of k neighbouring runs, extended by the Markov rule, iterated until it settles.
// Use: coin_memory K TOLERANCE SECONDS [coin_(K-1).bin]   writes coin_K.bin; 12 threads, 1 GB or more for K = 8.
#include <bits/stdc++.h>
#include <omp.h>
#include <ext/pb_ds/assoc_container.hpp>
using namespace std; typedef uint64_t u; typedef unsigned __int128 K;
struct H{size_t operator()(const K&x)const{u a=(u)x,b=x>>64;a^=b*0x9E3779B97F4A7C15ULL;a^=a>>31;a*=0xBF58476D1CE4E5B9ULL;return a^a>>29;}};
struct H1{size_t operator()(u a)const{a^=a>>31;a*=0xBF58476D1CE4E5B9ULL;return a^a>>29;}};
template<class A,class B,class C> using M=__gnu_pbds::gp_hash_table<A,B,C>;
int main(int n,char**v){int k=atoi(v[1]);double tol=atof(v[2]);double tmax=atof(v[3]);u mask=(k==1)?0:((1ULL<<4*(k-1))-1);
 M<u,long double,H1> mu; // window of k runs, 4 bits each: (d-1)*4+(c-1), newest lowest
 {vector<u> w={0};for(int i=0;i<k;i++){vector<u> z;for(u x:w)for(u r=0;r<16;r++){if(i&&((x&15)>>2)==(r>>2))continue;if((r>>2)>2||(r&3)>2)continue;z.push_back(x<<4|r);}w=z;if(w.size()>200000)break;}
  // start from memory 1 product law
  vector<u> z={0};vector<long double>p={1};for(int i=0;i<k;i++){vector<u>a;vector<long double>b;for(size_t j=0;j<z.size();j++){vector<u>c;if(i==0)c={0,2,8,4};else{int d=(z[j]&15)>>2;if(d==0)c={8,4};else c={0,2};}for(u r:c){a.push_back(z[j]<<4|r);b.push_back(p[j]/c.size());}}z=a;p=b;}
  for(size_t j=0;j<z.size();j++)mu[z[j]]=p[j];
  if(n>4){mu.clear();FILE*f=fopen(v[4],"rb");vector<pair<u,double>>a;u x;double y;while(fread(&x,8,1,f)==1&&fread(&y,8,1,f)==1)a.push_back({x,y});fclose(f);u m2=(1ULL<<4*(k-2))-1;
   unordered_map<u,vector<pair<int,double>>,H1> t;for(auto&e:a)t[e.first>>4].push_back({(int)(e.first&15),e.second});
   for(auto&e:a){auto&w=t[e.first&m2];double s=0;for(auto&q:w)s+=q.second;for(auto&q:w)mu[e.first<<4|q.first]=(long double)e.second*q.second/s;}}}
 long double lam=0,last=0;auto t0=chrono::steady_clock::now();
 for(int it=1;it<=400;it++){
  unordered_map<u,vector<pair<int,long double>>,H1> nx;nx.reserve(mu.size());for(auto&e:mu)nx[e.first>>4].push_back({(int)(e.first&15),e.second});
  for(auto&e:nx){long double s=0;for(auto&q:e.second)s+=q.second;for(auto&q:e.second)q.second/=s;}
  size_t big=0;const int TH=12;vector<M<u,long double,H1>> NU(TH);vector<vector<pair<u,long double>>> grp(256);for(auto&e:mu)grp[e.first&255].push_back({e.first,e.second});
  #pragma omp parallel for schedule(dynamic,1) num_threads(TH)
  for(int g=0;g<256;g++){if(grp[g].empty())continue;int th=omp_get_thread_num();
  M<K,long double,H> cur,nw;
  // key: ctx (k-1 runs) | partial closed runs + marker | open d(3) len(3)
  auto feed=[&](u&part,int&od,int&ol,int t)->bool{ if(t==od){ol++;return false;} part=part<<4|(u)((od-1)*4+ol-1);od=t;ol=1;return (part>>(4*k))!=0;};
  auto put=[&](M<K,long double,H>&m,u ctx,u part,int od,int ol,long double p){K key=((K)ctx<<64)|((K)part<<6)|(od<<3)|ol;m[key]+=p;};
  auto fin=[&](u part,long double p){NU[th][part&((k==16)?~0ULL:((1ULL<<4*k)-1))]+=p;};
  auto step2=[&](u ctx,u part,int od,int ol,int r,long double p){int d=(r>>2)+1,c=(r&3)+1;for(int o=0;o<2;o++){int a=o?d:c,b=o?c:d;u q=part;int x=od,y=ol;if(feed(q,x,y,a)){fin(q,p/2);continue;}if(feed(q,x,y,b)){fin(q,p/2);continue;}put(nw,ctx,q,x,y,p/2);}};
  auto begin=[&](u ctx,int a,int b,long double p){int da=(a>>2)+1,ca=(a&3)+1,d=(b>>2)+1,c=(b&3)+1;for(int o=0;o<2;o++){int x=o?d:c,y=o?c:d;
    for(int l:{da,ca})if(l!=x){u q=1;int od=x,ol=1;if(feed(q,od,ol,y))fin(q,p/4);else put(cur,ctx,q,od,ol,p/4);}
    if(x!=y)put(cur,ctx,1,y,1,p/2);}};
  for(auto&e:grp[g])begin(e.first&mask,(e.first>>4)&15,e.first&15,e.second);
  
  while(cur.size()){nw.clear();for(auto&e:cur){u ctx=e.first>>64;u lo=(u)e.first;int ol=lo&7,od=lo>>3&7;u part=lo>>6;auto f=nx.find(ctx);if(f==nx.end())continue;for(auto&q:f->second)if(e.second*q.second>1e-22L)step2((ctx<<4|q.first)&mask,part,od,ol,q.first,e.second*q.second);}swap(cur,nw);}
  }
  M<u,long double,H1> nu;for(auto&t:NU){for(auto&e:t)nu[e.first]+=e.second;M<u,long double,H1>().swap(t);}
  long double s=0;for(auto&e:nu)s+=e.second;last=lam;lam=s;long double dist=0;for(auto&e:nu){e.second/=s;auto f=mu.find(e.first);dist+=fabsl(e.second-(f==mu.end()?0:f->second));}
  swap(mu,nu);double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
  static vector<long double> hist;hist.push_back(lam);
  if(dist<tol||el>tmax){long double len=0;map<int,long double>one;for(auto&e:mu){len+=e.second*((e.first&3)+1);one[e.first&15]+=e.second;}
   printf("k=%d it=%d growth %.13Lf  2/meanlength %.13Lf  change %.1Le windows %zu  %.0fs\n",k,it,lam,2/len,dist,(size_t)mu.size(),el);
   {int m=hist.size();if(m>3){printf("   last");for(int a=max(0,m-6);a<m;a++)printf(" %.14Lf",hist[a]);puts("");}string fn="coin_"+to_string(k)+".bin";FILE*f=fopen(fn.c_str(),"wb");for(auto&e:mu){u x=e.first;double y=e.second;fwrite(&x,8,1,f);fwrite(&y,8,1,f);}fclose(f);}
   if(k==4){for(auto&e:one)printf("  (%d,%d) %.6Lf",(e.first>>2)+1,(e.first&3)+1,e.second);puts("");}break;}
 }}