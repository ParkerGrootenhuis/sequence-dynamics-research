// The building blocks of slip S, counted family by family. The argument is in ../../LOOP_BLOCKS.md.
//   g++ -O3 -march=native -fopenmp -std=c++17 -o families families.cpp && ./families S [ORDER]
// ORDER changes the numbering of the past classes, and with it the whole search, but not the result.
// S = 1 to 6: under a second. S = 7: about two minutes with 15 threads.
//
// A run is one number, 3 * (length - 1) + (digit - 1). W = S + 2 runs are a window. Boundary t lies before run t.
// f[t], fc: past class. g[t], gc: future class. R[f][g]: may this past be followed by this future?
// A[t]: the futures at boundary t that are not yet known to give a cut. uf: past classes used. rk: order of the classes.
// ffl, gfl: the class after changing the last (first) run of the window, if that run has length 1.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<int> V;
int S,W; int n,nf,ng; vector<array<int,9>> nxt; vector<V> win; V fc,gc; vector<vector<char>> R;
inline int L(int x){return x/3+1;} inline int D(int x){return x%3+1;}
bool good(const int*w,int m){ // is the last run consistent with those before it
 int t=m-1; if(t&&D(w[t])==D(w[t-1]))return 0; int j=t-S; if(j>=1&&L(w[t])!=D(w[j])&&L(w[t])!=D(w[j-1]))return 0;
 j=t-S-1; if(j>=1&&L(w[j])!=1+(L(w[t-1])==D(w[j]))+(L(w[t])==D(w[j])))return 0; return 1;}
bool loop(const int*r,int n){ if(n<2)return 0; for(int j=0;j<n;j++){int p=D(r[(j+n-1)%n]),d=D(r[j]),a=L(r[(j+S)%n]),b=L(r[(j+S+1)%n]); if(p==d||(a!=p&&a!=d)||L(r[j])!=1+(a==d)+(b==d))return 0;} return 1;}
V rk; // order of the classes for the choice of the start
typedef array<u64,7> B; vector<B> RB; vector<array<vector<int>,9>> inv; vector<vector<int>> dist, cn, cp; // inv[g][x]: futures g' with x g' = g
#define EACH for(int z=0;z<7;z++)
V ffl,gfl; vector<B> T1,T2; // other class if the last / first run of the window is a free one; futures that are cut for every choice
inline int other(int x,int p){return 6-D(x)-p-1;}  // a run of length 1: the third digit
struct Dfs{ int r[600],f[600],g[600],wi[600]; B A[600]; const B*Fs[600]; char vr[600]; vector<char> uf; int st,cs; u64 nodes=0,skel=0; unsigned __int128 found=0; u64 len[600]={0}; int maxcomp=0;
 vector<int> seen,que; int stamp=0;
 bool isv(int j){return r[j]<3&&D(r[j-1])==D(r[j+1]);}
 bool enter(int m,int x){ B s{}; if(m>W){ const B&o=A[m-1]; EACH{u64 w=o[z]; while(w){int gg=z*64+__builtin_ctzll(w);w&=w-1;for(int h:inv[gg][x])s[h>>6]|=1ull<<(h&63);}} } int fm=f[m]; const B&Q=RB[fm]; if(m==W)s=Q; else EACH s[z]&=Q[z];
  if(m>=W+1){ vr[m-2]=isv(m-2); if(m-1>=W) Fs[m-1]= vr[m-2]?&T2[wi[m-1]]:&T1[wi[m-1]]; }
  if(m-W>=W) g[m-W]=gc[wi[m]]; int dd=dist[cs][fm]; const char*Rm=R[fm].data(); int f2=ffl[wi[m]]; const char*R2=f2>=0?R[f2].data():Rm; int lo=max(W,2*W-dd);
  for(int i=lo;i<=m-W;i++) if(Rm[g[i]]&&R2[g[i]]){ if(vr[i]){int g2=gfl[wi[i+W]]; if(g2<0||!Rm[g2]||!R2[g2])continue;} const B&c=*Fs[i]; EACH s[z]&=~c[z]; }
  for(int i=max(lo,m-W+1);i<=m-2;i++) if(loop(r+i,m-i)){ int a=D(r[i]),b=D(r[m-1]); if(vr[i]){int a2=other(r[i],D(r[i+1]))+1; if(a2==b)continue; if(r[m-1]<3&&a2==other(r[m-1],D(r[m-2]))+1)continue;} if(r[m-1]<3&&other(r[m-1],D(r[m-2]))+1==a)continue; const B&c=*Fs[i]; EACH s[z]&=~c[z]; }
  A[m]=s; u64 q=0; EACH q|=s[z]; return q; }
 bool back(int v){ stamp++; que.clear(); que.push_back(v); seen[v]=stamp; for(size_t h=0;h<que.size();h++)for(int y:cn[que[h]]){ if(y==cs)return 1; if(seen[y]!=stamp&&!uf[y]&&rk[y]>=rk[cs]){seen[y]=stamp;que.push_back(y);} } return 0; }
 bool allowed(int m,int x,int y){ if(r[m-2]<3&&D(r[m-3])==D(x)&&other(r[m-2],D(x))<D(r[m-2])-1)return 0; f[m]=fc[y]; if(uf[f[m]]||rk[f[m]]<rk[cs])return 0; return enter(m,x)&&back(f[m]); }
 int q[1200],F[600],G[600],Fw[600],Gw[600],id[600];
 u64 close(int m){int n=m-W; for(int i=0;i<2*n;i++)q[i]=r[i%n]; if(!loop(q,n)){puts("BAD");exit(1);} int nv=0;
  for(int i=0;i<n;i++){int p=D(q[(i+n-1)%n]),e=D(q[i+1]); id[i]=-1; if(q[i]<3&&p==e){ if(other(q[i],p)<D(q[i])-1)return 0; id[i]=nv++; }}
  for(int t=0;t<n;t++){int w=t>=W?t:t+n; while(w>m)w-=n; Fw[t]=wi[w]; int e=t+W; while(e>m)e-=n; while(e<W)e+=n; Gw[t]=wi[e]; }
  static thread_local vector<array<int,3>> con; con.clear(); static thread_local V un; un.assign(nv,0);
  for(int i=0;i<n;i++)for(int k=i+2;k<n;k++){int a=k-i,b=n-a; if(b<2)continue; int fi=id[(i+n-1)%n],gi=id[i],fk=id[k-1],gk=id[k]; int vi=fi>=0?fi:gi,vk=fk>=0?fk:gk; int bad=0,tot=0;
   for(int x=0;x<=(vi>=0);x++)for(int y=0;y<=(vk>=0);y++){ tot++; bool c;
     if(a>=W&&b>=W){int Fi=x&&fi>=0?ffl[Fw[i]]:fc[Fw[i]],Gi=x&&fi<0?gfl[Gw[i]]:gc[Gw[i]],Fk=y&&fk>=0?ffl[Fw[k]]:fc[Fw[k]],Gk=y&&fk<0?gfl[Gw[k]]:gc[Gw[k]]; if(Fi<0||Gi<0||Fk<0||Gk<0){puts("flip");exit(1);} c=R[Fi][Gk]&&R[Fk][Gi];}
     else { V z(q,q+2*n); auto fl=[&](int j){int v=other(q[j],D(q[(j+1)%n])); z[j]=v;z[j+n]=v;}; if(x)fl(fi>=0?(i+n-1)%n:i); if(y)fl(fk>=0?k-1:k); c=loop(z.data()+i,a)&&loop(z.data()+k,b);}
     if(c)bad|=1<<(2*x+y); }
   if(!bad)continue; if(vi<0&&vk<0)return 0; if(vi<0){un[vk]|=(bad&1)|((bad>>1&1)<<1);} else if(vk<0){un[vi]|=(bad&1)|((bad>>2&1)<<1);} else if(bad==15)return 0; else con.push_back({vi,vk,bad}); }
  for(int v=0;v<nv;v++)if(un[v]==3)return 0;
  // number of choices that avoid every cut, part by part
  V co(nv,-1);u64 total=1; for(int s=0;s<nv;s++)if(co[s]<0){V p{s};co[s]=0;for(size_t h=0;h<p.size();h++)for(auto&c:con)for(int e:{0,1})if(c[e]==p[h]&&co[c[1-e]]<0){co[c[1-e]]=p.size();p.push_back(c[1-e]);} int z=p.size(); maxcomp=max(maxcomp,z); if(z>26){puts("PART TOO LARGE");exit(1);} vector<array<int,3>> cc; for(auto&c:con)if(find(p.begin(),p.end(),c[0])!=p.end())cc.push_back({co[c[0]],co[c[1]],c[2]});
    u64 w=0;for(u64 b=0;b<(1ull<<z);b++){bool ok=1;for(int e=0;e<z&&ok;e++)if(un[p[e]]>>(b>>e&1)&1)ok=0;for(size_t e=0;e<cc.size()&&ok;e++)if(cc[e][2]>>(2*(b>>cc[e][0]&1)+(b>>cc[e][1]&1))&1)ok=0;w+=ok;} if(!w)return 0; total*=w; }
  // a pattern that repeats when turned gives every block several times
  int turn=0;for(int s=0;s<n;s++)if(equal(q,q+n,q+s))turn++; if(total%turn){puts("TURN");exit(1);} total/=turn; skel++; found+=total; len[n]+=total; return total; }
 void go(int m){ nodes++; int v=wi[m];
  for(int x=0;x<9;x++){int y=nxt[v][x]; if(y<0)continue; r[m]=x; wi[m+1]=y; if(y==st){close(m+1);continue;} if(!allowed(m+1,x,y))continue; uf[fc[y]]=1; go(m+1); uf[fc[y]]=0; } }
 void init(int s){uf.assign(nf,0);seen.assign(nf,0);memset(vr,0,sizeof vr);st=s;cs=fc[s];for(int i=0;i<W;i++)r[i]=win[s][i]; wi[W]=s;f[W]=fc[s];uf[fc[s]]=1;enter(W,0);}
};int main(int c,char**a){ S=atoi(a[1]);W=S+2;int ord=c>2?atoi(a[2]):0; vector<V> Q{{}}; for(int t=0;t<W+1;t++){vector<V> q;for(auto&w:Q)for(int x=0;x<9;x++){V u=w;u.push_back(x);if(good(u.data(),u.size()))q.push_back(u);}Q.swap(q);}
 map<V,int> id; vector<array<int,3>> ed; for(auto&w:Q){V p(w.begin(),w.end()-1),q(w.begin()+1,w.end());int x=id.emplace(p,id.size()).first->second,y=id.emplace(q,id.size()).first->second;ed.push_back({x,y,w.back()});}
 int N0=id.size(); for(;;){vector<char>i(N0),o(N0);for(auto&e:ed){o[e[0]]=1;i[e[1]]=1;}vector<array<int,3>>k;for(auto&e:ed)if(i[e[0]]&&o[e[1]])k.push_back(e);if(k.size()==ed.size())break;ed.swap(k);}
 V re(N0,-1);vector<V> rev(N0);for(auto&p:id)rev[p.second]=p.first; for(auto&e:ed)for(int z:{e[0],e[1]})if(re[z]<0){re[z]=n++;win.push_back(rev[z]);} array<int,9> none;none.fill(-1);nxt.assign(n,none);vector<array<int,9>>prv(n,none); for(auto&e:ed){int x=re[e[0]],y=re[e[1]];nxt[x][e[2]]=y;prv[y][win[x][0]]=x;}
 auto cls=[&](vector<array<int,9>>&t,int&m){V k(n,0);m=1;for(;;){map<array<int,10>,int>M;V q(n);for(int i=0;i<n;i++){array<int,10>s;for(int x=0;x<9;x++)s[x]=t[i][x]<0?-1:k[t[i][x]];s[9]=k[i];q[i]=M.emplace(s,M.size()).first->second;}k=q;if((int)M.size()==m)return k;m=M.size();}}; fc=cls(nxt,nf);gc=cls(prv,ng);
 R.assign(nf,vector<char>(ng,2));for(int i=0;i<n;i++)for(int j=0;j<n;j++){int v=i;for(int t=0;t<W&&v>=0;t++)v=nxt[v][win[j][t]];char q=v>=0; if(v>=0&&v!=j){puts("?");return 1;}char&z=R[fc[i]][gc[j]];if(z!=2&&z!=q){puts("classes wrong");return 1;}z=q;}
 if(ng>448){puts("too large");return 1;} RB.assign(nf,B{}); for(int i=0;i<nf;i++)for(int j=0;j<ng;j++)if(R[i][j]==1)RB[i][j>>6]|=1ull<<(j&63); else R[i][j]=0;
 inv.resize(ng);{set<array<int,3>> q;for(int j=0;j<n;j++)for(int x=0;x<9;x++)if(prv[j][x]>=0)q.insert({gc[prv[j][x]],x,gc[j]});for(auto&e:q)inv[e[0]][e[1]].push_back(e[2]);}
 cn.resize(nf);{set<pair<int,int>>q;for(int i=0;i<n;i++)for(int y:nxt[i])if(y>=0)q.insert({fc[i],fc[y]});for(auto&e:q)cn[e.first].push_back(e.second);}
 dist.assign(nf,V(nf,0));for(int s=0;s<nf;s++){V d(nf,1000);vector<int>q{s};d[s]=0;for(size_t h=0;h<q.size();h++)for(int y:cn[q[h]])if(d[y]>d[q[h]]+1){d[y]=d[q[h]]+1;q.push_back(y);}for(int e=0;e<nf;e++)dist[e][s]=d[e];}
 {map<V,int> wid;for(int i=0;i<n;i++)wid[win[i]]=i; ffl.assign(n,-1);gfl.assign(n,-1); vector<set<int>> gs(ng); for(int i=0;i<n;i++){V w=win[i]; if(w[W-1]<3){w[W-1]=other(w[W-1],D(w[W-2]));auto q=wid.find(w);if(q!=wid.end())ffl[i]=fc[q->second];} w=win[i]; if(w[0]<3){w[0]=other(w[0],D(w[1]));auto q=wid.find(w);if(q!=wid.end()){gfl[i]=gc[q->second];gs[gc[i]].insert(gfl[i]);}}}
 auto star=[&](B s){B o=s;for(int j=0;j<ng;j++)for(int h:gs[j])if(!(s[h>>6]>>(h&63)&1))o[j>>6]&=~(1ull<<(j&63));return o;}; T1.resize(n);T2.resize(n);for(int i=0;i<n;i++){T1[i]=star(RB[fc[i]]);B s=RB[fc[i]];if(ffl[i]>=0)EACH s[z]&=RB[ffl[i]][z];T2[i]=star(s);}}
 rk.resize(nf);iota(rk.begin(),rk.end(),0); if(ord==1)reverse(rk.begin(),rk.end()); if(ord>=2){mt19937 q(ord);shuffle(rk.begin(),rk.end(),q);}
 V sts(n);iota(sts.begin(),sts.end(),0);sort(sts.begin(),sts.end(),[&](int x,int y){return rk[fc[x]]<rk[fc[y]];}); printf("S=%d windows %d past classes %d future classes %d order %d\n",S,n,nf,ng,ord);fflush(stdout);
 u64 N=0,F=0,K=0;int mc=0;vector<u64>h(600);
 #pragma omp parallel for schedule(dynamic,1) reduction(+:N,F,K)
 for(int q=0;q<n;q++){Dfs*d=new Dfs;d->init(sts[q]);d->go(W);N+=d->nodes;F+=(u64)d->found;K+=d->skel;
  #pragma omp critical
  {for(int i=0;i<600;i++)h[i]+=d->len[i];mc=max(mc,d->maxcomp);} delete d;}
 printf("%llu blocks in %llu families, largest part %d, %llu steps\n  runs:count",F,K,mc,N);for(int i=0;i<600;i++)if(h[i])printf(" %d:%llu",i,h[i]);puts("");}