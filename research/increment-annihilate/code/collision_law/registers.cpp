// REGISTER MACHINE for increment-and-annihilate, checked against the literal rule every step.
// The word is cut at each strict ascent. Each nonincreasing piece is a pair (A,D) of b-bit masks:
//   A = digits present once (alive), D = digits present two or more times (doomed, erased on the next tick).
// Tick:  D:=0; A shifts up by one; a digit leaving the top drops {1,0} into the LEFT neighbour
//        (a new register if there is none). If that neighbour already shows a 1, digit 1 becomes doomed.
// Fuse:  neighbours L,R fuse as soon as min(L)>=max(R) (doomed digits count):
//        D = D_L|D_R|(A_L&A_R),  A = (A_L^A_R)&~D.
// Empty registers are dropped.
#include <bits/stdc++.h>
using namespace std;typedef unsigned __int128 u;typedef vector<int> W;
int b;u top;
int hi(u x){unsigned long long h=x>>64,l=x;return h?127-__builtin_clzll(h):l?63-__builtin_clzll(l):-1;}
int lo(u x){unsigned long long h=x>>64,l=x;return l?__builtin_ctzll(l):h?64+__builtin_ctzll(h):999;}
struct G{u A,D;};
struct M{vector<G>R;long fus=0,kick=0,over=0,multi=0;
 void norm(bool count){for(size_t i=0;i+1<R.size();){G&r=R[i],&l=R[i+1];int L=lo(l.A|l.D),H=hi(r.A|r.D);
   if(L>=H){u hit=(l.A|l.D)&(r.A|r.D);if(count){fus++;if(L>H)over++;if((l.D|r.D)&hit){if((l.D&hit)&&(r.D&hit))multi++;else kick++;}}
     u D=l.D|r.D|(l.A&r.A);r.A=(l.A^r.A)&~D;r.D=D;R.erase(R.begin()+i+1);if(i)i--;}else i++;}}
 void load(const W&w){R.clear();for(size_t i=0;i<w.size();){size_t j=i;while(j<w.size()&&w[j]==w[i])j++;if(!i||w[i-1]<w[i])R.push_back({0,0});if(j-i==1)R.back().A|=(u)1<<w[i];else R.back().D|=(u)1<<w[i];i=j;}reverse(R.begin(),R.end());}
 void tick(){size_t k=R.size();vector<char>o(k);for(size_t i=0;i<k;i++){o[i]=(R[i].A&top)!=0;R[i].A=(R[i].A&~top)<<1;R[i].D=0;}
  for(size_t i=0;i<k;i++)if(o[i]){if(i+1==R.size())R.push_back({3,0});else{G&g=R[i+1];if(g.A&2){g.A^=2;g.D|=2;g.A|=1;}else g.A|=3;}}
  R.erase(remove_if(R.begin(),R.end(),[](G&g){return!(g.A|g.D);}),R.end());norm(true);}
};
W lit(const W&w){W x;for(size_t i=0;i<w.size();){size_t j=i;while(j<w.size()&&w[j]==w[i])j++;if(j==i+1){if(w[i]==b-1){x.push_back(1);x.push_back(0);}else x.push_back(w[i]+1);}i=j;}return x;}
int main(int c,char**v){b=atoi(v[1]);long N=atol(v[2]);top=(u)1<<(b-1);W w={1,0,3};if(c>3){srand(atoi(v[3]));w.clear();for(int i=0;i<100;i++)w.push_back(rand()%b);w=lit(w);}
 M m;m.load(w);long bad=0,wr=0,ends=0;size_t mr=0;long badcount=0;
 auto ch=[&](const W&w){long s=0;for(size_t i=1;i<w.size();i++)s+=(w[i-1]-w[i]+b)%b;return s;};
 long C=ch(w);
 for(long n=1;n<=N&&w.size();n++){bool e=w.size()>1&&(w[0]==w[1]||w[w.size()-1]==w[w.size()-2]);int f=w[0];w=lit(w);long f0=m.fus;m.tick();long X=ch(w);if(!e){long k=(C+(f==b-1)-X)/b;wr+=k;if(k!=m.fus-f0)badcount++;}else ends++;C=X;
  M q;q.load(w);bool same=q.R.size()==m.R.size();for(size_t i=0;same&&i<q.R.size();i++)same=q.R[i].A==m.R[i].A&&q.R[i].D==m.R[i].D;
  mr=max(mr,m.R.size());if(!same){bad++;m.load(w);}}
 printf("b=%d steps=%ld state mismatches=%ld wrap-count mismatches=%ld wraps=%ld fusions=%ld kicks=%ld quad=%ld inexact=%ld endpoint=%ld registers now=%zu max=%zu\n",b,N,bad,badcount,wr,m.fus,m.kick,m.multi,m.over,ends,m.R.size(),mr);}
