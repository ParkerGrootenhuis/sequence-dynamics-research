// Exact solver for increment-and-annihilate in any base 4..10, from any seed word, with exact cycle detection.
//   g++ -O3 -march=native -std=c++17 ia.cpp -o ia
//   ./ia run BASE SEED MAXSTEPS [checkpoint-file]     ./ia check BASE SEED STEPS
// Each lane is one descending piece of the word as a BASE-bit mask (COLLISION_LAW.md, section 2).
// The state is compared with a reference every BASE steps (Brent: reference replaced at doubling times).
// On a repeat the exact least period is found by replaying the literal rule.
#include <bits/stdc++.h>
using namespace std;typedef uint64_t u64;typedef uint16_t u16;typedef unsigned __int128 u128;typedef vector<int> W;
static const int CAP=256;static u128 MB[16];static int B=10,TOPB=9;static u16 MASK=1023;
static u64 wraps=0,endErasures=0,fulls=0;static int maxn=0;
W literal(const W&w){W x;for(size_t i=0;i<w.size();){size_t j=i;while(j<w.size()&&w[j]==w[i])j++;
  if(j==i+1){if(w[i]==B-1){x.push_back(1);x.push_back(0);}else x.push_back(w[i]+1);}i=j;}return x;}
long charge(const W&w){long c=0;for(size_t i=1;i<w.size();i++)c+=(w[i-1]-w[i]+B)%B;return c;}
struct S{u16 x[CAP],d[CAP];int n;u64 t;};           // d: digits now doubled, erased on the next step
W word(const S&s){W w;for(int i=s.n-1;i>=0;i--)for(int q=B-1;q>=0;q--){if(s.d[i]>>q&1){w.push_back(q);w.push_back(q);}if(s.x[i]>>q&1)w.push_back(q);}return w;}
void load(S&s,const W&w){vector<pair<int,int>>r;for(size_t i=0;i<w.size();){size_t j=i;while(j<w.size()&&w[j]==w[i])j++;
   if(!i||w[i-1]<w[i])r.push_back({0,0});if(j-i==1)r.back().first|=1<<w[i];else r.back().second|=1<<w[i];i=j;}
  if(r.size()>CAP-20){fprintf(stderr,"capacity\n");exit(1);}
  memset(s.x,0,sizeof s.x);memset(s.d,0,sizeof s.d);s.n=r.size();for(int i=0;i<s.n;i++){s.x[i]=r[s.n-1-i].first;s.d[i]=r[s.n-1-i].second;}}
static bool died=false;static u64 diedAt=0;
void full(S&s){fulls++;W w=word(s);for(int k=0;k<B;k++){long c=charge(w);int f=w[0];size_t m=w.size();bool e=m>1&&(w[0]==w[1]||w[m-1]==w[m-2]);
   w=literal(w);if(w.empty()){died=true;diedAt=s.t+k+1;s.n=0;memset(s.x,0,sizeof s.x);memset(s.d,0,sizeof s.d);return;}if(e)endErasures++;else wraps+=(c+(f==B-1)-charge(w))/B;}load(s,w);s.t+=B;}
int tz(u128 x){return (u64)x?__builtin_ctzll((u64)x):64+__builtin_ctzll((u64)(x>>64));}
int hb(u128 x){return (u64)(x>>64)?127-__builtin_clzll((u64)(x>>64)):63-__builtin_clzll((u64)x);}
int window(u128&A,u128&D,int L,int carry,int&wr,bool bottom=false){
 auto fix=[&]{for(;;){u128 V=A|D,z=~V;{int cur=1,rl=B-1;while(cur*2<=rl){z&=z>>cur;cur*=2;}if(cur<rl)z&=z>>(rl-cur);}z&=(((u128)1<<hb(V))-1)&~(V^(V-1));if(!z)return true;
   int q=tz(z)-1,nx=tz(V>>(q+1))+q+1,k=(nx-q)/B,to=nx-B*k;if((q<B&&!bottom)||nx>=B*(L-1))return false;
   u128 lm=((u128)2<<q)-1,Ah=A>>nx<<to,Dh=D>>nx<<to;A&=lm;D&=lm;D=D|Dh|(A&Ah);A=(A^Ah)&~D;L-=k;wr+=k;}};
 if(!fix())return -1;
 for(int s=B-1;s>=0;s--){u128 c=(A&MB[s])<<1;if(s==B-1){c|=carry;c&=((u128)1<<(B*L))-1;}D=A&c;A^=c;if(!fix())return -1;}return L;}
void doom(const u16*x,u16*d,int n){d[0]=(x[0]<<1)&x[0]&2;for(int i=1;i<=n;i++)d[i]=((x[i]^(x[i-1]>>TOPB))<<1)&x[i]&2;}
static bool detect=true;static u16 refState[CAP],refD[CAP];static int refn=-1;static u64 reft=0,nextref=0;static bool cyc=false;
void run(S&s,u64 T){bool dk=true;alignas(64) u16 y[CAP]={0},old[CAP];
 while(s.t<T){int n=s.n;u16*x=s.x;
  if(died)break;
  if(n==0||!x[n-1]){bool al=false;for(int i=0;i<n;i++)if(x[i]){al=true;break;}
   if(!al){if(!dk){memset(s.d,0,sizeof s.d);doom(old,s.d,n);dk=true;}bool dd=false;for(int i=0;i<n;i++)if(s.d[i])dd=true;
     died=true;diedAt=dd?s.t+1:s.t;break;}}   // only doomed digits left (dies next step), or already empty
  if(s.t>=nextref){if(!dk){memset(s.d,0,sizeof s.d);doom(old,s.d,n);dk=true;}memcpy(refState,x,sizeof refState);memcpy(refD,s.d,sizeof refD);refn=n;reft=s.t;nextref=s.t?s.t*2:B;}
  else if(detect&&n==refn){u64 a,b;memcpy(&a,x+32,8);memcpy(&b,refState+32,8);if(a==b&&!memcmp(x,refState,sizeof refState)){
     if(!dk){memset(s.d,0,sizeof s.d);doom(old,s.d,n);dk=true;}if(!memcmp(s.d,refD,sizeof refD)){cyc=true;break;}}}
  int m=(n+32)&~31;u16 any=0;y[0]=((x[0]^(x[0]<<1))&MASK);
  alignas(64) u16 p[CAP];memcpy(p+1,x,2*(m-1));p[0]=0;
  for(int i=0;i<m;i++){u16 a=x[i],r=p[i],f=a^(r>>TOPB);y[i]=(f^(f<<1))&MASK;}
  for(int i=1;i<n;i++){u16 a=x[i],r=p[i],u=a-1,v=u-1;any|=(u16)(-(u16)(r<=(u16)(a^u)))|(u16)(-(u16)((u16)((v&~u)|r)==MASK));}
  if(!any){memcpy(old,x,2*m);dk=false;memcpy(x,y,2*m);s.t+=B;if(x[n]){s.n++;maxn=max(maxn,s.n);if(s.n>CAP-40){fprintf(stderr,"capacity\n");exit(1);}}continue;}
  if(!dk){memset(s.d,0,sizeof s.d);doom(old,s.d,n);dk=true;}
  static u16 e[CAP];memset(e,0,sizeof e);doom(x,e,n);int top=n+(y[n]!=0),last=n,w0=0;bool ok=true;
  auto hit=[&](int i){u16 a=x[i],r=x[i-1],u=a-1,v=u-1;return r<=(u16)(a^u)||(u16)((v&~u)|r)==MASK;};
  for(int l=n-1;l>=1&&ok;l--)if(hit(l)){int l2=l;for(int q=l-1;q>=max(1,l2-5);q--)if(hit(q))l2=q;
    int lo=l2-3,L=l==l2?6:12;bool bot=false;if(lo<1){lo=0;bot=true;}if(l+3-lo>12||lo+L>last){ok=false;break;}
    u128 A=0,D=0;for(int i=L-1;i>=0;i--){A=A<<B|x[lo+i];D=D<<B|s.d[lo+i];}
    int wr=0,M=window(A,D,L,bot?0:(x[lo-1]>>TOPB&1),wr,bot);if(M<0){ok=false;break;}
    for(int i=0;i<M;i++){y[lo+i]=(u16)(A>>(B*i))&MASK;e[lo+i]=(u16)(D>>(B*i))&MASK;}
    int z0=0;if(bot)while(z0<M&&!y[z0]&&!e[z0])z0++;      // registers emptied at the right end are dropped
    if(z0){memmove(y,y+z0,2*(top-z0));memmove(e,e+z0,2*(top-z0));for(int i=0;i<z0;i++)y[top-1-i]=e[top-1-i]=0;top-=z0;M-=z0;L-=z0;}
    int k=L-M;if(k){memmove(y+lo+M,y+lo+L,2*(top-lo-L));memmove(e+lo+M,e+lo+L,2*(top-lo-L));for(int i=0;i<k;i++)y[top-1-i]=e[top-1-i]=0;top-=k;}
    w0+=wr;last=lo;l=l2;if(bot)break;}
  if(!ok){full(s);memset(y,0,sizeof y);dk=true;continue;}
  wraps+=w0;memcpy(x,y,2*m);memcpy(s.d,e,sizeof e);s.n=top;maxn=max(maxn,top);s.t+=B;memset(y,0,sizeof y);}
 if(!dk&&!died){memset(s.d,0,sizeof s.d);doom(old,s.d,s.n);}}
string str(const W&w){string s;for(int q:w)s+=char('0'+q);return s;}W digits(const string&s){W w;for(char c:s)w.push_back(c-'0');return w;}
static size_t maxLen=0;
// Least period of a word known to repeat after D steps (literal rule).
u64 leastPeriod(const W&w0,u64 D){vector<u64>pf;u64 x=D;for(u64 p=2;p*p<=x;p++)if(x%p==0){pf.push_back(p);while(x%p==0)x/=p;}if(x>1)pf.push_back(x);
 u64 P=D;for(u64 p:pf){while(P%p==0){W w=w0;for(u64 i=0;i<P/p;i++)w=literal(w);if(w==w0)P/=p;else break;}}return P;}
int main(int c,char**v){if(c<5){puts("usage: ia run BASE SEED MAXSTEPS [checkpoint] | ia check BASE SEED STEPS");return 1;}
 string mode=v[1];B=atoi(v[2]);if(B<4||B>10){puts("BASE must be 4..10");return 1;}TOPB=B-1;MASK=(1<<B)-1;
 for(int s=0;s<B;s++)for(int i=0;i<12;i++)MB[s]|=(u128)1<<(B*i+s);
 string seed=v[3];for(char q:seed)if(q<'0'||q-'0'>=B){puts("seed digits must be below BASE");return 1;}
 u64 N=strtoull(v[4],0,10);W w=digits(seed);static S s;load(s,w);s.t=0;
 auto strip=[](const W&w){W o;for(size_t i=0;i<w.size();i++)if(i<2||w[i]!=w[i-1]||w[i]!=w[i-2])o.push_back(w[i]);return o;};
 if(mode=="check"){detect=false;for(u64 t=B;t<=N;t+=B){run(s,t);for(int i=0;i<B&&!w.empty();i++)w=literal(w);
    if(died||w.empty()){if(w.empty()&&(died||word(s).empty()))break;W q=word(s);bool ok=true;for(size_t i=1;i<q.size();i++);if(died&&!w.empty()){W y=w,z;y=literal(y);if(y.empty())break;}printf("MISMATCH (death) at %llu\n",(unsigned long long)t);return 1;}
    if(strip(word(s))!=strip(w)){printf("MISMATCH at %llu\n",(unsigned long long)t);return 1;}}
   printf("base %d seed %s: lock-step with the literal rule OK to %llu%s\n",B,seed.c_str(),(unsigned long long)N,died?" (word died, as in the literal rule)":"");return 0;}
 const char*ck=c>5?v[5]:nullptr;
 if(ck){ifstream f(ck);string a,b2;u64 tt,rt,nr,wr,ml;if(f>>tt>>a>>rt>>b2>>nr>>wr>>ml){if(a=="DONE"){puts("already finished; see the result line in this file");return 0;}
   static S r;load(r,digits(b2));memcpy(refState,r.x,sizeof refState);memcpy(refD,r.d,sizeof refD);refn=r.n;load(s,digits(a));s.t=tt;reft=rt;nextref=nr;wraps=wr;maxLen=ml;}}
 auto save=[&](){if(!ck)return;static S r;memset(&r,0,sizeof r);memcpy(r.x,refState,sizeof refState);memcpy(r.d,refD,sizeof refD);r.n=refn;string tmp=string(ck)+".tmp";
   {ofstream f(tmp);f<<s.t<<"\n"<<str(word(s))<<"\n"<<reft<<"\n"<<str(word(r))<<"\n"<<nextref<<"\n"<<wraps<<"\n"<<maxLen<<"\n";}rename(tmp.c_str(),ck);};
 auto t0=chrono::steady_clock::now();u64 s0=s.t,chunk=1000000000ull/B*B;
 while(s.t<N&&!cyc&&!died){run(s,min(N,s.t+chunk));maxLen=max(maxLen,word(s).size());save();}
 double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();char out[512];
 if(died)snprintf(out,sizeof out,"RESULT base=%d seed=%s DIES by step %llu",B,seed.c_str(),(unsigned long long)diedAt);
 else if(cyc){W cur=word(s);u64 D=s.t-reft,P=D<=4000000000ull?leastPeriod(cur,D):0;
   snprintf(out,sizeof out,"RESULT base=%d seed=%s CYCLE period=%s%llu entered-by-step=%llu found-at-step=%llu length-now=%zu",B,seed.c_str(),P?"":"divides ",(unsigned long long)(P?P:D),(unsigned long long)reft,(unsigned long long)s.t,cur.size());}
 else snprintf(out,sizeof out,"RESULT base=%d seed=%s OPEN steps=%llu no-cycle-of-period-below=%llu length-now=%zu max-length=%zu",B,seed.c_str(),(unsigned long long)s.t,(unsigned long long)(reft?reft:0),word(s).size(),maxLen);
 if(cyc){W q=word(s),m=q;u64 P=leastPeriod(q,s.t-reft);size_t lo=q.size(),hi=0;double sum=0;long er=0;for(u64 i=0;i<P;i++){lo=min(lo,q.size());hi=max(hi,q.size());sum+=q.size();size_t z=q.size();if(z>1&&(q[0]==q[1]||q[z-1]==q[z-2]))er++;if(q.size()<m.size()||(q.size()==m.size()&&q<m))m=q;q=literal(q);}
  printf("CANON %s %llu %zu %zu %.1f %ld %s\n",seed.c_str(),(unsigned long long)P,lo,hi,sum/P,er,str(m).c_str());}
 printf("%s  [%.1fs, %.2fs per 1e9 steps]\n",out,el,el/max(1.0,(double)(s.t-s0))*1e9);
 if(ck&&(cyc||died)){ofstream f(ck);f<<s.t<<"\nDONE\n0\n0\n0\n0\n0\n"<<out<<"\n";}}
