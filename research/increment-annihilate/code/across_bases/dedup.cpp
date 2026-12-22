// dedup BASE T < seeds : merge seeds whose orbits meet within T steps (distinguished points); print one seed per orbit.
#include <bits/stdc++.h>
using namespace std;typedef uint64_t u64;int b;
int main(int c,char**v){b=atoi(v[1]);long T=atol(v[2]);vector<string>S;string s;while(cin>>s)S.push_back(s);
 unordered_map<u64,int>own;own.reserve(1<<22);vector<int>par(S.size());iota(par.begin(),par.end(),0);
 function<int(int)>f=[&](int a){return par[a]==a?a:par[a]=f(par[a]);};
 vector<unsigned char>w,x;
 for(size_t id=0;id<S.size();id++){w.clear();for(char q:S[id])w.push_back(q-'0');
  for(long t=0;t<T&&w.size();t++){u64 h=1469598103934665603ull^w.size();for(auto d:w)h=(h^(d+1))*1099511628211ull;h^=h>>31;
   if((h&63)==0){auto it=own.find(h);if(it!=own.end()){if(f(it->second)!=f(id))par[f(id)]=f(it->second);break;}own[h]=id;}
   x.clear();for(size_t i=0;i<w.size();){size_t j=i+1;while(j<w.size()&&w[j]==w[i])j++;if(j==i+1){if(w[i]==b-1){x.push_back(1);x.push_back(0);}else x.push_back(w[i]+1);}i=j;}w.swap(x);}}
 map<int,vector<int>>g;for(size_t i=0;i<S.size();i++)g[f(i)].push_back(i);
 fprintf(stderr,"%zu seeds -> %zu orbits\n",S.size(),g.size());for(auto&q:g)printf("%s %zu\n",S[q.first].c_str(),q.second.size());}
