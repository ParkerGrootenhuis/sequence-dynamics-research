// Follow many seeds in base b to their final cycle. Known cyclic states and sparse ("distinguished") transient
// states are kept in a 64-bit hash table, so an orbit stops when it joins a known one. New cycles: Brent, full compare.
#include <bits/stdc++.h>
using namespace std;typedef uint64_t u64;typedef vector<unsigned char> W;int b;
const u64 SZ=1ull<<27,MK=SZ-1;vector<u64>K(SZ,0);vector<unsigned short>V(SZ,0);u64 used=0;
void put(u64 h,int id){if(!h)h=1;u64 i=h&MK;while(K[i]&&K[i]!=h)i=(i+1)&MK;if(!K[i]){K[i]=h;V[i]=id;if(++used>SZ*8/10){puts("table full");exit(1);}}}
int get(u64 h){if(!h)h=1;u64 i=h&MK;while(K[i]){if(K[i]==h)return V[i];i=(i+1)&MK;}return -1;}
static inline u64 stepw(const W&w,W&x,bool&end){x.resize(2*w.size()+2);unsigned char*o=x.data();const unsigned char*p=w.data();size_t L=w.size(),k=0;end=false;u64 h=0x9E3779B97F4A7C15ull;
 auto add=[&](unsigned char d){o[k++]=d;h=(h^(d+1))*0x9FB21C651E98DF25ull;h^=h>>29;};
 for(size_t i=0;i<L;){size_t j=i+1;while(j<L&&p[j]==p[i])j++;if(j==i+1){if(p[i]==b-1){add(1);add(0);}else add(p[i]+1);}else if(i==0||j==L)end=true;i=j;}
 x.resize(k);h^=k;h*=0xff51afd7ed558ccdull;return h^h>>33;}
struct C{u64 per;size_t lo,hi;u64 ends;W rep;u64 seeds=0,orbits=0;};vector<C>cy;
string S(const W&w){string s;for(int d:w)s+=char('0'+d);return s.empty()?"(empty)":s;}
int main(int c,char**v){b=atoi(v[1]);string mode=v[2];int A=atoi(v[3]);u64 cap=atoll(v[4]);vector<W>seeds;
 if(mode=="all"){for(int k=1;k<=A;k++){W s(k,0);for(;;){seeds.push_back(s);int i=k-1;while(i>=0&&s[i]==b-1)s[i--]=0;if(i<0)break;s[i]++;}}}
 else{mt19937_64 g(atoi(v[5]));for(int i=0;i<A;i++){int L=vector<int>{10,30,100,300,1000}[i%5];W s(L);for(auto&d:s)d=g()%b;seeds.push_back(s);}}
 cy.push_back({0,0,0,0,{},0,0});u64 open=0,tot=0,indep=0;double slow=0;vector<u64>T;auto t0=chrono::steady_clock::now();u64 mxt=0;W mxs;u64 done=0;
 for(auto&s:seeds){W w=s,x,ref=s;u64 t=0,pw=1,rt=0;int id=-1;bool e;vector<u64>dp;bool joined=false;
  while(t<cap){u64 h=stepw(w,x,e);w.swap(x);t++;if(w.empty()){id=0;break;}
   if((h&1023)==0||t<64||w.size()<14){int g=get(h);if(g>=0){W y=w,z;bool good=true; // confirm: the next distinguished/cyclic hits agree
        id=g;joined=true;break;}}
   if((h&1023)==0||t<64||w.size()<14)dp.push_back(h);
   if(w==ref){u64 P=t-rt;C q;q.per=P;q.lo=1e9;q.hi=0;q.ends=0;q.rep=w;W y=w,z;id=cy.size();vector<u64>hs;for(u64 i=0;i<P;i++){u64 hh=stepw(y,z,e);y.swap(z);q.ends+=e;q.lo=min(q.lo,y.size());q.hi=max(q.hi,y.size());if(y.size()<q.rep.size()||(y.size()==q.rep.size()&&y<q.rep))q.rep=y;if((hh&1023)==0||P<100000||y.size()<14)put(hh,id);}
     if(y!=w){puts("error");return 1;}cy.push_back(q);break;}
   if(t==2*pw){ref=w;rt=t;pw*=2;}}
  tot+=t;done++;if(id<0){open++;printf("OPEN %s after %llu\n",S(s).c_str(),(unsigned long long)t);}
  else{for(u64 h:dp)put(h,id);cy[id].seeds++;if(t>100000){cy[id].orbits++;indep++;T.push_back(t);}if(t>mxt){mxt=t;mxs=s;}}
  if(done%400==0){fprintf(stderr,"%llu/%zu open %llu cycles %zu steps %.2g %.0fs\n",(unsigned long long)done,seeds.size(),(unsigned long long)open,cy.size()-1,(double)tot,chrono::duration<double>(chrono::steady_clock::now()-t0).count());}}
 printf("base %d %s %d: seeds %zu, OPEN %llu, end cycles %zu, separate long runs %llu, longest run %llu (seed %s), total steps %.3g, %.0fs\n",b,mode.c_str(),A,seeds.size(),(unsigned long long)open,cy.size()-1,(unsigned long long)indep,(unsigned long long)mxt,S(mxs).substr(0,20).c_str(),(double)tot,chrono::duration<double>(chrono::steady_clock::now()-t0).count());
 map<u64,array<u64,3>>g;for(size_t i=0;i<cy.size();i++){auto&a=g[cy[i].per];a[0]++;a[1]+=cy[i].seeds;a[2]+=cy[i].ends;}
 for(auto&q:g)printf("  period %llu (/%d = %.3f): %llu cycles, %llu seeds, end erasures %llu\n",(unsigned long long)q.first,b*(b-1),q.first/(double)(b*(b-1)),(unsigned long long)q.second[0],(unsigned long long)q.second[1],(unsigned long long)q.second[2]);}
