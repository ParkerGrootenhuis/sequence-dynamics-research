// Written from the definition of the limit rule alone (SLIP_LIMIT section 1). No repository code used.
// State kept on windows: counts q_K (3^K), digits p_K (3^K, zero unless neighbours differ).
// Counts of length K need counts of length K+1; closed here by the Markov-type extension.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
typedef double D;
int K; vector<long> P3;
vector<vector<D>> q,p;          // q[j], j=0..K+1 ; p[j], j=0..K
vector<D> nq,np;
static inline int third(int a,int b){return 3-a-b;}
void marg(vector<vector<D>>&a,int top){ for(int j=top;j>=1;j--){ a[j-1].assign(P3[j-1],0); for(long i=0;i<P3[j];i++) a[j-1][i/3]+=a[j][i]; } }
// counts
void recC(long vi,int m,long ci,int n,int vl,int lb,int runs,long out){
  // runs finished before the run of vl
  D pv=p[m][vi]; if(pv==0) return;
  for(int c=0;c<3;c++){
    long c2=ci*3+c; D qc=q[n+1][c2]; if(qc==0) continue;
    int len=1+lb+(c==vl); int r=runs+1; long o=out*3+(len-1);
    if(r==K){ nq[o]+=pv*qc; continue; }
    for(int w=0;w<3;w++) if(w!=vl){
      if(c==vl) recC(vi*3+w,m+1,c2,n+1,w,0,r,o);
      else if(c==w) recC(vi*3+w,m+1,c2,n+1,w,1,r,o);
      else { // inserted
        long o2=o*3; if(r+1==K) nq[o2]+=p[m+1][vi*3+w]*qc; else recC(vi*3+w,m+1,c2,n+1,w,0,r+1,o2);
      }
    }
  }
}
void recD(long vi,int m,long ci,int n,int vl,int runs,long out){
  // out already includes vl; runs counts it
  D pv=p[m][vi]; if(pv==0) return;
  if(runs==K){ np[out]+=pv*q[n][ci]; return; }
  for(int c=0;c<3;c++){ long c2=ci*3+c; D qc=q[n+1][c2]; if(qc==0) continue;
    for(int w=0;w<3;w++) if(w!=vl){
      if(c==vl||c==w) recD(vi*3+w,m+1,c2,n+1,w,runs+1,out*3+w);
      else { long o2=out*3+c; if(runs+1==K) np[o2]+=p[m+1][vi*3+w]*qc; else recD(vi*3+w,m+1,c2,n+1,w,runs+2,o2*3+w); }
    } }
}
int main(int argc,char**argv){
  K=atoi(argv[1]); int iters=argc>2?atoi(argv[2]):80; const char*outf=argc>3?argv[3]:0;
  P3.assign(K+3,1); for(int i=1;i<K+3;i++)P3[i]=3*P3[i-1];
  q.resize(K+2); p.resize(K+1);
  q[K+1].assign(P3[K+1],0); p[K].assign(P3[K],0);
  // start: independent counts .6 .3 .1, uniform digits
  D s[3]={.6,.3,.1};
  for(long i=0;i<P3[K+1];i++){ D x=1; long t=i; for(int j=0;j<K+1;j++){x*=s[t%3];t/=3;} q[K+1][i]=x; }
  for(long i=0;i<P3[K];i++){ long t=i; int prev=-1; bool ok=true; for(int j=0;j<K;j++){int a=t%3; if(a==prev)ok=false; prev=a; t/=3;} if(ok) p[K][i]=1.0/(3.0*(1L<<(K-1))); }
  D g=0,gold=0;
  for(int it=0;it<iters;it++){
    marg(q,K+1); marg(p,K);
    g=1; for(int a=0;a<3;a++)for(int b=0;b<3;b++) if(a!=b) g+=p[2][a*3+b]*q[1][third(a,b)];
    nq.assign(P3[K],0); np.assign(P3[K],0);
    for(int a=0;a<3;a++){ for(int c0=0;c0<3;c0++) recC(a,1,c0,1,a,c0==a,0,0); recD(a,1,0,0,a,1,a); }
    // start at an inserted count c1 between v0,v1
    for(int a=0;a<3;a++)for(int b=0;b<3;b++) if(a!=b){ int c=third(a,b);
      if(K==1){ nq[0]+=p[2][a*3+b]*q[1][c]; np[c]+=p[2][a*3+b]*q[1][c]; }
      else { recC(a*3+b,2,c,1,b,0,1,0); recD(a*3+b,2,c,1,b,2,c*3+b); } }
    D tq=0,tp=0; for(D x:nq)tq+=x; for(D x:np)tp+=x;
    if(it==0) fprintf(stderr,"mass check: counts %.15f digits %.15f growth %.15f\n",tq,tp,g);
    for(D&x:nq)x/=tq; for(D&x:np)x/=tp;
    if(it==0){ vector<D> a1(P3[K-1],0),a2(P3[K-1],0),b1(P3[K-1],0),b2(P3[K-1],0); for(long i=0;i<P3[K];i++){a1[i/3]+=nq[i];a2[i%P3[K-1]]+=nq[i];b1[i/3]+=np[i];b2[i%P3[K-1]]+=np[i];}
      D e1=0,e2=0; for(long i=0;i<P3[K-1];i++){e1+=fabs(a1[i]-a2[i]);e2+=fabs(b1[i]-b2[i]);} fprintf(stderr,"stationarity defect: counts %.2e digits %.2e\n",e1,e2);}
    D diff=0; for(long i=0;i<P3[K];i++) diff+=fabs(nq[i]-q[K][i])+fabs(np[i]-p[K][i]);
    // extension
    vector<D> m1(P3[K-1],0); for(long i=0;i<P3[K];i++) m1[i/3]+=nq[i];
    for(long i=0;i<P3[K+1];i++){ long l=i/3, r=i%P3[K], mid=l%P3[K-1]; D den=m1[mid]; q[K+1][i]= den>0? nq[l]*nq[r]/den:0; }
    p[K]=np;
    if(it%10==9||it==iters-1) fprintf(stderr,"it %d g=%.16f  |change|_1=%.3e\n",it+1,g,diff);
    if(diff<1e-15) break;
  }
  marg(q,K+1); marg(p,K);
  g=1; for(int a=0;a<3;a++)for(int b=0;b<3;b++) if(a!=b) g+=p[2][a*3+b]*q[1][third(a,b)];
  printf("K=%d g=%.15f q=(%.12f %.12f %.12f) d=(%.12f %.12f %.12f)\n",K,g,q[1][0],q[1][1],q[1][2],p[1][0],p[1][1],p[1][2]);
  long sq=0,sp=0; for(D x:q[K]) sq+=x>0; for(D x:p[K]) sp+=x>0; printf("  support: %ld count words, %ld digit words of length %d\n",sq,sp,K);
  if(outf){ FILE*f=fopen(outf,"wb"); int k=K; fwrite(&k,4,1,f); fwrite(q[K+1].data(),8,P3[K+1],f); fwrite(p[K].data(),8,P3[K],f); fclose(f);} 
}
