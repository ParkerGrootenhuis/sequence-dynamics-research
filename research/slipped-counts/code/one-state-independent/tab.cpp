// For window length K: operators L,E of the step at the stored state and, for every pair (count word of K+1, digit word of K),
// the outputs that this pair starts.  Alignment: c0 left of v0, c1 between v0 and v1, ...  My own code, from the text.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
using namespace std; typedef double D; int K; vector<long> P3; vector<vector<D>> q,p; static inline int third(int a,int b){return 3-a-b;}
long N; int nc,nd,nc1; vector<int> cumc,cumd,cum1,idc,idd; vector<D> L,E; long LW;
inline void emit(long row,long vi,int m,long ci,int n){ D pv=p[m][vi],qc=q[n][ci];
  if(n<=K){ long s=P3[K-n]; L[row*LW+cumc[ci*s]]+=pv; L[row*LW+cumc[(ci+1)*s]]-=pv; } else E[row*(nc1)+cum1[ci]]+=pv;
  long s=P3[K-m]; L[row*LW+nc+1+cumd[vi*s]]+=qc; L[row*LW+nc+1+cumd[(vi+1)*s]]-=qc; }
void recC(long vi,int m,long ci,int n,int vl,int lb,int runs,long out){ for(int c=0;c<3;c++){ long c2=ci*3+c; if(!(q[n+1][c2]>0)) continue; int len=1+lb+(c==vl),r=runs+1; long o=out*3+len-1; if(r==K){ emit(idc[o],vi,m,c2,n+1); continue; }
  for(int w=0;w<3;w++) if(w!=vl){ if(c==vl) recC(vi*3+w,m+1,c2,n+1,w,0,r,o); else if(c==w) recC(vi*3+w,m+1,c2,n+1,w,1,r,o); else if(r+1==K) emit(idc[o*3],vi*3+w,m+1,c2,n+1); else recC(vi*3+w,m+1,c2,n+1,w,0,r+1,o*3); } } }
void recD(long vi,int m,long ci,int n,int vl,int runs,long out){ if(runs==K){ emit(nc+idd[out],vi,m,ci,n); return; } for(int c=0;c<3;c++){ long c2=ci*3+c; if(!(q[n+1][c2]>0)) continue; for(int w=0;w<3;w++) if(w!=vl){ if(c==vl||c==w) recD(vi*3+w,m+1,c2,n+1,w,runs+1,out*3+w); else if(runs+1==K) emit(nc+idd[out*3+c],vi*3+w,m+1,c2,n+1); else recD(vi*3+w,m+1,c2,n+1,w,runs+2,(out*3+c)*3+w); } } }
int main(int argc,char**argv){ K=atoi(argv[1]); FILE*f=fopen(argv[2],"rb"); string o=argv[3]; int k0; if(fread(&k0,4,1,f)!=1) return 1; P3.assign(k0+3,1); for(int i=1;i<k0+3;i++)P3[i]=3*P3[i-1]; q.resize(k0+2);p.resize(k0+1);q[k0+1].resize(P3[k0+1]);p[k0].resize(P3[k0]); if(fread(q[k0+1].data(),8,P3[k0+1],f)!=(size_t)P3[k0+1]||fread(p[k0].data(),8,P3[k0],f)!=(size_t)P3[k0]) return 1; fclose(f);
  for(int j=k0+1;j>=1;j--){q[j-1].assign(P3[j-1],0);for(long i=0;i<P3[j];i++)q[j-1][i/3]+=q[j][i]; if(j>K+1) vector<D>().swap(q[j]);} for(int j=k0;j>=1;j--){p[j-1].assign(P3[j-1],0);for(long i=0;i<P3[j];i++)p[j-1][i/3]+=p[j][i]; if(j>K) vector<D>().swap(p[j]);}
  cumc.assign(P3[K]+1,0);cumd=cumc;cum1.assign(P3[K+1]+1,0); idc.assign(P3[K],-1); idd=idc; for(long i=0;i<P3[K];i++){ cumc[i+1]=cumc[i]+(q[K][i]>0); cumd[i+1]=cumd[i]+(p[K][i]>0); if(q[K][i]>0)idc[i]=cumc[i]; if(p[K][i]>0)idd[i]=cumd[i]; } for(long i=0;i<P3[K+1];i++) cum1[i+1]=cum1[i]+(q[K+1][i]>0);
  nc=cumc[P3[K]];nd=cumd[P3[K]];nc1=cum1[P3[K+1]];N=nc+nd;LW=N+2; L.assign(N*LW,0);E.assign((long)nc*nc1,0);
  for(int a=0;a<3;a++){ for(int c0=0;c0<3;c0++) recC(a,1,c0,1,a,c0==a,0,0); recD(a,1,0,0,a,1,a);} for(int a=0;a<3;a++)for(int b=0;b<3;b++)if(a!=b){int c=third(a,b);recC(a*3+b,2,c,1,b,0,1,0);recD(a*3+b,2,c,1,b,2,c*3+b);} 
  f=fopen((o+".op").c_str(),"wb"); int h[4]={K,nc,nd,nc1}; fwrite(h,4,4,f); for(long r=0;r<N;r++){ D*x=&L[r*LW]; vector<D> y(N); D s=0; for(int j=0;j<nc;j++){s+=x[j];y[j]=s;} s=0; for(int j=0;j<nd;j++){s+=x[nc+1+j];y[nc+j]=s;} fwrite(y.data(),8,N,f);} fwrite(E.data(),8,E.size(),f);
  vector<D> x; vector<int> wc,wd,w1; for(long i=0;i<P3[K];i++) if(q[K][i]>0){x.push_back(q[K][i]);wc.push_back(i);} for(long i=0;i<P3[K];i++) if(p[K][i]>0){x.push_back(p[K][i]);wd.push_back(i);} vector<D> x1; for(long i=0;i<P3[K+1];i++) if(q[K+1][i]>0){x1.push_back(q[K+1][i]);w1.push_back(i);} fwrite(x.data(),8,N,f);fwrite(x1.data(),8,nc1,f);fwrite(wc.data(),4,nc,f);fwrite(wd.data(),4,nd,f);fwrite(w1.data(),4,nc1,f); fclose(f);
  // pair outputs
  vector<int> Ac((long)nd*nc1),Ad(Ac.size()),Bc(Ac.size(),-1),Bd(Ac.size(),-1); 
  for(int j=0;j<nd;j++){ int v[32]; long t=wd[j]; for(int i=K-1;i>=0;i--){v[i]=t%3;t/=3;} for(int i=0;i<nc1;i++){ int c[32]; t=w1[i]; for(int s=K;s>=0;s--){c[s]=t%3;t/=3;}
      long oc=0,od=0,oc2=0,od2=0; int n=0; bool ins1=(c[1]!=v[0]&&c[1]!=v[1]); // runs from v0
      int nr=0; for(int s=0;s<K;s++){ int len=(c[s]==v[s])+(c[s+1]==v[s]); if(nr<K){oc=oc*3+len;od=od*3+v[s];} if(nr>=1&&nr<=K){oc2=oc2*3+len;od2=od2*3+v[s];} nr++; if(s+1<K&&c[s+1]!=v[s]&&c[s+1]!=v[s+1]){ if(nr<K){oc=oc*3;od=od*3+c[s+1];} if(nr>=1&&nr<=K){oc2=oc2*3;od2=od2*3+c[s+1];} nr++; } }
      (void)n; Ac[(long)j*nc1+i]=idc[oc];Ad[(long)j*nc1+i]=idd[od]; if(ins1){ // window shifted by one run starts at the inserted c1: needs K+1 runs in total -> nr>=K+1 holds since c1 is inserted
        if(nr<K+1){fprintf(stderr,"short\n");exit(1);} Bc[(long)j*nc1+i]=idc[oc2];Bd[(long)j*nc1+i]=idd[od2]; } if(idc[oc]<0||idd[od]<0||(ins1&&(idc[oc2]<0||idd[od2]<0))){fprintf(stderr,"bad output\n");exit(1);} } }
  f=fopen((o+".pair").c_str(),"wb"); fwrite(Ac.data(),4,Ac.size(),f);fwrite(Ad.data(),4,Ad.size(),f);fwrite(Bc.data(),4,Bc.size(),f);fwrite(Bd.data(),4,Bd.size(),f); fclose(f); fprintf(stderr,"K=%d nc=%d nd=%d nc1=%d\n",K,nc,nd,nc1); }
