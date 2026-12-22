// One seed, exact Brent cycle check with full word compare; length stats.
#include <bits/stdc++.h>
using namespace std;typedef vector<unsigned char> W;int b;typedef uint64_t u64;
void stepw(const W&w,W&x){x.clear();size_t L=w.size();for(size_t i=0;i<L;){size_t j=i+1;while(j<L&&w[j]==w[i])j++;if(j==i+1){if(w[i]==b-1){x.push_back(1);x.push_back(0);}else x.push_back(w[i]+1);}i=j;}}
int main(int c,char**v){b=atoi(v[1]);string s=v[2];u64 N=atoll(v[3]);W w,x,ref;for(char q:s)w.push_back(q-'0');
 u64 power=1,lam=0,reft=0;ref=w;size_t mx=0;double sum=0;u64 cnt=0;
 for(u64 t=1;t<=N;t++){stepw(w,x);w.swap(x);if(w.empty()){printf("b=%d seed %s: empty at %llu\n",b,s.c_str(),(unsigned long long)t);return 0;}
  mx=max(mx,w.size());if(t>N/2){sum+=w.size();cnt++;}
  if(w==ref){// find cycle entry: rerun
    u64 P=t-reft;W a,bq,y;for(char q:s)a.push_back(q-'0');bq=a;for(u64 i=0;i<P;i++){stepw(bq,y);bq.swap(y);}u64 mu=0;while(a!=bq){stepw(a,y);a.swap(y);stepw(bq,y);bq.swap(y);mu++;}
    size_t lo=1e9,hi=0;y=a;W z;for(u64 i=0;i<P;i++){lo=min(lo,y.size());hi=max(hi,y.size());stepw(y,z);y.swap(z);}
    printf("b=%d seed %s: CYCLE entered at step %llu, period %llu, length %zu-%zu (max ever %zu)\n",b,s.c_str(),(unsigned long long)mu,(unsigned long long)P,lo,hi,mx);return 0;}
  if(t==2*power){ref=w;reft=t;power*=2;}}
 printf("b=%d seed %s: no cycle in %llu steps (none of period <= %llu entered by %llu). max len %zu, mean len (2nd half) %.1f, now %zu\n",b,s.c_str(),(unsigned long long)N,(unsigned long long)power,(unsigned long long)power,mx,sum/cnt,w.size());}
