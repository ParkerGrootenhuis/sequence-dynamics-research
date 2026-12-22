// Portable exact solver, increment-and-annihilate base 10, seed 1 at step 0. Any 64-bit CPU, GCC or Clang.
//   g++ -O3 -march=native -std=c++17 portable10.cpp -o portable10
//   ./portable10 run 10000000000 1000000000 [checkpoint-file]     ./portable10 check 1000000
// Each lane is one descending piece of the word as a 10-bit mask. See COLLISION_LAW.md, section 2.
#include <bits/stdc++.h>
using namespace std;typedef uint64_t u64;typedef uint16_t u16;typedef unsigned __int128 u128;typedef vector<int> W;
static const int CAP=256;static u128 MB[10];
static u64 wraps=0,endErasures=0,fulls=0;static int maxn=0;
W literal(const W&w){W x;for(size_t i=0;i<w.size();){size_t j=i;while(j<w.size()&&w[j]==w[i])j++;
  if(j==i+1){if(w[i]==9){x.push_back(1);x.push_back(0);}else x.push_back(w[i]+1);}i=j;}return x;}
long charge(const W&w){long c=0;for(size_t i=1;i<w.size();i++)c+=(w[i-1]-w[i]+10)%10;return c;}
struct S{u16 x[CAP],d[CAP];int n;u64 t;};           // d: digits now doubled, erased on the next step
W word(const S&s){W w;for(int i=s.n-1;i>=0;i--)for(int q=9;q>=0;q--){if(s.d[i]>>q&1){w.push_back(q);w.push_back(q);}if(s.x[i]>>q&1)w.push_back(q);}return w;}
void load(S&s,const W&w){vector<pair<int,int>>r;for(size_t i=0;i<w.size();){size_t j=i;while(j<w.size()&&w[j]==w[i])j++;
   if(!i||w[i-1]<w[i])r.push_back({0,0});if(j-i==1)r.back().first|=1<<w[i];else r.back().second|=1<<w[i];i=j;}
  if(r.size()>CAP-20){fprintf(stderr,"capacity\n");exit(1);}
  memset(s.x,0,sizeof s.x);memset(s.d,0,sizeof s.d);s.n=r.size();for(int i=0;i<s.n;i++){s.x[i]=r[s.n-1-i].first;s.d[i]=r[s.n-1-i].second;}}
void full(S&s){fulls++;W w=word(s);for(int k=0;k<10;k++){long c=charge(w);int f=w[0];size_t m=w.size();bool e=m>1&&(w[0]==w[1]||w[m-1]==w[m-2]);
   w=literal(w);if(w.empty()){puts("word became empty");exit(0);}if(e)endErasures++;else wraps+=(c+(f==9)-charge(w))/10;}load(s,w);s.t+=10;}
int tz(u128 x){return (u64)x?__builtin_ctzll((u64)x):64+__builtin_ctzll((u64)(x>>64));}
int hb(u128 x){return (u64)(x>>64)?127-__builtin_clzll((u64)(x>>64)):63-__builtin_clzll((u64)x);}
int window(u128&A,u128&D,int L,int carry,int&wr){
 auto fix=[&]{for(;;){u128 V=A|D,z=~V;z&=z>>1;z&=z>>2;z&=z>>4;z&=z>>1;z&=(((u128)1<<hb(V))-1)&~(V^(V-1));if(!z)return true;
   int q=tz(z)-1,nx=tz(V>>(q+1))+q+1,k=(nx-q)/10,to=nx-10*k;if(q<10||nx>=10*(L-1))return false;
   u128 lm=((u128)2<<q)-1,Ah=A>>nx<<to,Dh=D>>nx<<to;A&=lm;D&=lm;D=D|Dh|(A&Ah);A=(A^Ah)&~D;L-=k;wr+=k;}};
 if(!fix())return -1;
 for(int s=9;s>=0;s--){u128 c=(A&MB[s])<<1;if(s==9){c|=carry;c&=((u128)1<<(10*L))-1;}D=A&c;A^=c;if(!fix())return -1;}return L;}
void doom(const u16*x,u16*d,int n){d[0]=(x[0]<<1)&x[0]&2;for(int i=1;i<=n;i++)d[i]=((x[i]^(x[i-1]>>9))<<1)&x[i]&2;}
static u16 refState[CAP];static int refn=-1;static u64 reft=0,nextref=0;static bool cyc=false;
void run(S&s,u64 T){bool dk=true;alignas(64) u16 y[CAP]={0},old[CAP];
 while(s.t<T){int n=s.n;u16*x=s.x;
  if(s.t>=nextref){memcpy(refState,x,sizeof refState);refn=n;reft=s.t;nextref=s.t*2;}
  else if(n==refn){u64 a,b;memcpy(&a,x+32,8);memcpy(&b,refState+32,8);if(a==b&&!memcmp(x,refState,sizeof refState)){cyc=true;break;}}
  int m=(n+32)&~31;u16 any=0;y[0]=((x[0]^(x[0]<<1))&1023);
  alignas(64) u16 p[CAP];memcpy(p+1,x,2*(m-1));p[0]=0;
  for(int i=0;i<m;i++){u16 a=x[i],r=p[i],f=a^(r>>9);y[i]=(f^(f<<1))&1023;}
  for(int i=1;i<n;i++){u16 a=x[i],r=p[i],u=a-1,v=u-1;any|=(u16)(-(u16)(r<=(u16)(a^u)))|(u16)(-(u16)((u16)((v&~u)|r)==1023));}
  if(!any){memcpy(old,x,2*m);dk=false;memcpy(x,y,2*m);s.t+=10;if(x[n]){s.n++;maxn=max(maxn,s.n);if(s.n>CAP-40){fprintf(stderr,"capacity\n");exit(1);}}continue;}
  if(!dk){memset(s.d,0,sizeof s.d);doom(old,s.d,n);dk=true;}
  static u16 e[CAP];memset(e,0,sizeof e);doom(x,e,n);int top=n+(y[n]!=0),last=n,w0=0;bool ok=true;
  auto hit=[&](int i){u16 a=x[i],r=x[i-1],u=a-1,v=u-1;return r<=(u16)(a^u)||(u16)((v&~u)|r)==1023;};
  for(int l=n-1;l>=1&&ok;l--)if(hit(l)){int l2=l;for(int q=l-1;q>=max(1,l2-5);q--)if(hit(q))l2=q;
    int lo=l2-3,L=l==l2?6:12;if(l+3-lo>12||lo<1||lo+L>last){ok=false;break;}
    u128 A=0,D=0;for(int i=L-1;i>=0;i--){A=A<<10|x[lo+i];D=D<<10|s.d[lo+i];}
    int wr=0,M=window(A,D,L,x[lo-1]>>9&1,wr);if(M<0){ok=false;break;}
    for(int i=0;i<M;i++){y[lo+i]=(u16)(A>>(10*i))&1023;e[lo+i]=(u16)(D>>(10*i))&1023;}
    int k=L-M;if(k){memmove(y+lo+M,y+lo+L,2*(top-lo-L));memmove(e+lo+M,e+lo+L,2*(top-lo-L));for(int i=0;i<k;i++)y[top-1-i]=e[top-1-i]=0;top-=k;}
    w0+=wr;last=lo;l=l2;}
  if(!ok){full(s);memset(y,0,sizeof y);continue;}
  wraps+=w0;memcpy(x,y,2*m);memcpy(s.d,e,sizeof e);s.n=top;maxn=max(maxn,top);s.t+=10;memset(y,0,sizeof y);}
 if(!dk){memset(s.d,0,sizeof s.d);doom(old,s.d,s.n);}}
string str(const W&w){string s;for(int q:w)s+=char('0'+q);return s;}W digits(const string&s){W w;for(char c:s)w.push_back(c-'0');return w;}
int main(int c,char**v){if(c<3){puts("usage: portable10 run N [report-every] [checkpoint] | check N | log N");return 1;}
 for(int s=0;s<10;s++)for(int i=0;i<12;i++)MB[s]|=(u128)1<<(10*i+s);
 string mode=v[1];u64 N=strtoull(v[2],0,10);W w={1};for(int i=0;i<1000;i++)w=literal(w);static S s;load(s,w);s.t=1000;
 auto strip=[](const W&w){W o;for(size_t i=0;i<w.size();i++)if(i<2||w[i]!=w[i-1]||w[i]!=w[i-2])o.push_back(w[i]);return o;};
 if(mode=="check"){for(u64 t=1010;t<=N;t+=10){run(s,t);for(int i=0;i<10;i++)w=literal(w);if(strip(word(s))!=strip(w)){printf("MISMATCH at %llu\n",(unsigned long long)t);return 1;}}puts("lock-step with the literal rule OK");return 0;}
 if(mode=="log"){for(u64 t=1000000;t<=N;t+=1000000){run(s,t);string q=str(word(s));printf("%llu %s %s\n",(unsigned long long)t,q.substr(0,40).c_str(),q.substr(q.size()-40).c_str());}return 0;}
 u64 every=c>3?strtoull(v[3],0,10):N;
 if(c>4){ifstream f(v[4]);string a,b;u64 tt,rt,nr,wr;if(f>>tt>>a>>rt>>b>>nr>>wr){load(s,digits(b));memcpy(refState,s.x,sizeof refState);refn=s.n;load(s,digits(a));s.t=tt;reft=rt;nextref=nr;wraps=wr;printf("resumed at %llu\n",(unsigned long long)tt);}}
 auto t0=chrono::steady_clock::now();u64 s0=s.t;
 while(s.t<N&&!cyc){run(s,min(N,(s.t/every+1)*every));double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();string q=str(word(s));
  printf("n=%llu len=%zu regs=%d wraps=%llu end-erasures=%llu reference=%llu %.1fs %.2fs/1e9\n",(unsigned long long)s.t,q.size(),s.n,(unsigned long long)wraps,(unsigned long long)endErasures,(unsigned long long)reft,el,el/((s.t-s0)/1e9));fflush(stdout);
  if(c>4){S r;memset(&r,0,sizeof r);memcpy(r.x,refState,sizeof refState);r.n=refn;string tmp=string(v[4])+".tmp";{ofstream f(tmp);f<<s.t<<"\n"<<q<<"\n"<<reft<<"\n"<<str(word(r))<<"\n"<<nextref<<"\n"<<wraps<<"\n";}rename(tmp.c_str(),v[4]);}}
 if(cyc)printf("REPEAT: step %llu equals step %llu\n",(unsigned long long)s.t,(unsigned long long)reft);}
