// FREE_DIGITS.md, by Claude: all walks and pairs for a slip S from tails whose LENGTHS repeat every d runs, for all digits at once.
//   g++ -O3 -std=c++20 ;  ./free_digits_exact S d [SECONDS]
// As pairs_from_tail.cpp, but the digits of the tail are g = a + b variables: the real period of the tail divides g.  A variable gets a value only
// when a rule asks for it, and then each value is tried.  Fewer than 2S new runs (Theorem T).
// It counts hits: if a = b, a pair may be counted twice, with the rows exchanged.  No simplification, so this is a check of free_digits.py.
#include <bits/stdc++.h>
using namespace std; typedef signed char sc; static int S,d; static const int Z=6000;
struct State{int i[2],d[2];bool ins[2];int end,ev;};
static int v[2][Z+1500]; static sc k[2][Z+1500]; static sc dom[1500]; static int a,b,g; static vector<int> K,D; static long steps=0,pairs_=0,waits=0; static int best=0,bg=0; static map<int,int> L; static map<int,long> lens;
static string wit; static double t0,lim; static double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
static int md(int x,int m){x%=m;return x<0?x+m:x;}
static bool one(int m){return !(m&(m-1));}
static int tid(int x,int i){return md(i-Z-(x?a:0),g);}
static int tk(int x,int i){return K[md(i-Z-(x?a:0),d)];}
static void found(int o){pairs_++;int nd=0;for(int r=1;r<=S;r++)nd+=k[0][o+r]!=k[1][o+r];int m=0;for(int x=0;x<2;x++){int r=Z+1;while(r-1>o&&v[x][r-1]==tid(x,r-1)&&k[x][r-1]==tk(x,r-1))r--;m=max(m,r-1-o);}lens[m]++;if(!nd)waits++;}
static void go(State s){while(true){
  if(((++steps)&0xfffff)==0&&now()-t0>lim){printf("S=%d d=%d stopped (time)\n",S,d);exit(5);}
  if(s.ev>0){int l=s.ev-max(s.i[0],s.i[1]);if(l>L[g])L[g]=l;if(l>best){best=l;bg=g;wit="";for(int j=0;j<g;j++){int m=dom[j];wit+=one(m)?char('1'+__builtin_ctz(m)):'?';}wit+=" a="+to_string(a);}}
  if(s.i[0]<=Z-d&&s.i[1]<=Z-d&&s.ev<=Z-d)return;
  if(min(s.i[0],s.i[1])<1500){fprintf(stderr,"too long\n");exit(4);}
  if(s.end){int r=s.d[0]?1:0;if(s.i[r]-s.d[1-r]<s.end-1)return;}
  int y=-1;for(int t=0;t<2;t++){int r=s.i[0]>=s.i[1]?t:1-t,x=1-r;if(!s.d[x])continue;int j=s.i[r]-s.d[x];bool len=j+S>s.i[x]||(!s.d[r]&&j+S>=s.end),dig=s.i[r]>s.i[x]-s.d[r];if(len&&dig){y=r;break;}}
  if(y<0){fprintf(stderr,"stuck\n");exit(3);}
  int x=1-y,i=s.i[y],j=i-s.d[x],w=v[y][i],p=v[y][i+1],q=v[x][j+1];int h=k[x][j+S],c=k[x][j+S+1],hb=1<<(h-1),cb=1<<(c-1);
  // decide a free digit only if a rule asks for it
  int need=-1;auto same=[&](int u,int z){if(u!=z&&(dom[u]&dom[z])){if(!one(dom[u]))need=u;else if(!one(dom[z]))need=z;}};
  if(!one(dom[w])&&(dom[w]&(hb|cb)))need=w;if(need<0)same(w,p);if(need<0)same(w,q);
  if(need<0&&!s.ins[x]&&dom[w]!=cb&&!one(dom[p])&&(dom[p]&cb))need=p;
  if(need>=0){sc o=dom[need];for(int z=1;z<=4;z*=2)if(o&z){dom[need]=z;go(s);}dom[need]=o;return;}
  auto eq=[&](int u,int z){return u==z||(one(dom[u])&&dom[u]==dom[z]);};
  if((s.end&&i<s.end)||eq(w,p))return;
  int Ln=1+(dom[w]==hb)+(dom[w]==cb);bool image=true,insert=!s.ins[x]&&dom[w]==cb;
  if(!s.ins[x]&&dom[w]!=cb&&dom[p]!=cb)return;
  if(eq(q,w))image=false;
  if(insert){State u=s;k[y][i]=1;u.i[y]=i-1;u.d[x]--;u.ins[x]=true;u.ev=max(u.ev,i);
    if(!u.d[x]){if(!u.end){u.end=i;if(u.i[x]>=i)go(u);}else if(u.end==i)found(i-1);}else go(u);}
  if(!image||(s.end&&i==s.end))return;
  k[y][i]=Ln;v[x][j]=w;s.i[y]=i-1;s.ins[x]=false;if(Ln!=tk(y,i)||w!=tid(y,i))s.ev=max(s.ev,i);
 }}
int main(int n,char**A){S=atoi(A[1]);d=atoi(A[2]);lim=n>3?atof(A[3]):60;t0=now();int cls=0;
 for(int m=0;m<1<<d;m++){vector<int> e(d);for(int j=0;j<d;j++)e[j]=m>>j&1;K.assign(d,0);D.assign(d,0);for(int j=0;j<d;j++)K[j]=2+e[j]-e[(j+1)%d];
  bool ok=true;for(int r=1;r<d&&ok;r++){vector<int> z(e);rotate(z.begin(),z.begin()+r,z.end());if(z<=e)ok=false;}if(!ok)continue; // one word for each rotation, shortest period d
  for(int j=0;j<d;j++){for(int x=1;x<=3;x++)if((x==K[(j+S)%d])==(e[j]==1)&&(x==K[(j+S+1)%d])==(e[(j+1)%d]==0))D[j]|=1<<(x-1);if(!D[j])ok=false;}
  if(ok)for(int j=0;j<d;j++)if(D[j]==D[(j+1)%d]&&one(D[j]))ok=false;if(!ok)continue;cls++;
  for(g=d;g<2*S;g+=d)for(a=1;a<g;a++){b=g-a;if(a>b)continue;for(int j=0;j<g;j++)dom[j]=D[j%d];
   for(int i=Z+1;i<Z+3*S+10;i++)for(int x=0;x<2;x++){v[x][i]=tid(x,i);k[x][i]=tk(x,i);}
   for(int i=Z;i>Z-a;i--)v[0][i]=tid(0,i);for(int i=Z;i>Z-b;i--)v[1][i]=tid(1,i);
   go({{Z,Z},{a,b},{false,false},0,-1});}}
 string ln;for(auto&z:lens)ln+=" "+to_string(z.first)+"x"+to_string(z.second);
 if(cls)printf("S=%d d=%d: %d patterns, longest walk %d = S%+d, pairs %ld (changing part x number:%s), waits %ld\n",S,d,cls,best,best-S,pairs_,ln.c_str(),waits);
 return waits?1:0;}
