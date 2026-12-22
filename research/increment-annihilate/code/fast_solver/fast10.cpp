// Fast exact solver for increment-and-annihilate, base 10, from seed 1.
//
// State at a time n = 0 mod 10 is cut at its ascents into descending pieces. Each piece is a 10-bit
// mask in one 16-bit SIMD lane, lane 0 at the right end. Ten generations with no wrap are
//      c = bit 9 of the lane to the right;  f = x^c;  x' = (f ^ (f<<1)) & 0x3ff
// Two tests flag every sweep in which neighbouring lanes might fuse (a wrap). Those lanes, with
// margins, are redone tick by tick in a 60-bit window. Anything unusual uses run_full(), a plain
// tick-by-tick routine for the whole word.
// Cycle test: Brent. The state is compared with a stored state at EVERY sweep.
#include <immintrin.h>
#include <bits/stdc++.h>
using namespace std;typedef uint64_t u64;typedef uint16_t u16;typedef vector<int> W;
static const int K=4,CAP=32*K;                  // 128 lanes
static inline u64 rep(int s){u64 m=0;for(int i=0;i<6;i++)m|=1ull<<(10*i+s);return m;}
static u64 MS[10],LT[11];
struct Stats{u64 wraps=0,windows=0,fulls=0,falsepos=0,clusters=0,ends=0,trip=0;int maxn=0;}st;
struct State{alignas(64) u16 x[CAP+64];alignas(64) u16 d[CAP+64];int n=0;u64 t=0;int trip=0;};

W literal(const W&w){W x;for(size_t i=0;i<w.size();){size_t j=i;while(j<w.size()&&w[j]==w[i])j++;
  if(j==i+1){if(w[i]==9){x.push_back(1);x.push_back(0);}else x.push_back(w[i]+1);}i=j;}return x;}
W word(const State&s){W w;for(int i=s.n-1;i>=0;i--)for(int d=9;d>=0;d--){if(s.d[i]>>d&1){w.push_back(d);w.push_back(d);}if(s.x[i]>>d&1)w.push_back(d);}return w;}
void load(State&s,const W&w){vector<pair<int,int>>r;for(size_t i=0;i<w.size();){size_t j=i;while(j<w.size()&&w[j]==w[i])j++;
   if(!i||w[i-1]<w[i])r.push_back({0,0});if(j-i==1)r.back().first|=1<<w[i];else r.back().second|=1<<w[i];i=j;}
  if(r.size()>CAP-4){fprintf(stderr,"capacity\n");exit(1);}
  memset(s.x,0,sizeof s.x);memset(s.d,0,sizeof s.d);s.n=r.size();for(int i=0;i<s.n;i++){s.x[i]=r[s.n-1-i].first;s.d[i]=r[s.n-1-i].second;}s.trip=0;}
long charge(const W&w){long c=0;for(size_t i=1;i<w.size();i++)c+=(w[i-1]-w[i]+10)%10;return c;}

// Reference path: ten literal generations on the digit word.
void run_full(State&s){st.fulls++;W w=word(s);
 if(s.trip){/* one doubled digit is really tripled; parity of a doomed run is irrelevant to the future */}
 for(int k=0;k<10;k++){long c=charge(w);bool e=w.size()>1&&(w[0]==w[1]||w[w.size()-1]==w[w.size()-2]);int f=w[0];w=literal(w);
   if(w.empty()){printf("EMPTY word near %llu\n",(unsigned long long)s.t);exit(0);}
   if(e)st.ends++;else st.wraps+=(c+(f==9)-charge(w))/10;}
 u64 t=s.t+10;long len=w.size();load(s,w);s.t=t;s.trip=len-(long)word(s).size();}

// Window of L lanes packed 10 bits each. Fuses lanes when two visible digits are >=10 slots apart.
// Returns the new lane count, or -1 if a fusion comes too near the margin.
typedef unsigned __int128 u128;
static inline int tz(u64 x){return __builtin_ctzll(x);} static inline int tz(u128 x){return (u64)x?__builtin_ctzll((u64)x):64+__builtin_ctzll((u64)(x>>64));}
static inline int hbit(u64 x){return 63-__builtin_clzll(x);} static inline int hbit(u128 x){return (u64)(x>>64)?127-__builtin_clzll((u64)(x>>64)):63-__builtin_clzll((u64)x);}
template<class U> static inline U gapmask(U V){U z=~V;z&=z>>1;z&=z>>2;z&=z>>4;z&=z>>1;return z&(((U)1<<hbit(V))-1)&~(V^(V-1));}
template<class U> static inline bool fuse(U&A,U&D,int&lanes,int&wr,int&trip){ // one fusion
   U V=A|D,z=gapmask(V);int q=tz(z)-1,nx=tz((U)(V>>(q+1)))+q+1,k=(nx-q)/10,to=nx-10*k;
   if(q<10||nx>=10*(lanes-1))return false;
   U lm=((U)2<<q)-1,Ah=A>>nx<<to,Dh=D>>nx<<to;A&=lm;D&=lm;
   if((D&(Ah|Dh))|(A&Dh))trip++;
   D=D|Dh|(A&Ah);A=(A^Ah)&~D;lanes-=k;wr+=k;return true;}
static u128 MB[10];
static int window_big(u128&A,u128&D,int L,int carry,int&wr,int&trip){int lanes=L;
 auto all=[&]{while(gapmask<u128>(A|D))if(!fuse<u128>(A,D,lanes,wr,trip))return false;return true;};
 if(!all())return -1;
 for(int s=9;s>=0;s--){u128 ch=(A&MB[s])<<1;if(s==9){ch|=carry;ch&=((u128)1<<(10*lanes))-1;}trip=0;D=A&ch;A^=ch;if(!all())return -1;}
 return lanes;}
// Same result for six lanes, testing all ten generations at once: with no fusion the state after the
// bits at offsets >=s have fired is A ^ (fired<<1).
static __m512i GE0,GE1,EQ0,EQ1;
static inline int window(u64&A0,u64&D0,u64 carry,int&wr,int&trip){int lanes=6;u64 A=A0,D=D0;
 const u64 M9=MS[9];u64 f=A^((A&M9)<<1)^carry,c=carry;unsigned done=0; // states 0..10: now, after offset 9,8..0
 const __m512i one=_mm512_set1_epi64(1);
 // state 0 may itself hold a gap
 while(gapmask<u64>(A|D)){if(!fuse<u64>(A,D,lanes,wr,trip))return -1;f=A^((A&M9)<<1)^carry;}
 done=1;
 for(;;){u64 lim=(1ull<<(10*lanes))-1;
  __m512i a=_mm512_set1_epi64(A),ff=_mm512_set1_epi64(f),cc=_mm512_set1_epi64(c),li=_mm512_set1_epi64(lim);
  auto part=[&](__m512i G,__m512i E,__m512i cm,__m512i&AA,__m512i&DD)->unsigned{
   __m512i ch=_mm512_and_si512(_mm512_or_si512(_mm512_slli_epi64(_mm512_and_si512(ff,G),1),cc),li);
   __m512i cn=_mm512_or_si512(_mm512_slli_epi64(_mm512_and_si512(ff,E),1),_mm512_and_si512(cc,cm));
   AA=_mm512_xor_si512(a,ch);DD=_mm512_and_si512(_mm512_and_si512(cn,li),a);
   __m512i v=_mm512_or_si512(AA,DD),z=_mm512_xor_si512(v,_mm512_set1_epi64(-1));
   z=_mm512_and_si512(z,_mm512_srli_epi64(z,1));z=_mm512_and_si512(z,_mm512_srli_epi64(z,2));z=_mm512_and_si512(z,_mm512_srli_epi64(z,4));z=_mm512_and_si512(z,_mm512_srli_epi64(z,1));
   __m512i hm=_mm512_srlv_epi64(_mm512_set1_epi64(0x7fffffffffffffffll),_mm512_lzcnt_epi64(v));
   z=_mm512_and_si512(z,hm);z=_mm512_andnot_si512(_mm512_xor_si512(v,_mm512_sub_epi64(v,one)),z);
   return _mm512_test_epi64_mask(z,z);};
  __m512i A1,D1,A2,D2;
  unsigned h=part(GE0,EQ0,_mm512_maskz_set1_epi64(2,-1),A1,D1)|part(GE1,EQ1,_mm512_setzero_si512(),A2,D2)<<8;
  h&=~((1u<<done)-1)&0x7ff;
  int i=h?__builtin_ctz(h):10;
  auto ex=[](__m512i v,int k){return (u64)_mm_cvtsi128_si64(_mm512_castsi512_si128(_mm512_maskz_compress_epi64(1<<k,v)));};
  if(i<8){A=ex(A1,i);D=ex(D1,i);}else{A=ex(A2,i-8);D=ex(D2,i-8);}
  trip=0;if(!h)break;
  while(gapmask<u64>(A|D))if(!fuse<u64>(A,D,lanes,wr,trip))return -1;
  done=i+1;if(done>10)break;
  // offsets >= 10-i have fired. The rest fire with their present contents.
  f=A&LT[i];c=0;}
 A0=A;D0=D;return lanes;}
typedef __m512i V;
static V IUP,IOTA;
static inline V up(V lo,V hi){return _mm512_permutex2var_epi16(lo,IUP,hi);}   // lane i of hi gets lane i-1
#define TERN(a,b,c,i) _mm512_ternarylogic_epi64(a,b,c,i)
struct Sweep{V nx;__mmask32 hit;};
static inline Sweep sweep(V below,V x){const V one=_mm512_set1_epi16(1),full=_mm512_set1_epi16(0x3ff),m1=_mm512_set1_epi16(-1);
 V xs=up(below,x);V f=_mm512_xor_si512(x,_mm512_srli_epi16(xs,9));
 V nx=TERN(f,_mm512_slli_epi16(f,1),full,0x28);                    // (a^b)&c
 V a=_mm512_add_epi16(x,m1);
 __mmask32 h=_mm512_cmple_epu16_mask(xs,_mm512_xor_si512(x,a));    // min(left) >= max(right)
 V b=_mm512_add_epi16(a,m1);
 V r=TERN(b,a,xs,0xBA);                                            // (b & ~a) | xs
 h=_kor_mask32(h,_mm512_cmpeq_epi16_mask(r,full));                 // a wave can clear the gap in this sweep
 (void)one;return{nx,h};}
static inline V doomed(V below,V x){V xs=up(below,x);V f0=_mm512_xor_si512(x,_mm512_srli_epi16(xs,9));  // bit 0 fires last, onto digit 1
 return _mm512_and_si512(_mm512_and_si512(_mm512_slli_epi16(f0,1),x),_mm512_set1_epi16(2));}

struct Solver{State s;alignas(64) u16 ref[CAP];int refn=-1;u64 reft=0,nextref=0;bool cyc=false;u64 cyca=0,cycb=0;
 int age; // sweeps until lane n is born
 // run until s.t==T
 void run(u64 T,bool brent){
  State&S=s;V v0,v1,v2,v3,p0,p1,p2,p3,d0,d1,d2,d3;const V Z=_mm512_setzero_si512();bool prevok=false;p0=p1=p2=p3=Z;
  u16*x=S.x;alignas(64) u16 X[CAP];u64 t=S.t;int n=S.n,ag=age;
  auto LD=[&]{v0=_mm512_load_si512(x);v1=_mm512_load_si512(x+32);v2=_mm512_load_si512(x+64);v3=_mm512_load_si512(x+96);
     d0=_mm512_load_si512(S.d);d1=_mm512_load_si512(S.d+32);d2=_mm512_load_si512(S.d+64);d3=_mm512_load_si512(S.d+96);};
  LD();V r1=refn>=0?_mm512_load_si512(ref+32):Z;
  u64 vm0,vm1;auto VM=[&]{u128 m=(((u128)1<<n)-1)&~(u128)1;vm0=(u64)m;vm1=(u64)(m>>64);};VM(); // pair lanes 1..n-1
  const V i32=_mm512_set1_epi16(32);
  while(t<T){
   if(brent){
    if(__builtin_expect(t>=nextref,0)){_mm512_store_si512(ref,v0);_mm512_store_si512(ref+32,v1);_mm512_store_si512(ref+64,v2);_mm512_store_si512(ref+96,v3);
      refn=n;reft=t;nextref=t*2;r1=v1;}
    else if(__builtin_expect(_mm512_cmpeq_epi64_mask(v1,r1)==0xff,0)){
      if(_mm512_cmpeq_epi64_mask(v0,_mm512_load_si512(ref))==0xff&&_mm512_cmpeq_epi64_mask(v2,_mm512_load_si512(ref+64))==0xff&&_mm512_cmpeq_epi64_mask(v3,_mm512_load_si512(ref+96))==0xff){
        cyc=true;cyca=reft;cycb=t;break;}}}
   Sweep a=sweep(Z,v0),b=sweep(v0,v1),c=sweep(v1,v2);V n3=v3;__mmask32 h3=0;
   if(__builtin_expect(n>94,0)){Sweep d=sweep(v2,v3);n3=d.nx;h3=d.hit;}
   u64 H0=((u64)a.hit|(u64)b.hit<<32)&vm0,H1=((u64)c.hit|(u64)h3<<32)&vm1;
   if(__builtin_expect(!(H0|H1),1)){
     p0=v0;p1=v1;p2=v2;p3=v3;prevok=true;v0=a.nx;v1=b.nx;v2=c.nx;v3=n3;t+=10;
     if(__builtin_expect(--ag<=0,0)){_mm512_store_si512(X,v0);_mm512_store_si512(X+32,v1);_mm512_store_si512(X+64,v2);_mm512_store_si512(X+96,v3);
       if(X[n]){n++;if(n>st.maxn)st.maxn=n;if(n>CAP-6){fprintf(stderr,"capacity\n");exit(1);}VM();ag=9;}else ag=1;}
     continue;}
   // ---- possible wrap
   if(prevok){d0=doomed(Z,p0);d1=doomed(p0,p1);d2=doomed(p1,p2);d3=doomed(p2,p3);prevok=false;}
   V n0=a.nx,n1=b.nx,n2=c.nx,e0=doomed(Z,v0),e1=doomed(v0,v1),e2=doomed(v1,v2),e3=doomed(v2,v3);
   int nn=n,newtrip=0,last=n;u64 dw=0;bool ok=true;u128 H=(u128)H1<<64|H0;
   auto take=[&](int from,V a0,V a1,V a2,V a3){ // lanes from..from+31
     V id=_mm512_add_epi16(IOTA,_mm512_set1_epi16(from));
     return _mm512_mask_blend_epi16(_mm512_cmpge_epu16_mask(id,_mm512_set1_epi16(64)),_mm512_permutex2var_epi16(a0,id,a1),_mm512_permutex2var_epi16(a2,id,a3));};
   do{int l=hbit(H),l2=l;H^=(u128)1<<l;
     while(H){int q=hbit(H);if(q<l2-5)break;l2=q;H^=(u128)1<<q;}   // cluster of flagged pairs
     int L,lo=l2-3;if(l==l2)L=6;else if(l+3-lo<=12)L=12;else{ok=false;break;}
     if(lo<1||lo+L>last){ok=false;break;}
     V xw=take(lo-1,v0,v1,v2,v3),dw_=take(lo,d0,d1,d2,d3);
     __m128i q=_mm512_castsi512_si128(xw);u64 q0=_mm_cvtsi128_si64(q),q1=_mm_extract_epi64(q,1);
     u64 carry=q0>>9&1;int wr=0,tr=0,m;V P,Q;const u64 E=0x03ff03ff03ff03ffull;
     if(L==6){u64 A=_pext_u64(q0,E)>>10|_pext_u64(q1,0x03ff03ff03ffull)<<30;__m128i dq=_mm512_castsi512_si128(dw_);
       u64 D=_pext_u64(_mm_cvtsi128_si64(dq),E)|_pext_u64(_mm_extract_epi64(dq,1),0x03ff03ffull)<<40;
       m=window(A,D,carry,wr,tr);
       P=_mm512_castsi128_si512(_mm_set_epi64x(_pdep_u64(A>>40,E),_pdep_u64(A,E)));Q=_mm512_castsi128_si512(_mm_set_epi64x(_pdep_u64(D>>40,E),_pdep_u64(D,E)));
     }else{alignas(64) u16 bx[32],bd[32];_mm512_store_si512(bx,xw);_mm512_store_si512(bd,dw_);u128 A=0,D=0;
       for(int i=11;i>=0;i--){A=A<<10|bx[i+1];D=D<<10|bd[i];}
       m=window_big(A,D,12,carry,wr,tr);memset(bx,0,64);memset(bd,0,64);for(int i=0;i<12;i++){bx[i]=(u16)(A>>(10*i))&1023;bd[i]=(u16)(D>>(10*i))&1023;}
       P=_mm512_load_si512(bx);Q=_mm512_load_si512(bd);st.clusters++;}
     if(m<0){ok=false;break;}
     // write m lanes at lo, drop L-m lanes above them
     int k=L-m;V sl=_mm512_set1_epi16(lo),cut=_mm512_set1_epi16(lo+m),kk=_mm512_set1_epi16(k);
     auto fix=[&](V id,V w0,V w1,V ins){V loc=_mm512_sub_epi16(id,sl);
       __mmask32 mv=_mm512_cmpge_epu16_mask(id,cut),in=_mm512_cmplt_epu16_mask(loc,_mm512_set1_epi16(m));
       V sh=_mm512_permutex2var_epi16(w0,_mm512_mask_add_epi16(IOTA,mv,IOTA,kk),w1);
       return _mm512_mask_permutexvar_epi16(sh,in,loc,ins);};
     V j0=IOTA,j1=_mm512_add_epi16(IOTA,i32),j2=_mm512_add_epi16(j1,i32),j3=_mm512_add_epi16(j2,i32);
     n0=fix(j0,n0,n1,P);n1=fix(j1,n1,n2,P);n2=fix(j2,n2,n3,P);n3=fix(j3,n3,Z,P);
     e0=fix(j0,e0,e1,Q);e1=fix(j1,e1,e2,Q);e2=fix(j2,e2,e3,Q);e3=fix(j3,e3,Z,Q);
     nn-=k;dw+=wr;newtrip+=tr;last=lo;st.windows++;if(!wr)st.falsepos++;
   }while(H);
   if(__builtin_expect(ok,1)){st.wraps+=dw;v0=n0;v1=n1;v2=n2;v3=n3;d0=e0;d1=e1;d2=e2;d3=e3;n=nn;S.trip=newtrip;t+=10;
     if(--ag<=0){_mm512_store_si512(X,v0);_mm512_store_si512(X+32,v1);_mm512_store_si512(X+64,v2);_mm512_store_si512(X+96,v3);
       if(X[n]){n++;if(n>st.maxn)st.maxn=n;ag=9;}else ag=1;}
     VM();}
   else{put4(S,v0,v1,v2,v3);_mm512_store_si512(S.d,d0);_mm512_store_si512(S.d+32,d1);_mm512_store_si512(S.d+64,d2);_mm512_store_si512(S.d+96,d3);
     S.n=n;S.t=t;run_full(S);n=S.n;t=S.t;LD();VM();ag=1;}
  }
  if(prevok){d0=doomed(Z,p0);d1=doomed(p0,p1);d2=doomed(p1,p2);d3=doomed(p2,p3);S.trip=0;}
  put4(S,v0,v1,v2,v3);_mm512_store_si512(S.d,d0);_mm512_store_si512(S.d+32,d1);_mm512_store_si512(S.d+64,d2);_mm512_store_si512(S.d+96,d3);
  S.n=n;S.t=t;age=ag;}
 static void put4(State&S,V a,V b,V c,V d){_mm512_store_si512(S.x,a);_mm512_store_si512(S.x+32,b);_mm512_store_si512(S.x+64,c);_mm512_store_si512(S.x+96,d);}
};
string str(const W&w,size_t a,size_t b){string s;for(size_t i=a;i<b;i++)s+=char('0'+w[i]);return s;}
int main(int c,char**v){for(int s=0;s<10;s++)MS[s]=rep(s);
 u16 iu[32];for(int i=0;i<32;i++)iu[i]=31+i;IUP=_mm512_loadu_si512(iu);for(int i=0;i<32;i++)iu[i]=i;IOTA=_mm512_loadu_si512(iu);
 for(int s=0;s<10;s++){MB[s]=0;for(int i=0;i<12;i++)MB[s]|=(u128)1<<(10*i+s);}
 {u64 g[16]={0},e[16]={0};LT[0]=~0ull;for(int i=1;i<=10;i++){g[i]=0;for(int s=10-i;s<10;s++)g[i]|=MS[s];e[i]=MS[10-i];LT[i]=0;for(int s=0;s<10-i;s++)LT[i]|=MS[s];}
  GE0=_mm512_loadu_si512(g);GE1=_mm512_loadu_si512(g+8);EQ0=_mm512_loadu_si512(e);EQ1=_mm512_loadu_si512(e+8);}
 string mode=v[1];u64 N=strtoull(v[2],0,10);
 W w={1};u64 n0=1000;for(u64 i=0;i<n0;i++)w=literal(w);              // step n0; the seed 1 is step 0, as in the logs
 static Solver S;load(S.s,w);S.s.t=n0;S.age=1;S.nextref=n0;
 if(mode=="check"){ // lock-step against the literal rule after every sweep
  int chunk=c>3?atoi(v[3]):10;
  for(u64 t=n0+chunk;t<=N;t+=chunk){S.run(t,false);for(int i=0;i<chunk;i++)w=literal(w);W q=word(S.s);
   W a,b;auto strip=[](const W&w){W o;for(size_t i=0;i<w.size();){size_t j=i;while(j<w.size()&&w[j]==w[i])j++;o.push_back(w[i]);if(j>i+1)o.push_back(w[i]);i=j;}return o;};
   if(strip(q)!=strip(w)||q.size()+S.s.trip!=w.size()){printf("MISMATCH at %llu len %zu+%d vs %zu\n",(unsigned long long)t,q.size(),S.s.trip,w.size());return 1;}}
  printf("lock-step OK to %llu (every %d steps)\n",(unsigned long long)N,chunk);
 }else if(mode=="log"){ // print state every million steps in the old log's format
  for(u64 t=1000000;t<=N;t+=1000000){S.run(t,true);W q=word(S.s);printf("%llu L=%zu %s %s\n",(unsigned long long)t,q.size()+S.s.trip,str(q,0,40).c_str(),str(q,q.size()-40,q.size()).c_str());}
 }else if(mode=="control"){ // plant a future state as the reference: the detector must fire exactly there
  for(u64 T:{54320ull,1234560ull,98765430ull}){
   load(S.s,w);S.s.t=n0;S.age=1;S.refn=-1;S.cyc=false;S.nextref=~0ull;S.run(T,false);W target=word(S.s);
   alignas(64) u16 keep[CAP];memcpy(keep,S.s.x,2*CAP);int kn=S.s.n;
   load(S.s,w);S.s.t=n0;S.age=1;memcpy(S.ref,keep,2*CAP);S.refn=kn;S.reft=0;S.run(T+5000000,true);
   bool good=S.cyc&&S.cycb==T;
   memcpy(S.ref,keep,2*CAP);S.ref[33]^=4;load(S.s,w);S.s.t=n0;S.age=1;S.cyc=false;S.run(T+5000000,true);
   printf("planted at %llu: %s; with one digit changed: %s\n",(unsigned long long)T,good?"found at exactly that step":"MISSED",S.cyc?"FALSE ALARM":"no alarm");}
 }else{ // run
  u64 rep_=c>3?strtoull(v[3],0,10):N;auto t0=chrono::steady_clock::now();
  if(c>4){ifstream f(v[4]);if(f){string dig;u64 tt,rt,nr,wr;string rd;f>>tt>>dig>>rt>>rd>>nr>>wr;W a,r;for(char q:dig)a.push_back(q-'0');for(char q:rd)r.push_back(q-'0');
     load(S.s,r);memcpy(S.ref,S.s.x,2*CAP);S.refn=S.s.n;load(S.s,a);S.s.t=tt;S.reft=rt;S.nextref=nr;st.wraps=wr;S.age=1;printf("resumed at %llu\n",(unsigned long long)tt);}}
  u64 s0=S.s.t;
  while(S.s.t<N&&!S.cyc){u64 t=min(N,(S.s.t/rep_+1)*rep_);S.run(t,true);
   double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();W q=word(S.s);
   printf("n=%llu len=%zu regs=%d wraps=%llu ends=%llu maxregs=%d ref=%llu full=%llu win=%llu false=%llu  %.1fs %.3fs/1e9\n",(unsigned long long)S.s.t,q.size()+S.s.trip,S.s.n,(unsigned long long)st.wraps,(unsigned long long)st.ends,st.maxn,(unsigned long long)S.reft,(unsigned long long)st.fulls,(unsigned long long)st.windows,(unsigned long long)st.falsepos,el,el/((S.s.t-s0)/1e9));fflush(stdout);
   if(c>4){State r;memset(&r,0,sizeof r);memcpy(r.x,S.ref,2*CAP);r.n=S.refn;W rw=word(r);string tmp=string(v[4])+".tmp";{ofstream f(tmp);f<<S.s.t<<"\n"<<str(q,0,q.size())<<"\n"<<S.reft<<"\n"<<str(rw,0,rw.size())<<"\n"<<S.nextref<<"\n"<<st.wraps<<"\n";}rename(tmp.c_str(),v[4]);}}
  if(S.cyc)printf("REPEAT: state at %llu equals state at %llu, difference %llu\n",(unsigned long long)S.cycb,(unsigned long long)S.cyca,(unsigned long long)(S.cycb-S.cyca));
 }}
