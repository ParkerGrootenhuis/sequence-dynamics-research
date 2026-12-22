// Fast register machine: bits stored at slot (digit - n) mod b, so a tick touches O(1) bits per register.
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long ull;
int b,nw;struct Reg{vector<ull>w;vector<int>d;/*doomed digits*/};
long n=0;
inline int slot(int x){long s=(x-n)%b;return s<0?s+b:s;}
inline bool get(Reg&r,int s){return r.w[s>>6]>>(s&63)&1;}inline void flip(Reg&r,int s){r.w[s>>6]^=1ull<<(s&63);}
int below(Reg&r,int s){/*largest set slot <=s or -1*/if(s<0)return-1;int i=s>>6;ull x=r.w[i]&(~0ull>>(63-(s&63)));while(1){if(x)return i*64+63-__builtin_clzll(x);if(--i<0)return-1;x=r.w[i];}}
int above(Reg&r,int s){if(s>=b)return-1;int i=s>>6;ull x=r.w[i]&(~0ull<<(s&63));while(1){if(x)return i*64+__builtin_ctzll(x);if(++i>=nw)return-1;x=r.w[i];}}
int hi(Reg&r){int s=slot(b-1),q=below(r,s);if(q<0)q=below(r,b-1);int h=q<0?-1:(int)(((q+n)%b+b)%b);for(int x:r.d)h=max(h,x);return h;}
int lo(Reg&r){int s=slot(0),q=above(r,s);if(q<0)q=above(r,0);int h=q<0?9999999:(int)(((q+n)%b+b)%b);for(int x:r.d)h=min(h,x);return h;}
int main(int c,char**v){b=atoi(v[1]);long K=atol(v[2]);long lim=atol(v[3]);bool dump=c>4;nw=(b+63)/64;
 deque<Reg>R;auto nr=[&]{return Reg{vector<ull>(nw),{}};};
 R.push_back(nr());flip(R[0],3);R.push_back(nr());flip(R[1],0);flip(R[1],1);
 long k=0;vector<char>o;
 while(k<K&&n<lim){size_t m=R.size();o.assign(m,0);int s=slot(b-1);
  for(size_t i=0;i<m;i++){R[i].d.clear();if(get(R[i],s)){o[i]=1;flip(R[i],s);}}
  n++;int s1=slot(1),s0=slot(0);
  for(size_t i=0;i<m;i++)if(o[i]){if(i+1==R.size())R.push_back(nr());Reg&g=R[i+1];if(get(g,s1)){flip(g,s1);g.d.push_back(1);}else flip(g,s1);flip(g,s0);}
  while(R.size()&&hi(R[0])<0)R.pop_front();
  for(size_t i=1;i<R.size();i++)if(hi(R[i])<0){R.erase(R.begin()+i);k++;printf("%ld V\n",n);i--;}
  for(size_t i=0;i+1<R.size();){int L=lo(R[i+1]),H=hi(R[i]);if(L>=H){Reg&r=R[i],&l=R[i+1];k++;
     bool dl=count(l.d.begin(),l.d.end(),H),dr=count(r.d.begin(),r.d.end(),H);int p=slot(H);bool al=get(l,p),ar=get(r,p);
     printf("%ld %d %zu %zu %d\n",n,(dl||dr)?3:2,i,R.size(),H);
     if(al)flip(l,p);if(ar)flip(r,p);for(int j=0;j<nw;j++)r.w[j]^=l.w[j];for(int x:l.d)if(!count(r.d.begin(),r.d.end(),x))r.d.push_back(x);
     if((al||dl)&&(ar||dr)&&!count(r.d.begin(),r.d.end(),H))r.d.push_back(H);R.erase(R.begin()+i+1);
     if(dump){printf("  W");for(int q=R.size()-1;q>=0;q--){printf(" |");for(int x=b-1;x>=0;x--){if(count(R[q].d.begin(),R[q].d.end(),x))printf(" %d*",x);if(get(R[q],slot(x)))printf(" %d",x);}}puts("");}
     if(i)i--;}else i++;}
 }}
