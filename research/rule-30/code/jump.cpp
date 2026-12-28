// Exact size of the k-step jump function of an elementary cellular automaton.
// The cell k steps ahead is a Boolean function of 2k+1 cells now. For each k:
//   terms, degree : number of monomials and degree of its XOR-of-ANDs formula
//   LR RL IN OUT  : nodes (without the constants) of its reduced decision diagram,
//                   reading cells left to right, right to left, centre first, ends first
// Usage: jump RULE KMAX
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <unordered_map>
#include <vector>
using namespace std;
typedef uint64_t u64;
static const u64 M[6]={0xAAAAAAAAAAAAAAAAull,0xCCCCCCCCCCCCCCCCull,0xF0F0F0F0F0F0F0F0ull,
                       0xFF00FF00FF00FF00ull,0xFFFF0000FFFF0000ull,0xFFFFFFFF00000000ull};
int n; vector<u64> T;
static u64 var(int b,u64 w){ return b<6 ? M[b] : (((w>>(b-6))&1)? ~0ull:0ull); }
// order[i] = cell read i-th; it is index bit n-1-i. Each word is simulated on its own.
void table(int rule,int k,const vector<int>&order){
  vector<int> bit(n); for(int i=0;i<n;i++) bit[order[i]]=n-1-i;
  u64 words = n>6 ? 1ull<<(n-6) : 1; T.assign(words,0);
  #pragma omp parallel for
  for(long long w=0;w<(long long)words;w++){
    u64 c[64]; for(int p=0;p<n;p++) c[p]=var(bit[p],w);
    for(int s=1;s<=k;s++) for(int p=0;p<n-2*s;p++){
      u64 l=c[p],m=c[p+1],r=c[p+2],o=0;
      if(rule==30) o=l^(m|r); else
      for(int v=0;v<8;v++) if(rule>>v&1) o|=((v&4)?l:~l)&((v&2)?m:~m)&((v&1)?r:~r);
      c[p]=o; }
    T[w]=c[0]; }
}
struct H{ size_t operator()(u64 x)const{ x^=x>>31; x*=0x9E3779B97F4A7C15ull; return x^(x>>29);} };
vector<unordered_map<u64,uint32_t,H>> U; uint32_t nxt;
uint32_t build(int lev,u64 off){   // lev = variables left
  if(!lev) return (T[off>>6]>>(off&63))&1;
  uint32_t a=build(lev-1,off), b=build(lev-1,off+(1ull<<(lev-1)));
  if(a==b) return a;
  auto r=U[lev].emplace((u64)a<<32|b,nxt); if(r.second) nxt++;
  return r.first->second; }
u64 bdd(){ U.clear(); U.resize(n+1); nxt=2; build(n,0); return nxt-2; }
void anf(u64&terms,int&deg){
  for(int b=0;b<6&&b<n;b++) for(auto&x:T) x^=(x&~M[b])<<(1<<b);
  for(int b=6;b<n;b++){ u64 s=1ull<<(b-6); for(u64 i=0;i<T.size();i++) if(i&s) T[i]^=T[i^s]; }
  terms=0;deg=0; u64 lim = n<6 ? (1ull<<(1<<n))-1 : ~0ull;
  for(u64 w=0;w<T.size();w++) for(u64 x=T[w]&lim;x;x&=x-1){ terms++;
    int d=__builtin_popcountll(w<<6|__builtin_ctzll(x)); if(d>deg)deg=d; } }
int main(int c,char**v){ int rule=atoi(v[1]),K=atoi(v[2]);
  printf("rule %d\n k cells terms degree LR RL IN OUT\n",rule);
  for(int k=1;k<=K;k++){ n=2*k+1; vector<int> o[4];
    for(int i=0;i<n;i++){o[0].push_back(i);o[1].push_back(n-1-i);}
    o[2].push_back(k); for(int d=1;d<=k;d++){o[2].push_back(k-d);o[2].push_back(k+d);}
    o[3].assign(o[2].rbegin(),o[2].rend());
    u64 s[4],t;int d; for(int j=0;j<4;j++){table(rule,k,o[j]); s[j]=bdd();}
    anf(t,d);
    printf("%2d %3d %llu %d %llu %llu %llu %llu\n",k,n,(unsigned long long)t,d,
      (unsigned long long)s[0],(unsigned long long)s[1],(unsigned long long)s[2],(unsigned long long)s[3]);
    fflush(stdout);} }
