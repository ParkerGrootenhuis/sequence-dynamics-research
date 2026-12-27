// REPEATING_WAITS.md, section 4: how close do rows that repeat come to a wait?   g++ -O3 -fopenmp -std=c++20, ./near_waits S MAXDIFF
// Two rows A and B, each made from the other, with a run inserted behind place 0 in both steps.  In a wait A and B have the same
// lengths at the places 1 to S.  Here at most MAXDIFF of them may differ.  All choices are tried; everything else is forced.
// Printed: the pairs that go on past place 30 S + 60, by the number of places that differ, and those left undecided.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; int S,MD,LIM; const int M=4000;
struct St{ signed char v[2][M],c[2][M],l[2][M]; int s[2]; }; // slot 2i-2: c_i, 2i-1: v_i ; s: next slot of the text of row x
struct R{map<int,long> alive,cross;map<int,string> ex;long nodes=0,failmax=0;};
// put group p of the text of row x (it is the run p of row 1-x), length L
static inline bool put(St&t,int x,int p,int L){int s=t.s[x];int i=s/2+1,d;if(s&1){if(L==3)return false;d=t.v[x][i];if(L==2)t.c[x][i+1]=d;}
 else if(L==1){d=6-t.v[x][i-1]-t.v[x][i];t.c[x][i]=d;}else{d=t.v[x][i];t.c[x][i]=d;if(L==3)t.c[x][i+1]=d;}
 t.v[1-x][p]=d;t.l[1-x][p]=L;t.s[x]=s+L;return true;}
static int go(St&t,int&p){ // each text goes on by itself as far as it can.  0 contradiction, 1 alive, 2 crossing
 int q[2]={S+1,S+1};while(min(q[0],q[1])<LIM){bool moved=false;for(int x=0;x<2;x++)while(q[x]<LIM+S){int L=t.c[1-x][q[x]-S];if(!L)break;
   int s=t.s[x],i=s/2+1;if(!t.v[x][i])break; // the digit in reach must be known
   if(!put(t,x,q[x],L)){p=q[x];return 0;}q[x]++;moved=true;}
  if(!moved){p=min(q[0],q[1]);return 2;}}
 p=min(q[0],q[1]);return 1;}static void rec(St&t,int p,int diff,R&r){if(p>S){r.nodes++;int q;St*u=new St(t);int a=go(*u,q);if(a==0)r.failmax=max(r.failmax,(long)q);else{(a==1?r.alive:r.cross)[diff]++;if(!r.ex.count(diff)&&a==1){string e="v0="+to_string(t.v[0][0]);for(int x=0;x<2;x++){e+=x?" | B ":" A ";for(int i=1;i<=S+6;i++)e+=to_string(u->v[x][i])+"^"+to_string(u->l[x][i])+(i==S?" / ":" ");}r.ex[diff]=e;}}delete u;return;}
 int s0=t.s[0],s1=t.s[1];signed char k[4]={t.c[0][s0/2+1],t.c[0][s0/2+2],t.c[1][s1/2+1],t.c[1][s1/2+2]};
 for(int a=1;a<=3;a++)for(int b=1;b<=3;b++){if(diff+(a!=b)>MD)continue;if(put(t,0,p,a)&&put(t,1,p,b))rec(t,p+1,diff+(a!=b),r);
  t.s[0]=s0;t.s[1]=s1;t.c[0][s0/2+1]=k[0];t.c[0][s0/2+2]=k[1];t.c[1][s1/2+1]=k[2];t.c[1][s1/2+2]=k[3];}}
int main(int c,char**w){S=atoi(w[1]);MD=atoi(w[2]);LIM=30*S+60;R tot[4];
 for(int v0=1;v0<=3;v0++){int a=v0==1?2:1,b=6-v0-a;St t;memset(&t,0,sizeof t);t.v[0][0]=t.v[1][0]=v0;t.c[0][1]=a;t.c[1][1]=b;t.v[0][1]=b;t.v[1][1]=a;t.l[0][1]=t.l[1][1]=1;t.s[0]=t.s[1]=1; // group 1 = c_1 alone
  // split by the first places
  vector<pair<St,int>> q{{t,0}};int p=2;for(;p<=S&&p<=4;p++){vector<pair<St,int>> n;for(auto&e:q)for(int x=1;x<=3;x++)for(int y=1;y<=3;y++){St u=e.first;int d=e.second+(x!=y);if(d<=MD&&put(u,0,p,x)&&put(u,1,p,y))n.push_back({u,d});}q=n;}
  #pragma omp parallel
  {R r;
   #pragma omp for schedule(dynamic,1)
   for(size_t i=0;i<q.size();i++)rec(q[i].first,p,q[i].second,r);
   #pragma omp critical
   {R&z=tot[v0];for(auto&e:r.alive)z.alive[e.first]+=e.second;for(auto&e:r.cross)z.cross[e.first]+=e.second;for(auto&e:r.ex)z.ex.insert(e);z.nodes+=r.nodes;z.failmax=max(z.failmax,r.failmax);}
  }
  R&z=tot[v0];printf("S=%d v0=%d choices %ld, last contradiction at place %ld; go on:",S,v0,z.nodes,z.failmax);for(auto&e:z.alive)printf(" [%d differ] %ld",e.first,e.second);printf("; undecided:");for(auto&e:z.cross)printf(" [%d] %ld",e.first,e.second);puts("");
  if(!z.ex.empty())printf("   %s\n",z.ex.begin()->second.c_str());}
}