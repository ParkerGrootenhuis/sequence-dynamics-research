// Modular Krylov sequence + Berlekamp-Massey for many 62-bit primes.
// Reads the bm.cpp input format (n m, edges "i j c", n weights, root, then anything),
// computes s_t = (M^t w)[root] mod p for t < T, and prints "p L c0 c1 ... cL"
// (connection polynomial, c0 = 1), exactly like bm.cpp, for each prime given on the
// command line after T. Unlike bm.cpp it uses only T terms (enough when T >= 2L) and
// 62-bit primes with 128-bit arithmetic. Written for this repository.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <iostream>
using namespace std;
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 P;
static inline u64 mulm(u64 a,u64 b){return (u64)((u128)a*b%P);}
static u64 powm(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mulm(r,a);a=mulm(a,a);e>>=1;}return r;}
int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage: krylov_bm T p1 [p2 ...] < input\n");return 2;}
  long T=atol(argv[1]);
  int n,m; if(!(cin>>n>>m))return 2;
  vector<int> rs(n+1,0),ci(m); vector<u64> cv(m); vector<int> ea(m),eb(m); vector<u64> ec(m);
  for(int i=0;i<m;i++){cin>>ea[i]>>eb[i]>>ec[i];rs[ea[i]+1]++;}
  for(int i=0;i<n;i++)rs[i+1]+=rs[i];
  {vector<int> pos(rs.begin(),rs.end()-1);for(int i=0;i<m;i++){int k=pos[ea[i]]++;ci[k]=eb[i];cv[k]=ec[i];}}
  vector<u64> w(n); for(auto&x:w)cin>>x; int root; cin>>root;
  for(int a=2;a<argc;a++){
    P=strtoull(argv[a],0,10);
    vector<u64> x(n),y(n),s(T);
    for(int i=0;i<n;i++)x[i]=w[i]%P;
    for(long t=0;t<T;t++){
      s[t]=x[root];
      for(int i=0;i<n;i++){u128 z=0;for(int k=rs[i];k<rs[i+1];k++)z+=(u128)x[ci[k]]*cv[k];y[i]=(u64)(z%P);}
      x.swap(y);
    }
    // Berlekamp-Massey
    vector<u64> C{1},B{1}; int L=0,mm=1; u64 b=1;
    for(long i=0;i<T;i++){
      u64 d=s[i]; for(int j=1;j<=L;j++) d=(d+mulm(C[j],s[i-j]))%P;
      if(!d){mm++;continue;}
      u64 f=mulm(d,powm(b,P-2)); vector<u64> Tt=C;
      if(C.size()<B.size()+mm)C.resize(B.size()+mm,0);
      for(size_t j=0;j<B.size();j++)C[j+mm]=(C[j+mm]+P-mulm(f,B[j]))%P;
      if(2*L<=i){L=i+1-L;B=Tt;b=d;mm=1;}else mm++;
    }
    C.resize(L+1,0);
    printf("%llu %d",P,L); for(auto c:C)printf(" %llu",c); printf("\n"); fflush(stdout);
  }
}
