// Literal simulation from [1,0,3]; test Phi(w)=sum X^digit in GF(2)[X]/(X^b+X+1).
#include <bits/stdc++.h>
using namespace std; typedef unsigned char u8; typedef __uint128_t u; typedef unsigned long long ull;
int main(int c,char**v){int b=atoi(v[1]);ull N=atoll(v[2]);
 u top=(u)1<<b, red=top|3;
 auto mul=[&](u a){a<<=1;if(a&top)a^=red;return a;};
 vector<u8>w={1,0,3},x; if(c>3){w.clear();srand(atoi(v[3]));for(int i=0;i<200;i++)w.push_back(rand()%b);}
 auto phi=[&](vector<u8>&w){u s=0;for(u8 d:w)s^=(u)1<<d;return s;};
 u P=phi(w);map<int,ull>runs;map<pair<int,int>,ull>odd;ull bad=0,bnd=0;
 auto ch=[&](vector<u8>&w){long s=0;for(size_t i=1;i<w.size();i++)s+=(w[i-1]-w[i]+b)%b;return s;};
 long C=ch(w);ull wr=0,par[2]={0,0},trip_in_wrap=0,badpar=0;
 for(ull n=0;n<N&&w.size();n++){x.clear();u def=0;int no=0;bool e=false;size_t L=w.size();
  for(size_t i=0;i<L;){size_t j=i;while(j<L&&w[j]==w[i])j++;size_t r=j-i;
   if(r==1){if(w[i]==b-1){x.push_back(1);x.push_back(0);}else x.push_back(w[i]+1);}
   else{runs[r]++;if(r&1){def^=(u)1<<w[i];odd[{(int)r,(int)w[i]}]++;no++;}if(i==0||j==L)e=true;}
   i=j;}
  u Q=phi(x); if(Q!=mul(P^def))bad++;
  long D=ch(x);if(e)bnd++;else{long k=C+(w[0]==b-1)-D;if(k){wr+=k/b;par[no&1]++;}else if(no)badpar++;}
  P=Q;C=D;w.swap(x);}
 printf("b=%d steps=%llu law violations=%llu endpoint=%llu wraps=%llu wrapsteps even-odd-runs=%llu odd=%llu odd-without-wrap=%llu len=%zu\n runs:",b,N,bad,bnd,wr,par[0],par[1],badpar,w.size());
 for(auto&p:runs)printf(" %d:%llu",p.first,p.second);puts("");printf(" odd runs (len,digit):");for(auto&p:odd)printf(" (%d,%d):%llu",p.first.first,p.first.second,p.second);puts("");}
