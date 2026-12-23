// Distinct-degree factorisation over GF(q) for a SMALL prime q (n*(q-1)^2 < 998244353), using NTT
// products over the integers mod 998244353 reduced mod q, and Newton/Barrett reduction mod F.
// Made for degree 13,697, where research/nc4/code/ddf.c (which needs large NTT-friendly primes) is slow.
// Input: q n c_0 ... c_n (low to high, monic). Output like ddf.c: squarefree check, factor degrees.
// Self-check: the degrees must sum to n. Written for this repository.
#include <bits/stdc++.h>
using namespace std; typedef uint32_t u; typedef uint64_t U; typedef vector<u> V;
const u M=998244353; u q; 
u pw(U a,U e,U m){U r=1;for(;e;e>>=1,a=a*a%m)if(e&1)r=r*a%m;return r;}
int LG,SZ; V rt; 
void init(int need){LG=0;while((1<<LG)<need)LG++;SZ=1<<LG;rt.assign(SZ,1);for(int s=1;s<SZ;s<<=1){u w=pw(3,(M-1)/(2*s),M);rt[s]=1;for(int i=1;i<s;i++)rt[s+i]=(U)rt[s+i-1]*w%M;}}
void dif(V&a){for(int s=SZ/2;s;s>>=1)for(int i=0;i<SZ;i+=2*s){u*x=&a[i],*y=x+s,*w=&rt[s];for(int j=0;j<s;j++){u p=x[j],r=y[j];u t=p+r;x[j]=t>=M?t-M:t;y[j]=(U)(p+M-r)*w[j]%M;}}}
void dit(V&a){for(int s=1;s<SZ;s<<=1)for(int i=0;i<SZ;i+=2*s){u*x=&a[i],*y=x+s,*w=&rt[s];for(int j=0;j<s;j++){u p=x[j],r=(U)y[j]*w[j]%M;u t=p+r;x[j]=t>=M?t-M:t;y[j]=p>=r?p-r:p+M-r;}}
 reverse(a.begin()+1,a.end());u iv=pw(SZ,M-2,M);for(auto&v:a)v=(U)v*iv%M;}
V F;int n;V Fh,Gh;V G; // Fh: NTT of F; G = floor(x^(2n-2)/F), Gh its NTT
void trim(V&a){while(a.size()&&!a.back())a.pop_back();}
V mul(const V&a,const V&b){if(a.empty()||b.empty())return{};V x(a),y(b);x.resize(SZ);y.resize(SZ);dif(x);dif(y);for(int i=0;i<SZ;i++)x[i]=(U)x[i]*y[i]%M;dit(x);x.resize(a.size()+b.size()-1);for(auto&v:x)v%=q;return x;}
V red(V c){trim(c);if((int)c.size()<=n)return c;V h(c.begin()+n,c.end());int d=h.size();h.resize(SZ);dif(h);for(int i=0;i<SZ;i++)h[i]=(U)h[i]*Gh[i]%M;dit(h);
 V Q(h.begin()+(n-2),h.begin()+(n-2)+d);for(auto&v:Q)v%=q;Q.resize(SZ);dif(Q);for(int i=0;i<SZ;i++)Q[i]=(U)Q[i]*Fh[i]%M;dit(Q);
 V r(n);for(int i=0;i<n;i++)r[i]=(c[i]+q-Q[i]%q)%q;trim(r);return r;}
V mm(const V&a,const V&b){return red(mul(a,b));}
V sq(const V&a){if(a.empty())return{};V x(a);x.resize(SZ);dif(x);for(auto&v:x)v=(U)v*v%M;dit(x);x.resize(2*a.size()-1);for(auto&v:x)v%=q;return red(x);}
void rem(V&a,const V&b){ // a mod b, naive with lazy reduction
 u iv=pw(b.back(),q-2,q);int db=b.size()-1;while((int)a.size()>db){u c=(U)(a.back()%q)*iv%q;int s=a.size()-1-db;if(c){u m=q-c;for(int j=0;j<=db;j++)a[s+j]=(a[s+j]+m*b[j])%q;}a.pop_back();trim(a);}}
V gcd(V a,V b){trim(a);trim(b);while(b.size()){rem(a,b);swap(a,b);}u iv=pw(a.back(),q-2,q);for(auto&v:a)v=(U)v*iv%q;return a;}
V divx(V a,const V&b){int db=b.size()-1;V Q(a.size()-db);for(int i=a.size()-1;i>=db;i--){u c=a[i]%q;Q[i-db]=c;if(c){u m=q-c;for(int j=0;j<=db;j++)a[i-db+j]=(a[i-db+j]+m*b[j])%q;}}return Q;}
int main(){cin>>q>>n;F.resize(n+1);for(auto&v:F)cin>>v;int N0=n;assert((U)(n+1)*(q-1)*(q-1)<M);V D(n);for(int i=1;i<=n;i++)D[i-1]=(U)F[i]*(i%q)%q;
 V g=gcd(F,D);printf("p=%u degree %d: gcd(F,F') has degree %d%s\n",q,n,(int)g.size()-1,g.size()>1?" (NOT squarefree: use another prime)":" (squarefree)");fflush(stdout);if(g.size()>1)return 0;
 init(2*n);
 // G by schoolbook division of x^(2n-2) by F
 {V a(2*n-1);a[2*n-2]=1;G=divx(a,F);}
 auto setF=[&]{Fh=F;Fh.resize(SZ);dif(Fh);Gh=G;Gh.resize(SZ);dif(Gh);};setF();
 V h{0,1};vector<int> deg;V rest=F;int restn=n;const int B=24;int i=0;
 while(2*(i+1)<=restn){vector<V> hs;V acc{1};int st=i;
  for(int b=0;b<B&&2*(i+1)<=restn;b++){V x=h;int bit=31-__builtin_clz(q);for(int z=bit-1;z>=0;z--){x=sq(x);if(q>>z&1)x=mm(x,h);}h=x;i++;hs.push_back(h);V d=h;if(d.size()<2)d.resize(2);d[1]=(d[1]+q-1)%q;trim(d);acc=mm(acc,d);}
  V g=acc.empty()?rest:gcd(rest,acc);
  if(g.size()>1){for(size_t j=0;j<hs.size()&&g.size()>1;j++){V d=hs[j];if(d.size()<2)d.resize(2);d[1]=(d[1]+q-1)%q;trim(d);V e=d.empty()?g:gcd(g,d);int de=e.size()-1,k=st+j+1;if(de){assert(de%k==0);for(int c=0;c<de/k;c++)deg.push_back(k);g=divx(g,e);rest=divx(rest,e);restn-=de;}}}
 }
 if(restn)deg.push_back(restn);sort(deg.begin(),deg.end());assert(accumulate(deg.begin(),deg.end(),0)==N0);
 printf("FACTOR DEGREES p=%u:",q);for(int d:deg)printf(" %d",d);puts("");}
