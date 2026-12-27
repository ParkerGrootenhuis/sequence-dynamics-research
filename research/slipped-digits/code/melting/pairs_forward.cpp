// PAIRS.md: the same pairs, searched from place 0 to the RIGHT, as a check.    g++ -O3 -fopenmp -std=c++20 ;  ./pairs_forward FROM TO
// Two rows A and B, each made from the other, with a run inserted behind place 0 in both steps.  All lengths at the places 1 to S are
// tried; everything else is forced.  This is the search of near_waits.cpp, faster: no copy for each choice, and the kinds (begins with a
// count or a digit) of the groups S + 1, S + 2, ... are followed while the lengths are being chosen.  Nothing is assumed about a tail.
// Printed: pairs that go on past place 30 S + 60, and those left open because the text asks for something not yet known.
#include <bits/stdc++.h>
using namespace std; static int S,LIM; const int M=2400;
struct St{signed char v[2][M],c[2][M],l[2][M];int s[2];}; // slot 2i-2: c_i, 2i-1: v_i ; s: next slot of the text of row x
struct K{signed char k[2][2];short pos[2];}; // for each text both kinds the group S+1 may have: the kind now, or -1
static inline bool put(St&t,int x,int p,int L){int s=t.s[x],i=s/2+1,d;if(s&1){if(L==3)return false;d=t.v[x][i];if(L==2)t.c[x][i+1]=d;}
 else if(L==1){d=6-t.v[x][i-1]-t.v[x][i];t.c[x][i]=d;}else{d=t.v[x][i];t.c[x][i]=d;if(L==3)t.c[x][i+1]=d;}
 t.v[1-x][p]=d;t.l[1-x][p]=L;t.s[x]=s+L;return true;}
static int go(St&t,int*q){q[0]=q[1]=S+1;while(min(q[0],q[1])<LIM){bool moved=false;for(int x=0;x<2;x++)while(q[x]<LIM+S){int L=t.c[1-x][q[x]-S];if(!L||!t.v[x][t.s[x]/2+1])break;if(!put(t,x,q[x],L))return 0;q[x]++;moved=true;}if(!moved)return 2;}return 1;}
static bool follow(St&t,K&K_){for(int y=0;y<2;y++){int x=1-y,known=(t.s[x]+1)/2;while(K_.pos[y]<=known){int L=t.c[x][K_.pos[y]++];for(int h=0;h<2;h++){int z=K_.k[y][h];if(z>=0)K_.k[y][h]=(z&&L==3)?-1:(z^(L&1));}}
  if(K_.k[y][0]<0&&K_.k[y][1]<0)return false;}return true;}
static void rec(St&t,int p,K k,long&n,vector<string>&out){if(!follow(t,k))return;int s0=t.s[0],s1=t.s[1];signed char z[4]={t.c[0][s0/2+1],t.c[0][s0/2+2],t.c[1][s1/2+1],t.c[1][s1/2+2]};
 auto back=[&]{t.s[0]=s0;t.s[1]=s1;t.c[0][s0/2+1]=z[0];t.c[0][s0/2+2]=z[1];t.c[1][s1/2+1]=z[2];t.c[1][s1/2+2]=z[3];};
 if(p>S){for(int y=0;y<2;y++)if(k.k[y][t.s[y]&1]<0)return;n++;int q[2],a=go(t,q);
  if(a){string e=(a==1?"  forward S=":"  open S=")+to_string(S)+" digit "+to_string(t.v[0][0]);int m=min(min(q[0],q[1])-1,8*S+80);for(int x=0;x<2;x++){e+=" ";for(int i=1;i<=m;i++)e+=char('0'+t.v[x][i]);e+=" ";for(int i=1;i<=m;i++)e+=char('0'+t.l[x][i]);}out.push_back(e);}
  for(int x=0;x<2;x++){int b=(x?s1:s0)/2+1;memset(t.c[x]+b,0,t.s[x]/2+4-b);memset(t.v[1-x]+S+1,0,q[x]-S);memset(t.l[1-x]+S+1,0,q[x]-S);}back();return;}
 for(int a=1;a<=3;a++)for(int b=1;b<=3;b++){if(put(t,0,p,a)&&put(t,1,p,b))rec(t,p+1,k,n,out);back();}}
int main(int c,char**w){for(S=atoi(w[1]);S<=atoi(w[2]);S++){LIM=30*S+60;long n=0;vector<string> out;for(int v0=1;v0<=3;v0++){int a=v0==1?2:1,b=6-v0-a;St t;memset(&t,0,sizeof t);t.v[0][0]=t.v[1][0]=v0;t.c[0][1]=a;t.c[1][1]=b;t.v[0][1]=b;t.v[1][1]=a;t.l[0][1]=t.l[1][1]=1;t.s[0]=t.s[1]=1;
  vector<St> q{t};int p=2;for(;p<=S&&p<=6;p++){vector<St> z;for(auto&e:q)for(int x=1;x<=3;x++)for(int y=1;y<=3;y++){St u=e;if(put(u,0,p,x)&&put(u,1,p,y))z.push_back(u);}q=z;}
  #pragma omp parallel
  {long m=0;vector<string> o;
   #pragma omp for schedule(dynamic,4)
   for(size_t i=0;i<q.size();i++)rec(q[i],p,{{{0,1},{0,1}},{1,1}},m,o);
   #pragma omp critical
   {n+=m;out.insert(out.end(),o.begin(),o.end());}}}
 sort(out.begin(),out.end());printf("S=%d forward: %ld choices, %zu go on or stay open\n",S,n,out.size());for(auto&e:out)puts(e.c_str());}}