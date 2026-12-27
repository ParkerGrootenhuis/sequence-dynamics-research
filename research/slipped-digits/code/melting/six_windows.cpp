// SIX_WINDOWS.md, Lemma 28: which windows decide the middle length?   g++ -O3 -fopenmp -std=c++20   ./six_windows
// Two solutions share the symbols of windows 1 to H-1 and differ in the middle length of window 1. Can they exist?
// Go through the columns from left to right and keep every state that can be reached. If none is left, they cannot.
// State between two columns: kinds e,e' of H levels (4^H) and last symbols of H-1 levels (3^(H-1)).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
int H; long K,P,N;
// one column. mode 0: any lengths; 1: first lengths must differ
vector<char> step(const vector<char>&F,int mode){ vector<char> G(N,0);
 #pragma omp parallel for schedule(dynamic,4096)
 for(long s=0;s<N;s++) if(F[s]){ long k=s/P,w=s%P; int e[8][2],W[8],Q[8]; for(int t=0;t<H;t++){ e[t][0]=k&1;e[t][1]=k>>1&1;k>>=2; } for(int t=0;t<H-1;t++){ W[t]=w%3+1; w/=3; }
  for(int c=0;c<1<<(H-1);c++){ for(int t=0;t<H-1;t++) Q[t]=(W[t]-1+1+(c>>t&1))%3+1;
   int n[8][2]; bool ok=true; for(int t=1;t<H&&ok;t++) for(int z=0;z<2;z++){ int L=e[t-1][z]?W[t-1]:Q[t-1]; int b=L-2+e[t][z]; if(b<0||b>1){ ok=false; break; } n[t][z]=b; }
   if(!ok) continue;
   for(int a=0;a<4;a++){ n[0][0]=a&1;n[0][1]=a>>1; if(mode&&n[0][0]-e[0][0]==n[0][1]-e[0][1]) continue; long k2=0,w2=0; for(int t=H-1;t>=0;t--) k2=k2*4+n[t][0]+2*n[t][1]; for(int t=H-2;t>=0;t--) w2=w2*3+Q[t]-1; G[k2*P+w2]=1; } } }
 return G; }
int main(){
  for(H=2;H<=6;H++){ K=1L<<(2*H); P=1; for(int i=0;i<H-1;i++) P*=3; N=K*P; int best=99,lim=14; printf("%d windows:",H); vector<char> F(N,1);
    for(int left=1;left<=lim;left++){                      // column 0 carries no condition, then left-1 columns that do
      auto G=step(F,1); int r=0; long alive=count(G.begin(),G.end(),1);
      while(alive&&r<lim){ G=step(G,0); r++; alive=count(G.begin(),G.end(),1); }
      if(!alive&&r<best){ printf(" the length is decided from %d places on the left and %d on the right on;",left,r); best=r; }
      F=step(F,0); }
    puts(best<99?" no smaller number on the right is enough, with up to 14 on the left":" never decided, with up to 14 places on each side"); }
}
