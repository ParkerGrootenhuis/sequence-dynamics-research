// Same method as steady.cpp, two threads, started from a shorter window by the Markov-type extension.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <omp.h>
using namespace std; typedef double D;
int K; vector<long> P3; vector<vector<D>> q,p; static inline int third(int a,int b){return 3-a-b;}
void marg(vector<vector<D>>&a,int top){ for(int j=top;j>=1;j--){ a[j-1].assign(P3[j-1],0); for(long i=0;i<P3[j];i++) a[j-1][i/3]+=a[j][i]; } }
struct W{ vector<D> nq,np;
 void recC(long vi,int m,long ci,int n,int vl,int lb,int runs,long out){ D pv=p[m][vi]; if(pv==0) return;
  for(int c=0;c<3;c++){ long c2=ci*3+c; D qc=q[n+1][c2]; if(qc==0) continue; int len=1+lb+(c==vl); int r=runs+1; long o=out*3+(len-1); if(r==K){ nq[o]+=pv*qc; continue; }
    for(int w=0;w<3;w++) if(w!=vl){ if(c==vl) recC(vi*3+w,m+1,c2,n+1,w,0,r,o); else if(c==w) recC(vi*3+w,m+1,c2,n+1,w,1,r,o);
      else { long o2=o*3; if(r+1==K) nq[o2]+=p[m+1][vi*3+w]*qc; else recC(vi*3+w,m+1,c2,n+1,w,0,r+1,o2); } } } }
 void recD(long vi,int m,long ci,int n,int vl,int runs,long out){ D pv=p[m][vi]; if(pv==0) return; if(runs==K){ np[out]+=pv*q[n][ci]; return; }
  for(int c=0;c<3;c++){ long c2=ci*3+c; D qc=q[n+1][c2]; if(qc==0) continue; for(int w=0;w<3;w++) if(w!=vl){ if(c==vl||c==w) recD(vi*3+w,m+1,c2,n+1,w,runs+1,out*3+w);
      else { long o2=out*3+c; if(runs+1==K) np[o2]+=p[m+1][vi*3+w]*qc; else recD(vi*3+w,m+1,c2,n+1,w,runs+2,o2*3+w); } } } } };
int main(int argc,char**argv){ K=atoi(argv[1]); int iters=atoi(argv[2]); FILE*f=fopen(argv[3],"rb"); int k0; if(fread(&k0,4,1,f)!=1) return 1;
  P3.assign(K+3,1); for(int i=1;i<K+3;i++)P3[i]=3*P3[i-1]; vector<D> a(P3[k0+1]),b(P3[k0]); if(fread(a.data(),8,a.size(),f)!=a.size()||fread(b.data(),8,b.size(),f)!=b.size()) return 1; fclose(f);
  auto ext=[&](vector<D> x,int len,int to){ while(len<to){ vector<D> m(P3[len-1],0); for(long i=0;i<P3[len];i++) m[i/3]+=x[i]; vector<D> y(P3[len+1],0); for(long i=0;i<P3[len+1];i++){ long l=i/3,r=i%P3[len],mid=l%P3[len-1]; D den=m[mid]; if(den>0) y[i]=x[l]*x[r]/den; } x.swap(y); len++; } return x; };
  q.resize(K+2); p.resize(K+1); q[K+1]=ext(a,k0+1,K+1); p[K]=ext(b,k0,K); a.clear(); b.clear();
  W w[2]; D g=0; for(int it=0;it<iters;it++){ marg(q,K+1); marg(p,K); g=1; for(int a=0;a<3;a++)for(int b=0;b<3;b++) if(a!=b) g+=p[2][a*3+b]*q[1][third(a,b)];
    for(int t=0;t<2;t++){ w[t].nq.assign(P3[K],0); w[t].np.assign(P3[K],0); }
    // tasks: start digit, left count, next digit...  split on (v0,c0) and inserted starts
    struct J{int type,a,b;}; vector<J> js; for(int a=0;a<3;a++){ for(int c0=0;c0<3;c0++) js.push_back({0,a,c0}); js.push_back({1,a,0}); } for(int a=0;a<3;a++)for(int b=0;b<3;b++) if(a!=b){ js.push_back({2,a,b}); js.push_back({3,a,b}); }
    #pragma omp parallel for schedule(dynamic,1) num_threads(2)
    for(int j=0;j<(int)js.size();j++){ W&z=w[omp_get_thread_num()]; int a=js[j].a,b=js[j].b,c=third(a,b); switch(js[j].type){ case 0: z.recC(a,1,b,1,a,b==a,0,0);break; case 1: z.recD(a,1,0,0,a,1,a);break; case 2: z.recC(a*3+b,2,c,1,b,0,1,0);break; case 3: z.recD(a*3+b,2,c,1,b,2,c*3+b);break; } }
    vector<D>&nq=w[0].nq; vector<D>&np=w[0].np; for(long i=0;i<P3[K];i++){nq[i]+=w[1].nq[i];np[i]+=w[1].np[i];}
    D tq=0,tp=0; for(D x:nq)tq+=x; for(D x:np)tp+=x; for(D&x:nq)x/=tq; for(D&x:np)x/=tp; D dc=0,dd=0; for(long i=0;i<P3[K];i++){dc+=fabs(nq[i]-q[K][i]);dd+=fabs(np[i]-p[K][i]);}
    printf("it %d g=%.16f masses %.15f %.15f change counts %.3e digits %.3e\n",it+1,g,tq,tp,dc,dd); fflush(stdout);
    vector<D> m1(P3[K-1],0); for(long i=0;i<P3[K];i++) m1[i/3]+=nq[i];
    #pragma omp parallel for num_threads(2)
    for(long i=0;i<P3[K+1];i++){ long l=i/3,r=i%P3[K],mid=l%P3[K-1]; D den=m1[mid]; q[K+1][i]=den>0?nq[l]*nq[r]/den:0; } p[K]=np; if(dc+dd<3e-15) break; }
  f=fopen(argv[4],"wb"); fwrite(&K,4,1,f); fwrite(q[K+1].data(),8,P3[K+1],f); fwrite(p[K].data(),8,P3[K],f); fclose(f); }
