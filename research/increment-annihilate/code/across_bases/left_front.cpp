// Left front of base 10 from seed 1 (step 0). Depth of a digit = sum of gaps (x_i - x_{i+1}) mod 10 from the
// leftmost digit, i.e. its site distance from the left edge. For every wrap, record the depth of its LEFT survivor.
// For windows of D=2^m sites, test: window(n) == window(n - 9*2^m) whenever no wrap had left depth < D in between,
// and window(n) != window(n - 9*2^(m-1)).
#include <bits/stdc++.h>
using namespace std;typedef uint64_t u64;
int DELAY;int main(int c,char**v){DELAY=atoi(v[2]);u64 N=atoll(v[1]),T0=100000;const int B=10,R=8192,M=9;  // m=1..8 -> D=2..256
 vector<int>w={1},x;vector<u64>H[M+1];for(int m=1;m<=M;m++)H[m].assign(R,0);
 vector<u64>lastw(1024,0);bool any[1024]={};vector<u64>hist(1024,0);int mind=1<<30;u64 mindat=0,bad=0,leftErase=0,chargeBad=0;
 const int NS=6;int SL[NS]={0,1,2,3,5,10};u64 vs[M+1][NS]={},cs[M+1][NS]={};u64 ok[M+1]={},clean[M+1]={},viol[M+1]={},half[M+1]={},halfclean[M+1]={};double digs[M+1]={};u64 nd=0;
 auto charge=[&](vector<int>&w){long s=0;for(size_t i=1;i<w.size();i++)s+=(w[i-1]-w[i]+B)%B;return s;};
 long C=charge(w);
 for(u64 n=0;n<N;n++){
  // window hashes at time n
  {u64 h[M+1];for(int m=1;m<=M;m++)h[m]=1469598103934665603ull;int dep=0;size_t i=0;
   for(int m=1;m<=M;m++){int D=1<<m;while(i<w.size()&&dep<D){h[m]=(h[m]^(w[i]*1000+dep+1))*1099511628211ull;
       for(int q=m+1;q<=M;q++)h[q]=(h[q]^(w[i]*1000+dep+1))*1099511628211ull;
       if(n>=T0)digs[m]+=0; if(i+1<w.size())dep+=(w[i]-w[i+1]+B)%B;else dep=1<<30;i++;}
     if(n>=T0)digs[m]+=i;}
   if(n>=T0)nd++;
   for(int m=1;m<=M;m++){H[m][n%R]=h[m];int D=1<<m;u64 p=9ull<<m;
     if(n>=T0+2*p){bool e=H[m][(n-p)%R]==h[m];   // lastw[D-1]: last wrap with left depth <D, at step index of the *new* state
       ok[m]+=e;for(int s=0;s<NS;s++){int Q=min(1023,D-1+SL[s]);bool cl=!any[Q]||lastw[Q]+p<=n;if(cl&&!e)vs[m][s]++;if(cl)cs[m][s]++;}
       bool cl0=!any[D-1]||lastw[D-1]+p<=n;clean[m]+=cl0;bool hf=H[m][(n-p/2)%R]==h[m];half[m]+=hf;if(cl0&&hf)halfclean[m]++;}}}
  // one literal step, with bridge accounting
  x.clear();size_t L=w.size();int lastSurv=-1;long gapSum=0;int depth=0,survDepth=0;long newC=0;
  vector<int>runStart;size_t i=0;int firstErased=0;
  // collect runs
  vector<pair<size_t,size_t>>runs;while(i<L){size_t j=i;while(j<L&&w[j]==w[i])j++;runs.push_back({i,j});i=j;}
  if(runs[0].second-runs[0].first>1){leftErase++;printf("LEFT END ERASED at step %llu\n",(unsigned long long)n);}
  vector<int>dep(L);dep[0]=0;for(size_t k=1;k<L;k++)dep[k]=dep[k-1]+(w[k-1]-w[k]+B)%B;
  int prevSurv=-1;bool bridged=false;
  for(auto&r:runs){bool single=r.second-r.first==1;
   if(!single){bridged=true;continue;}
   int cidx=r.first;
   if(prevSurv>=0&&bridged){ // bridge between prevSurv and cidx
     long S=dep[cidx]-dep[prevSurv];int a=w[prevSurv],cc=w[cidx];
     int a2=(a==9)?0:a+1;int cf=(cc==9)?1:cc+1;long nw=(a2-cf+B)%B+(cc==9?1:0);
     long loss=S-nw;if(loss<0||loss%B){chargeBad++;}
     if(loss>0&&n+1>=T0){int d=min(dep[prevSurv],1023);hist[d]+=loss/B;if(d<mind){mind=d;mindat=n+1;}
       for(int q=d;q<1024;q++){any[q]=true;lastw[q]=n+1+DELAY;}}}
   bridged=false;prevSurv=cidx;}
  for(auto&r:runs)if(r.second-r.first==1){int a=w[r.first];if(a==9){x.push_back(1);x.push_back(0);}else x.push_back(a+1);}
  w.swap(x);if(w.empty()){puts("empty");return 0;}
 }
 printf("steps %llu (stats from %llu). left-end erasures %llu, bridge accounting errors %llu\n",(unsigned long long)N,(unsigned long long)T0,(unsigned long long)leftErase,(unsigned long long)chargeBad);
 printf("shallowest wrap left-survivor depth: %d (at step %llu)\n",mind,(unsigned long long)mindat);
 printf("wraps by left depth (sites):");long cum=0;for(int d=0;d<1024;d++)if(hist[d]){cum+=hist[d];if(d<200||d%50==0)printf(" %d:%llu",d,(unsigned long long)hist[d]);}printf("  total %ld\n",cum);
 printf("violations if clean means no wrap with left depth < D+slack (slack 0,5,10,15,20,30):\n");for(int m=4;m<=M;m++){printf(" D=%d:",1<<m);for(int s=0;s<NS;s++)printf(" %llu/%llu",(unsigned long long)vs[m][s],(unsigned long long)cs[m][s]);puts("");}
 printf("D sites | mean digits | period 9*D: holds | windows clean | violations(clean&&!holds) | half-period equal (clean)\n");
 for(int m=1;m<=M;m++){u64 t=nd-2*(9ull<<m);printf("%4d | %6.1f | %.6f | %.6f | %llu | %llu\n",1<<m,digs[m]/nd,(double)ok[m]/t,(double)clean[m]/t,(unsigned long long)viol[m],(unsigned long long)halfclean[m]);}
}
