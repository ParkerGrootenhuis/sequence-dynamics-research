// Chances and worst words for "few insertions": my own program, for the long-word step.
// For count words of length n (all n used, n outputs) and digit words; law of the other row = stored state of k0 letters.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std; typedef double D; vector<long> P3; vector<vector<D>> q,p; static inline int third(int a,int b){return 3-a-b;}
// f[c-word of m gap counts][j] = P(exactly j insertions | c-word), v of m+1 digits.  Computed by DFS over c and v jointly.
int M,Jm; vector<vector<D>> acc; // acc[j][cword] (over v) or acc[j][vword] (over c)
vector<vector<D>> accE; // same but with first / last flags: index e=first+2*last  (for M>=2)
D tot[40];
void dfs(int depth,long vi,int vl,long ci,int j,int first,bool overV,int last){
  if(depth==M){ D w= overV? p[M+1][vi] : q[M][ci]; long key=overV?ci:vi; if(j<=Jm) acc[j][key]+=w; int inner=j-first-last; if(inner<=Jm) accE[inner*4+first+2*last][key]+=w; tot[j]+=p[M+1][vi]*q[M][ci]; return; }
  for(int c=0;c<3;c++){ long c2=ci*3+c; if(!(q[depth+1][c2]>0)) continue; for(int w=0;w<3;w++) if(w!=vl){ int ins=(c!=vl&&c!=w); if(!(p[depth+2][vi*3+w]>0)) continue; dfs(depth+1,vi*3+w,w,c2,j+ins,depth==0?ins:first,overV,depth==M-1?ins:0); } } }
int main(int argc,char**argv){ FILE*f=fopen(argv[1],"rb"); int k0; if(fread(&k0,4,1,f)!=1) return 1; P3.assign(k0+3,1); for(int i=1;i<k0+3;i++)P3[i]=3*P3[i-1]; q.resize(k0+2);p.resize(k0+1);q[k0+1].resize(P3[k0+1]);p[k0].resize(P3[k0]); if(fread(q[k0+1].data(),8,P3[k0+1],f)!=(size_t)P3[k0+1]||fread(p[k0].data(),8,P3[k0],f)!=(size_t)P3[k0]) return 1; fclose(f);
  for(int j=k0+1;j>=1;j--){q[j-1].assign(P3[j-1],0);for(long i=0;i<P3[j];i++)q[j-1][i/3]+=q[j][i];} for(int j=k0;j>=1;j--){p[j-1].assign(P3[j-1],0);for(long i=0;i<P3[j];i++)p[j-1][i/3]+=p[j][i];}
  Jm=3; int lo=atoi(argv[2]),hi=atoi(argv[3]); 
  for(M=lo;M<=hi&&M+1<=k0;M++){ for(int over=1;over>=0;over--){ acc.assign(Jm+1,vector<D>(P3[over?M:M+1],0)); accE.assign((Jm+1)*4,vector<D>(P3[over?M:M+1],0)); for(int j=0;j<40;j++)tot[j]=0; for(int a=0;a<3;a++) dfs(0,a,a,0,0,0,over,0);
      long n=acc[0].size(); D fo=0,bo=0; D m0=0,m1=0,m01=0,o1=0,o0=0,cum2=0; for(long i=0;i<n;i++){ m0=max(m0,acc[0][i]); m1=max(m1,acc[1][i]); m01=max(m01,acc[0][i]+acc[1][i]); cum2=max(cum2,acc[0][i]+acc[1][i]+acc[2][i]);
         // outputs of n'=M counts that use all M counts: exactly one insertion among the inner M-2 (positions 2..M-1), or none inner and first inserted, or none inner and last inserted
         D in1=0; for(int e=0;e<4;e++) in1+=accE[4+e][i]; D x=in1+accE[1][i]+accE[2][i]+2*accE[3][i]; o1=max(o1,x);
         D in0=accE[0][i]+accE[1][i]+accE[2][i]+accE[3][i]; o0=max(o0,in0); fo=max(fo,accE[1][i]); bo=max(bo,accE[3][i]); }
      printf("%s gaps M=%d: worst P(0 ins)=%.6f P(1)=%.6f P(<=1)=%.6f P(<=2)=%.6f",over?"given counts,":"given digits,",M,m0,m1,m01,cum2);
      if(over) printf(" | outputs using all %d counts: worst %.6f ; inner gaps %d: P(0) %.6f",M,o1,M-2,o0); else printf(" | inner gaps %d: P(0) %.6f",M-2,o0);
      if(over){ printf(" | first inserted, other %d not: %.6f ; both ends inserted, inner %d not: %.6f",M-1,fo,M-2,bo); printf(" | chance of i insertions:"); for(int j=0;j<5;j++) printf(" %.6f",tot[j]); } printf("\n"); fflush(stdout);} } }
