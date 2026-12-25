// How far a stored state of steady_long.cpp is from being exactly steady, with rounding under control. See ../PROVEN_DIGITS.md.
//   ./steady_check 15 1 state15 /dev/null
// The step of steady_long.cpp with sums in 80-bit numbers. Prints how far the state is from stationary, the change in one step, and the
// largest number of terms in one sum (times 5.4e-20 bounds the rounding of the sums). Written for this repository.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;typedef double D;typedef long double LD;typedef long long ll;
int K;vector<vector<D>>C,V;vector<ll>p3;D gext(ll w){ // probability of K+1 counts, Markov extension
 ll pre=w/3,suf=w%p3[K];D m=C[K-1][suf/3];return m>0?C[K][pre]*C[K][suf]/m:0;}
inline ll stepv(ll v,int last,int nw){return v*2+((nw-last+3)%3-1);} // digits: first*2^(m-1)+turns
struct T{vector<LD>oc,od;ll nodes=0;};
// counts out. have run list of size s, code o; last digit a=v_j (index nv digits read, code v), last count l=c_j (nc counts read, code c)
static void cnt(T&t,int s,ll o,int nc,ll c,int l,int nv,ll v,int a){ // choose next count x: closes the run of a
 for(int x=0;x<3;x++){ll c2=c*3+x;D pc=nc+1<=K?C[nc+1][c2]:gext(c2);if(pc==0)continue;ll o2=o*3+(l==a)+(x==a);
  if(s+1==K){t.oc[o2]+=pc*V[nv][v];t.nodes++;continue;}
  for(int b=0;b<3;b++)if(b!=a){ll v2=stepv(v,a,b);if(nv+1>K)continue;D pv=V[nv+1][v2];if(pv==0)continue;
   if(x!=a&&x!=b){if(s+2==K){t.oc[o2*3]+=pc*pv;t.nodes++;}else cnt(t,s+2,o2*3,nc+1,c2,x,nv+1,v2,b);}
   else cnt(t,s+1,o2,nc+1,c2,x,nv+1,v2,b);}}}
// digits out: digit word code o (same coding), last output digit z; a=v_j already written
static void dgt(T&t,int s,ll o,int z,int nc,ll c,int nv,ll v,int a){
 for(int x=0;x<3;x++){ll c2=c*3+x;D pc=C[nc+1][c2];if(pc==0)continue;
  for(int b=0;b<3;b++)if(b!=a){ll v2=stepv(v,a,b);D pv=V[nv+1][v2];if(pv==0)continue;
   if(x!=a&&x!=b){ll o2=stepv(o,z,x);if(s+1==K){t.od[o2]+=pc*pv;t.nodes++;}else{ll o3=stepv(o2,x,b);if(s+2==K){t.od[o3]+=pc*pv;t.nodes++;}else dgt(t,s+2,o3,b,nc+1,c2,nv+1,v2,b);}}
   else{ll o2=stepv(o,z,b);if(s+1==K){t.od[o2]+=pc*pv;t.nodes++;}else dgt(t,s+1,o2,b,nc+1,c2,nv+1,v2,b);}}}}
static void marg(){for(int m=K-1;m>=0;m--){fill(C[m].begin(),C[m].end(),0);for(size_t i=0;i<C[m+1].size();i++)C[m][i/3]+=C[m+1][i];}
 for(int m=K-1;m>=1;m--){fill(V[m].begin(),V[m].end(),0);for(size_t i=0;i<V[m+1].size();i++)V[m][i/2]+=V[m+1][i];}}
int main(int n,char**a){K=atoi(a[1]);int IT=atoi(a[2]);p3.assign(20,1);for(int i=1;i<20;i++)p3[i]=p3[i-1]*3;C.resize(K+1);V.resize(K+1);for(int m=0;m<=K;m++){C[m].assign(p3[m],0);V[m].assign(m?3LL<<(m-1):1,0);}
 if(string(a[3])=="-"){for(auto&x:C[K])x=1./C[K].size();for(auto&x:V[K])x=1./V[K].size();}
 else{ifstream f(a[3],ios::binary);int k;f.read((char*)&k,4);vector<D>c(p3[k]),v(3LL<<(k-1));f.read((char*)c.data(),8*c.size());f.read((char*)v.data(),8*v.size());
  while(k<K){vector<D>c2(c.size()*3),m(p3[k-1],0);for(size_t i=0;i<c.size();i++)m[i/3]+=c[i];for(size_t w=0;w<c2.size();w++){ll s=w%p3[k];c2[w]=m[s/3]>0?c[w/3]*c[s]/m[s/3]:0;}
   vector<D>v2(v.size()*2),mv(v.size()/2,0);for(size_t i=0;i<v.size();i++)mv[i/2]+=v[i];
   for(size_t w=0;w<v2.size();w++){ll H=1LL<<k;int f0=w/H;ll r=w%H;int st=(r>>(k-1))+1;ll s=((f0+st)%3)*(H/2)+(r&(H/2-1));v2[w]=mv[s/2]>0?v[w/2]*v[s]/mv[s/2]:0;}
   c=c2;v=v2;k++;}
  C[K]=c;V[K]=v;}
 marg();
 {LD x=0,y=0;vector<LD>m(p3[K-1],0);for(ll i=0;i<p3[K];i++)m[i%p3[K-1]]+=C[K][i];for(ll i=0;i<p3[K-1];i++)x+=fabsl(m[i]-C[K-1][i]);
  ll H=1LL<<(K-1);vector<LD>w(V[K-1].size(),0);for(ll i=0;i<(ll)V[K].size();i++){int f0=i/H;ll q=i%H;int st=(q>>(K-2))+1;w[((f0+st)%3)*(H/2)+(q&(H/2-1))]+=V[K][i];}for(size_t i=0;i<w.size();i++)y+=fabsl(w[i]-V[K-1][i]);
  printf("stationary up to %.1e %.1e\n",(D)x,(D)y);}
 for(int it=0;it<IT;it++){double t0=omp_get_wtime();marg();int nt=omp_get_max_threads();vector<T>t(nt);for(auto&x:t){x.oc.assign(p3[K],0);x.od.assign(V[K].size(),0);}
  #pragma omp parallel for schedule(dynamic,1) collapse(2)
  for(int job=0;job<4;job++)for(int s=0;s<729;s++){T&w=t[omp_get_thread_num()];int q=s,x[6];for(int i=0;i<6;i++){x[i]=q%3;q/=3;}
   // seeds: job0 counts from an old digit: c0,v0 ; job1 counts from inserted c1 between v0,v1 ; job2,3 the same for digits. extra seeds only pick one worker each
   if(x[3]||x[4]||x[5])continue;
   if(job==0){if(x[2])continue;D pc=C[1][x[0]],pv=V[1][x[1]];if(pc*pv>0)cnt(w,0,0,1,x[0],x[0],1,x[1],x[1]);}
   if(job==1){int c1=x[0],v0=x[1],v1=x[2];if(v0==v1||c1==v0||c1==v1)continue;cnt(w,1,0,1,c1,c1,2,stepv(v0,v0,v1),v1);}
   if(job==2){if(x[2]||x[0])continue;dgt(w,1,x[1],x[1],0,0,1,x[1],x[1]);}
   if(job==3){int c1=x[0],v0=x[1],v1=x[2];if(v0==v1||c1==v0||c1==v1)continue;dgt(w,2,stepv(c1,c1,v1),v1,1,c1,2,stepv(v0,v0,v1),v1);}}
  for(int i=1;i<nt;i++){for(size_t j=0;j<t[0].oc.size();j++)t[0].oc[j]+=t[i].oc[j];for(size_t j=0;j<t[0].od.size();j++)t[0].od[j]+=t[i].od[j];t[0].nodes+=t[i].nodes;}
  LD g=0,g2=0,dc=0,dv=0;for(LD x:t[0].oc)g+=x;for(LD x:t[0].od)g2+=x;
  for(size_t j=0;j<C[K].size();j++){LD x=t[0].oc[j]/g;dc+=fabsl(x-C[K][j]);C[K][j]=x;}for(size_t j=0;j<V[K].size();j++){LD x=t[0].od[j]/g2;dv+=fabsl(x-V[K][j]);V[K][j]=x;}
  if(it<2||it==IT-1||it%5==0)printf("it %d growth %.15f %.15f change %.1e %.1e nodes %lld %.1fs\n",it,(D)g,(D)g2,(D)dc,(D)dv,t[0].nodes,omp_get_wtime()-t0),fflush(stdout);
 }
 ofstream f(a[4],ios::binary);f.write((char*)&K,4);f.write((char*)C[K].data(),8*C[K].size());f.write((char*)V[K].data(),8*V[K].size());}
