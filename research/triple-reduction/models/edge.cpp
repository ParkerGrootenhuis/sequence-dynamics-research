#include <array>
#include <vector>
#include <iostream>
#include <fstream>
#include <unordered_map>
#include <cstdint>
#include <cmath>
#include <iomanip>
#include <algorithm>
#include <stdexcept>
#include <string>
using namespace std;
using U=uint64_t;
const int trans[4][2]={{1,6},{0,5},{6,2},{5,1}}; // entry = 2*new state + output
struct Edge{uint32_t target;double prob;};
void calc(int k,int l,vector<double>& p){
 U mask=(1ULL<<l)-1,ctx=(1ULL<<k)-1;
 vector<U> words; unordered_map<U,uint32_t> ids;
 vector<Edge> edges;vector<size_t> offsets;vector<uint8_t> delays;
 auto add=[&](U w){auto [it,newword]=ids.emplace(w,words.size());
  if(newword)words.push_back(w);return it->second;};
 U start=0;for(int i=0;i<l;i++)start=(start<<1)|(i%2);add(start);
 for(size_t i=0;i<words.size();i++){
  if(words.size()>7500000){cout<<"limit "<<l<<" "<<i<<endl;return;}
  U w=words[i],y=0; int s=1;
  for(int j=l-1;j>=0;j--){int t=trans[s][(w>>j)&1];s=t/2;y=(y<<1)|(t&1);}
  int h=(w>>(l-1))?1:((w>>(l-2))&1)?3:2;
  delays.push_back(h);offsets.push_back(edges.size());
  for(int e=0;e<(1<<h);e++){
   double wt=1;U out=y,context=w;int st=s;
   for(int j=h-1;j>=0;j--){
    int b=(e>>j)&1;wt*=b?p[context&ctx]:1-p[context&ctx];
    if(wt==0)break;
    int t=trans[st][b];st=t/2;out=((out<<1)|(t&1))&mask;
    context=(context<<1)|b;
   }
   if(wt>0)edges.push_back({add(out),wt});
  }
 }
 offsets.push_back(edges.size());
 cout<<"graph "<<k<<" "<<l<<" "<<words.size()<<" "<<edges.size()<<endl;
 vector<double> v(words.size()),z(words.size());v[0]=1;
 int i;
 for(i=0;i<1000;i++){
  fill(z.begin(),z.end(),0);
  for(size_t j=0;j<v.size();j++)if(v[j])for(size_t t=offsets[j];t<offsets[j+1];t++)
    z[edges[t].target]+=v[j]*edges[t].prob;
  double err=0;for(size_t j=0;j<v.size();j++)err+=abs(v[j]-z[j]);v.swap(z);
  if(err<1e-11)break;
 }
 array<double,4> f{};
 for(size_t i=0;i<v.size();i++)f[delays[i]]+=v[i];
 double rate=2/(3*f[1]+4*f[2]+5*f[3]);
 cout<<setprecision(13)<<"law "<<k<<" "<<l<<" "<<i<<" "<<f[1]<<" "<<f[2]<<" "<<f[3]<<" "<<rate<<" "<<f[1]+f[2]+f[3]<<endl;
}
int main(int argc,char**argv){
 if(argc<3){cerr<<"usage: edge k prefix_length [prefix_length ...]"<<endl;return 1;}
 int k=stoi(argv[1]);if(k<1||k>22){cerr<<"invalid k"<<endl;return 1;}vector<double> p(1ULL<<k);ifstream in("tail"+to_string(k)+".bin",ios::binary);
 in.read((char*)p.data(),p.size()*sizeof(double));
 if(!in){cerr<<"could not read the tail probability array"<<endl;return 1;}
 for(double v:p)if(!isfinite(v)||v<0||v>1){cerr<<"invalid tail probability"<<endl;return 1;}
 for(int i=2;i<argc;i++){int l=stoi(argv[i]);if(l<k||l<2||l>60){cerr<<"invalid prefix length"<<endl;return 1;}calc(k,l,p);}
}
