// PAIRS.md: all pairs of rows A, B that make each other, with a new run behind place 0 in both steps and an endless frozen tail.
//   g++ -O3 -fopenmp -std=c++20 ;  ./pairs_from_tail FROM TO [NMAX [NMIN]]   slips FROM..TO, tails with a period of at most NMAX runs (default: all)
// With NMIN only tails with a period of NMIN..NMAX runs, and it also prints how long the longest walk gets (FIVE_RUN_TAILS.md).
// The tail has a period of n runs, the two steps make a and b new runs, a + b is a multiple of n and at most 2S.  a <= b, as the
// other order is the same pair.  The rows are built from the tail to the LEFT.  Row Y at place i is either run j = i - d of the other
// row X, or was inserted behind it.  Its digit w is known already, as its own image stands further right.  With c = length of X at
// place j + S + 1: not inserted needs c = w or c = the digit at i + 1; inserted needs c = w and gives the length 1.  So there is a choice
// only if c = w.  One row may run ahead of the other, so that each length is known when it is asked for.
// Nothing is cut off without notice: if a walk gets too long, the program stops with an error.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef signed char sc; static int S; static const int Z=20000;
struct Pair{int n,a,b,act,nd,first,v0;string A,B;};
struct State{int i[2],d[2];bool ins[2];int end,ev,gx,gv;};
// i[y]: next place of row y; d[x]: how far the runs of row x move; ins[x]: the last run made from x was inserted; end: place 1, once known;
// ev: rightmost place at which a row leaves the tail; gx, gv: row whose next length is guessed, and the guess
struct Walk{
 vector<sc> v[2],k[2]; int n,a,b; const sc*Tv,*Tk; long steps=0,jobs=0,words=0; vector<Pair> out;
 Walk(){for(int x=0;x<2;x++){v[x].assign(Z+1500,0);k[x].assign(Z+1500,0);}}
 int tail(const sc*T,int x,int i){int t=(i-Z-(x?a:0))%n;return T[t<0?t+n:t];}
 void found(int o){ // place 0 is o.  Its digit is neither of the two behind it
  int p=v[0][o+1],q=v[1][o+1];if(p==q)return;int nd=0,first=0,act=0;for(int r=1;r<=S;r++)if(k[0][o+r]!=k[1][o+r]){nd++;if(!first)first=r;}
  string e[2];for(int x=0;x<2;x++){int r=Z+1;while(r-1>o&&v[x][r-1]==tail(Tv,x,r-1)&&k[x][r-1]==tail(Tk,x,r-1))r--;int m=r-1-o;act=max(act,m);
   for(int t=1;t<=m+n;t++){if(t==m+1)e[x]+="( ";e[x]+=to_string(v[x][o+t])+"^"+to_string(k[x][o+t])+" ";}e[x]+=")";}
  if(a==b&&e[1]<e[0])swap(e[0],e[1]);
  out.push_back({n,a,b,act,nd,first,6-p-q,e[0],e[1]});}
 int longest=0; // places done in both rows, from the first event on
 void go(State s){while(true){steps++;if(s.ev>0)longest=max(longest,s.ev-max(s.i[0],s.i[1]));
   if(s.i[0]<=Z-n&&s.i[1]<=Z-n&&s.ev<=Z-n)return; // the rows must leave the tail within its first n places: otherwise move it by a period
   if(min(s.i[0],s.i[1])<1500){fprintf(stderr,"walk too long\n");exit(4);}
   if(s.end){int r=s.d[0]?1:0;if(s.i[r]-s.d[1-r]<s.end-1)return;} // one row has ended, the other has too many new runs left
   int y=-1;for(int t=0;t<2;t++){int r=s.i[0]>=s.i[1]?t:1-t,x=1-r;if(!s.d[x])continue;int j=s.i[r]-s.d[x];
     bool len=j+S>s.i[x]||(s.gx==x&&j+S==s.i[x])||(!s.d[r]&&j+S>=s.end),dig=s.i[r]>s.i[x]-s.d[r];if(len&&dig){y=r;break;}}
   if(y<0){ // each waits for the other.  This needs a + b = 2S.  Guess the one length that is missing
    int r=s.i[0]>=s.i[1]?0:1;if(!s.d[1-r])r=1-r;int x=1-r;if(s.gx>=0||s.i[r]-s.d[x]+S!=s.i[x]){fprintf(stderr,"stuck\n");exit(3);}
    for(int g=1;g<=3;g++){State u=s;u.gx=x;u.gv=g;go(u);}return;}
   int x=1-y,i=s.i[y],j=i-s.d[x],w=v[y][i];if((s.end&&i<s.end)||w==v[y][i+1])return;
   int h=(s.gx==x&&j+S==s.i[x])?s.gv:k[x][j+S],c=k[x][j+S+1],L=1+(h==w)+(c==w);bool image=true,insert=!s.ins[x]&&c==w;
   if(!s.ins[x]&&c!=w&&c!=v[y][i+1])return;
   if(s.gx==y){if(L!=s.gv)image=false;if(s.gv!=1)insert=false;}
   if(v[x][j+1]==w)image=false;
   if(insert){State u=s;if(u.gx==y)u.gx=-1;k[y][i]=1;u.i[y]=i-1;u.d[x]--;u.ins[x]=true;u.ev=max(u.ev,i);
     if(!u.d[x]){if(!u.end){u.end=i;if(u.i[x]>=i)go(u);}else if(u.end==i)found(i-1);}else go(u);}
   if(!image||(s.end&&i==s.end))return;
   k[y][i]=L;v[x][j]=w;if(s.gx==y)s.gx=-1;s.i[y]=i-1;s.ins[x]=false;if(L!=tail(Tk,y,i)||w!=tail(Tv,y,i))s.ev=max(s.ev,i);
  }}
 void run(){jobs++;for(int i=Z+1;i<Z+3*S+10;i++)for(int x=0;x<2;x++){v[x][i]=tail(Tv,x,i);k[x][i]=tail(Tk,x,i);}
  for(int i=Z;i>Z-a;i--)v[0][i]=tail(Tv,0,i);for(int i=Z;i>Z-b;i--)v[1][i]=tail(Tv,1,i);
  go({{Z,Z},{a,b},{false,false},0,-1,-1,0});}
 void word(const sc*d,const sc*l,int N){ // one word for each rotation, no repeated words
  sc c[640];for(int i=0;i<N;i++)c[i]=c[i+N]=d[i]*4+l[i];for(int r=1;r<N;r++)if(memcmp(c+r,c,N)<=0)return;
  Tv=d;Tk=l;n=N;words++;for(int g=N;g<=2*S;g+=N)for(a=1;2*a<=g;a++){b=g-a;run();}}
};
// Frozen circles of n runs: digit d and a bit e at each place, with 2 + e(j+S) - e(j+S+1) = d(j) if e(j) = 1, and = d(j-1) if e(j) = 0.
// The lengths are 2 + e(j) - e(j+1).  The places are filled in an order in which the rules can be used early.
struct Circles{int n,s;vector<int> ord;sc e[320],d[320]; int m(int j){return((j%n)+n)%n;}
 double cost(const vector<int>&o){vector<int> pos(n),last(n,0),add(n+2,0);for(int t=0;t<n;t++)pos[o[t]]=t;auto touch=[&](initializer_list<int> z){int M=0;for(int u:z)M=max(M,pos[u]);for(int u:z)last[u]=max(last[u],M);};
  for(int j=0;j<n;j++){touch({j,m(j-1),m(j+s),m(j+s+1)});touch({j,m(j+1)});}for(int q=0;q<n;q++)if(last[q]>pos[q]){add[pos[q]+1]++;add[last[q]+1]--;}double z=0;int f=0;for(int t=0;t<n;t++){f+=add[t];z+=pow(2.2,f);}return z;}
 Circles(int N):n(N),s(S%N){memset(d,0,sizeof d);memset(e,0,sizeof e);vector<char> on(n,0);
  for(int t=0;t<n;t++){int best=-1;long bv=-1;for(int q=0;q<n;q++)if(!on[q]){long val=0;for(int j:set<int>{q,m(q+1),m(q-s),m(q-s-1)}){int c=0;for(int u:set<int>{j,m(j-1),m(j+s),m(j+s+1)})c+=!on[u];val+=c==1?10000:c==2?100:c==3;}if(val>bv)bv=val,best=q;}on[best]=1;ord.push_back(best);}
  double bc=cost(ord);for(int u=1;u<n;u++){int g=__gcd(u,n);for(int sh:{1,s}){vector<int> o;vector<char> seen(n,0);for(int i=0;i<n/g;i++)for(int r=0;r<g;r++){int q=(i*u+r*sh)%n;if(!seen[q]){seen[q]=1;o.push_back(q);}}if((int)o.size()==n){double z=cost(o);if(z<bc){bc=z;ord=o;}}}}}
 bool rule(int j){int A=m(j+s),B=m(j+s+1),p=m(j-1);bool a=d[A],b=d[B];if(!d[j]){if(a&&b&&d[p]){int z=2+e[A]-e[B];if(z!=d[p]&&d[m(j+1)]==z)return false;}return true;}
  int z=d[e[j]?j:p];if(!z)return true;if(a&&b)return z==2+e[A]-e[B];if(a&&(z==3&&!e[A]||z==1&&e[A]))return false;return !(b&&(z==3&&e[B]||z==1&&!e[B]));}
 template<class F> void rec(int t,int stop,F&f){if(t==stop){f();return;}int q=ord[t];for(int z=0;z<6;z++){e[q]=z&1;d[q]=z/2+1;
   if(d[m(q-1)]!=d[q]&&d[m(q+1)]!=d[q]&&rule(q)&&rule(m(q+1))&&rule(m(q-s))&&rule(m(q-s-1)))rec(t+1,stop,f);}d[q]=0;}
};
int main(int c,char**w){int nmax=c>3?atoi(w[3]):9999,nmin=c>4?atoi(w[4]):2;setvbuf(stdout,0,_IOLBF,0);
 for(S=atoi(w[1]);S<=atoi(w[2]);S++){vector<unique_ptr<Walk>> ws(omp_get_max_threads());for(auto&u:ws)u=make_unique<Walk>();
  for(int n=nmin;n<=min(nmax,2*S);n++){Circles L(n);int sp=min(n,8);vector<array<pair<sc,sc>,8>> pre;auto f=[&]{array<pair<sc,sc>,8> z{};for(int t=0;t<sp;t++)z[t]={L.e[L.ord[t]],L.d[L.ord[t]]};pre.push_back(z);};L.rec(0,sp,f);
   #pragma omp parallel
   {Walk&u=*ws[omp_get_thread_num()];Circles l=L;
    #pragma omp for schedule(dynamic,1)
    for(size_t q=0;q<pre.size();q++){memset(l.d,0,sizeof l.d);for(int t=0;t<sp;t++){l.e[l.ord[t]]=pre[q][t].first;l.d[l.ord[t]]=pre[q][t].second;}
     auto g=[&]{sc len[320];for(int j=0;j<n;j++)len[j]=2+l.e[j]-l.e[(j+1)%n];u.word(l.d,len,n);};l.rec(sp,n,g);}}}
  long words=0,jobs=0,steps=0;vector<Pair> out;for(auto&u:ws){words+=u->words;jobs+=u->jobs;steps+=u->steps;for(auto&e:u->out)out.push_back(e);}
  auto key=[](const Pair&p){return tie(p.n,p.a,p.b,p.A,p.B);};sort(out.begin(),out.end(),[&](const Pair&p,const Pair&q){return key(p)<key(q);});
  out.erase(unique(out.begin(),out.end(),[&](const Pair&p,const Pair&q){return key(p)==key(q);}),out.end());
  int waits=0;for(auto&o:out)waits+=!o.nd;
  printf("S=%d %s: %ld tails, %ld starts, %ld steps, %zu pairs, %d of them waits\n",S,nmax<2*S?("tails up to "+to_string(nmax)).c_str():"all tails",words,jobs,steps,out.size(),waits);
  if(c>4){int l=0;for(auto&u:ws)l=max(l,u->longest);printf("  longest walk with tails of %d to %d runs: %d = S%+d\n",nmin,nmax,l,l-S);}
  for(auto&o:out)printf("  pair S=%d digit %d tail %d new %d+%d changing %d differ %d first %d A %s B %s\n",S,o.v0,o.n,o.a,o.b,o.act,o.nd,o.first,o.A.c_str(),o.B.c_str());}
}