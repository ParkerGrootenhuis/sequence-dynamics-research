// For every length n: how many outputs of n letters a count word (law V0 of digits) or digit word (law C0 of counts) starts,
// split by the exact number j of its letters that are used.  Prints: worst word cumulative/individual, chances, tails.  My own code.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
#include <algorithm>
#include <omp.h>
using namespace std; typedef double D; vector<long> P3; vector<vector<D>> q,p; static inline int third(int a,int b){return 3-a-b;}
int n; struct Ac{ vector<vector<D>> Wp,Wq; void init(int nq){ Wp.assign(n+1,{}); Wq.assign(n+2,{}); for(int j=0;j<=n;j++)Wp[j].assign(P3[j],0); for(int j=0;j<=nq;j++)Wq[j].assign(P3[j],0);} 
 inline void emit(long vi,int m,long ci,int k){ Wp[m][vi]+=q[k][ci]; Wq[k][ci]+=p[m][vi]; }
 void recC(long vi,int m,long ci,int k,int vl,int runs){ for(int c=0;c<3;c++){ long c2=ci*3+c; if(!(q[k+1][c2]>0)) continue; int r=runs+1; if(r==n){ emit(vi,m,c2,k+1); continue; } for(int w=0;w<3;w++) if(w!=vl){ if(c==vl||c==w) recC(vi*3+w,m+1,c2,k+1,w,r); else if(r+1==n) emit(vi*3+w,m+1,c2,k+1); else recC(vi*3+w,m+1,c2,k+1,w,r+1);} } }
 void recD(long vi,int m,long ci,int k,int vl,int runs){ if(runs==n){ emit(vi,m,ci,k); return; } for(int c=0;c<3;c++){ long c2=ci*3+c; if(!(q[k+1][c2]>0)) continue; for(int w=0;w<3;w++) if(w!=vl){ if(c==vl||c==w) recD(vi*3+w,m+1,c2,k+1,w,runs+1); else if(runs+1==n) emit(vi*3+w,m+1,c2,k+1); else recD(vi*3+w,m+1,c2,k+1,w,runs+2);} } } };
Ac A[2];
void out(const char*nm,bool counts,int top,FILE*fo,bool last){ vector<vector<D>>&W=counts?A[0].Wq:A[0].Wp; vector<vector<D>>&P=counts?q:p; 
  // worst individual, chance, worst cumulative on j-words, worst tail on j-words
  fprintf(fo,"\"%s\":{",nm); vector<D> cum(1,0.0); for(int j=0;j<=top;j++){ D worst=0,ch=0,mc=0,mt=0; vector<D> c2(P3[j],0); 
     for(long i=0;i<P3[j];i++){ if(!(P[j][i]>0)) continue; D x=W[j][i]; worst=max(worst,x); ch+=x*P[j][i]; c2[i]=(j?cum[i/3]:0)+x; mc=max(mc,c2[i]); D tot; if(j==0) tot=2; else { int a=i/P3[j-1]; // first letter
          if(counts) tot=1+(1-2*p[1][a]); else { if(j<2) tot=2; else { int b=(i/P3[j-2])%3; tot=1+q[1][third(a,b)]; } } } mt=max(mt,tot-c2[i]); } 
     fprintf(fo,"%s\"%d\":[%.10f,%.10f,%.10f,%.10f]",j?",":"",j,worst,ch,mc,mt); cum.swap(c2);} fprintf(fo,"}%s",last?"":","); }
int main(int argc,char**argv){ FILE*f=fopen(argv[1],"rb"); int k0; if(fread(&k0,4,1,f)!=1) return 1; P3.assign(k0+3,1); for(int i=1;i<k0+3;i++)P3[i]=3*P3[i-1]; q.resize(k0+2);p.resize(k0+1);q[k0+1].resize(P3[k0+1]);p[k0].resize(P3[k0]); if(fread(q[k0+1].data(),8,P3[k0+1],f)!=(size_t)P3[k0+1]||fread(p[k0].data(),8,P3[k0],f)!=(size_t)P3[k0]) return 1; fclose(f);
  for(int j=k0+1;j>=1;j--){q[j-1].assign(P3[j-1],0);for(long i=0;i<P3[j];i++)q[j-1][i/3]+=q[j][i];} for(int j=k0;j>=1;j--){p[j-1].assign(P3[j-1],0);for(long i=0;i<P3[j];i++)p[j-1][i/3]+=p[j][i];}
  FILE*fo=fopen(argv[4],"w"); fprintf(fo,"{"); int lo=atoi(argv[2]),hi=min(atoi(argv[3]),k0);
  for(n=lo;n<=hi;n++){ fprintf(fo,"%s\"%d\":{",n>lo?",":"",n); for(int o=0;o<2;o++){ int nq=o==0?n+1:n-1; for(int t=0;t<2;t++) A[t].init(max(nq,2)); struct J{int a,b;}; vector<J> js; for(int a=0;a<3;a++)for(int b=0;b<3;b++) js.push_back({a,b});
      #pragma omp parallel for schedule(dynamic,1) num_threads(2)
      for(int i=0;i<9;i++){ Ac&z=A[omp_get_thread_num()]; int a=js[i].a,b=js[i].b; if(o==0){ z.recC(a,1,b,1,a,0); if(a!=b) z.recC(a*3+b,2,third(a,b),1,b,1);} else { if(a==b) z.recD(a,1,0,0,a,1); else z.recD(a*3+b,2,third(a,b),1,b,2);} }
      for(int j=0;j<(int)A[0].Wp.size();j++) for(long i=0;i<(long)A[0].Wp[j].size();i++) A[0].Wp[j][i]+=A[1].Wp[j][i]; for(int j=0;j<(int)A[0].Wq.size();j++) for(long i=0;i<(long)A[0].Wq[j].size();i++) A[0].Wq[j][i]+=A[1].Wq[j][i];
      out(o==0?"counts_from_counts":"digits_from_counts",true,nq,fo,false); out(o==0?"counts_from_digits":"digits_from_digits",false,n,fo,o==1); } fprintf(fo,"}"); fprintf(stderr,"n=%d done\n",n); fflush(fo);} fprintf(fo,"}\n"); fclose(fo); }
