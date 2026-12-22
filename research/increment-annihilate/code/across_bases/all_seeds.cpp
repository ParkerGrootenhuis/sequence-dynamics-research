// Every word of length <=K in base b (any digits, leading zeros allowed): follow to a cycle, the empty word, or a step cap.
#include <bits/stdc++.h>
using namespace std;typedef uint64_t u64;typedef vector<unsigned char> W;int b;
void stepw(const W&w,W&x){x.clear();size_t L=w.size();for(size_t i=0;i<L;){size_t j=i+1;while(j<L&&w[j]==w[i])j++;if(j==i+1){if(w[i]==b-1){x.push_back(1);x.push_back(0);}else x.push_back(w[i]+1);}i=j;}}
u64 hsh(const W&w){u64 h=0x9E3779B97F4A7C15ull+w.size();for(auto d:w){h^=d+1;h*=0xff51afd7ed558ccdull;h^=h>>32;}return h;}
int main(int c,char**v){b=atoi(v[1]);int K=atoi(v[2]);u64 cap=atoll(v[3]);
 unordered_map<u64,int> memo;memo.reserve(1<<24);struct A{u64 per;W rep;size_t lo,hi;u64 seeds=0;};vector<A>at;at.push_back({0,{},0,0});u64 open=0,total=0,maxT=0;size_t maxL=0;W mt;vector<W>openw;
 for(int k=1;k<=K;k++){W s(k,0);for(;;){total++;W w=s,x;vector<u64>path;int id=-1;unordered_map<u64,u64>loc;u64 t=0;
   for(;t<cap;t++){if(w.empty()){id=0;break;}u64 h=hsh(w);auto m=memo.find(h);if(m!=memo.end()){id=m->second;break;}
     auto q=loc.find(h);if(q!=loc.end()){A a;a.per=t-q->second;a.lo=1e9;a.hi=0;W y=w,z;a.rep=y;for(u64 i=0;i<a.per;i++){a.lo=min(a.lo,y.size());a.hi=max(a.hi,y.size());if(y.size()<a.rep.size()||(y.size()==a.rep.size()&&y<a.rep))a.rep=y;stepw(y,z);y.swap(z);}
        if(y!=w){puts("hash clash");return 1;}id=at.size();at.push_back(a);break;}
     loc[h]=t;path.push_back(h);maxL=max(maxL,w.size());stepw(w,x);w.swap(x);}
   if(id<0){open++;if(openw.size()<3)openw.push_back(s);if(open>=30&&total<2000000&&cap>100000){printf("  (stopping early: many unresolved seeds)\n");goto done;}}
   else{at[id].seeds++;if(memo.size()<60000000)for(u64 h:path)memo[h]=id;if(t>maxT){maxT=t;mt=s;}}
   int i=k-1;while(i>=0&&s[i]==b-1)s[i--]=0;if(i<0)break;s[i]++;}}
 done:
 auto S=[](const W&w){string o;for(auto d:w)o+=char(d<10?'0'+d:'a'+d-10);return o.empty()?string("(empty)"):o;};
 printf("base %d: seeds %llu (length<=%d) unresolved after %llu steps: %llu; longest word met %zu\n",b,(unsigned long long)total,K,(unsigned long long)cap,(unsigned long long)open,maxL);
 for(auto&w:openw)printf("   unresolved e.g. %s\n",S(w).c_str());
 sort(at.begin(),at.end(),[](const A&a,const A&c){return a.seeds>c.seeds;});printf("  %zu end states:",at.size());int n=0;for(auto&a:at){if(n++>=8){printf(" ...");break;}printf(" [%s period %llu len %zu-%zu: %.2f%%]",S(a.rep).c_str(),(unsigned long long)a.per,a.lo,a.hi,100.*a.seeds/total);}puts("");}
