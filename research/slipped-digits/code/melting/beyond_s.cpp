// REPEATING_WAITS.md, Theorem D: waits without new runs beyond place S.   g++ -O3 -fopenmp -std=c++20, ./beyond_s S
// Takes every way to cut the groups 1 to S, for v_0 = 1 and 3, and writes both texts.  Tests that digits and counts there are mirrored,
// that at most S - 1 runs are inserted there, and that the digits beyond S are mirrored up to the first new run there.
// Printed: the last place at which a new run appears beyond S or a contradiction comes up.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; int S; const int M=2000;
struct St{signed char v[2][M],c[2][M];int s[2];int lone;};
struct R{long n=0,bad=0,first=0;int mx=0;map<int,long> h;};
static inline bool put(St&t,int x,int p,int L,bool&lone){int s=t.s[x],i=s/2+1,d;lone=false;if(s&1){if(L==3)return false;d=t.v[x][i];if(!d)exit(3);if(L==2)t.c[x][i+1]=d;}
 else if(L==1){d=6-t.v[x][i-1]-t.v[x][i];t.c[x][i]=d;lone=true;}else{d=t.v[x][i];t.c[x][i]=d;if(L==3)t.c[x][i+1]=d;}t.v[1-x][p]=d;t.s[x]=s+L;return true;}
static void end_(St t,R&r){int v0=t.v[0][0],a=v0==1?2:1,b=6-v0-a;auto F=[&](int d){return d==a?b:d==b?a:d;};r.n++;
 for(int p=1;p<=S;p++)r.bad+=t.v[1][p]!=F(t.v[0][p]);int m=0;for(int i=1;i<=S&&t.c[0][i];i++){r.bad+=t.c[1][i]!=F(t.c[0][i]);m=i;}r.bad+=t.lone>S-1||m<t.lone;
 int q[2]={S+1,S+1};int far=1<<30;bool dead=false;while(!dead){bool mv=false;for(int x=0;x<2&&!dead;x++)while(q[x]<far&&q[x]<M-S-9){int L=t.c[1-x][q[x]-S];if(!L||!t.v[x][t.s[x]/2+1])break;bool l;if(!put(t,x,q[x],L,l)){far=min(far,q[x]);dead=true;break;}if(l){far=min(far,q[x]);break;}
    // digits beyond S come from D places before, and are mirrored
    if(q[1-x]>q[x])r.bad+=t.v[0][q[x]]!=F(t.v[1][q[x]]);
    q[x]++;mv=true;}if(!mv)break;}
 if(far==1<<30)r.first++;else{r.mx=max(r.mx,far-S);}}
static void rec(St&t,int p,R&r){if(p>S){end_(t,r);return;}for(int L=1;L<=3;L++){St u;memcpy(&u,&t,sizeof t);bool l;if(put(u,0,p,L,l)&&put(u,1,p,L,l)){u.lone+=l;rec(u,p+1,r);}}}
int main(int c,char**w){S=atoi(w[1]);for(int v0=1;v0<=3;v0+=2){int a=v0==1?2:1,b=6-v0-a;St t;memset(&t,0,sizeof t);t.v[0][0]=t.v[1][0]=v0;t.v[0][1]=b;t.v[1][1]=a;bool l;put(t,0,1,1,l);put(t,1,1,1,l);t.lone=1;
 // iterative list of starts for threads
 vector<St> q{t};int p=2;for(;p<=S&&p<=6;p++){vector<St> n;for(auto&e:q)for(int L=1;L<=3;L++){St u=e;if(put(u,0,p,L,l)&&put(u,1,p,L,l)){u.lone+=l;n.push_back(u);}}q=n;}R z;
 #pragma omp parallel
 {R r;
  #pragma omp for schedule(dynamic,1)
  for(size_t i=0;i<q.size();i++)rec(q[i],p,r);
  #pragma omp critical
  {z.n+=r.n;z.bad+=r.bad;z.first+=r.first;z.mx=max(z.mx,r.mx);}}
 printf("S=%d v0=%d cuts %ld wrong %ld; new run or contradiction at latest at place S+%d; neither %ld\n",S,v0,z.n,z.bad,z.mx,z.first);}}