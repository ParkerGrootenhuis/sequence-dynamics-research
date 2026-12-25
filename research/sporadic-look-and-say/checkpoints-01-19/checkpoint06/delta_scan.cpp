// SLS06: target-blind exhaustive scan of delta autocorrelation masks p=1..20.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <vector>
using U=uint32_t;using N=uint64_t;
U rot(U x,int k,int p){U m=(U(1)<<p)-1;k%=p;return ((x<<k)|(x>>(p-k)))&m;}
bool accept(U x,int p){
 if(!(std::popcount(x)&1))return false;
 for(int k=1;k<=p/2;k++)if(std::popcount(x&rot(x,k,p))&1)return false;
 return true;
}
U mult(U x,int k,int p){U y=0;for(int i=0;i<p;i++)if((x>>i)&1)y|=U(1)<<((i*k)%p);return y;}
std::set<U> orbit(U x,int p){
 std::set<U>S;for(int m=0;m<p;m++)if(std::gcd(m,p)==1)for(int k=0;k<p;k++)S.insert(rot(mult(x,m,p),k,p));
 if(p==1)S.insert(x);return S;
}
std::vector<N> enumerator(U f,int p){
 std::vector<U>rs(p);for(int i=0;i<p;i++)rs[i]=rot(f,i,p);
 std::vector<N>W(2*p+1);W[0]=1;U b=0;
 for(U i=1;i<(U(1)<<p);i++){
   int k=std::countr_zero(i);b^=rs[k];U a=i^(i>>1);
   W[std::popcount(a)+std::popcount(b)]++;
 }
 return W;
}
int main(){
 std::ofstream file("delta_orbits.tsv");
 file<<"p\tmask\torbit_size\tmask_weight\ttypeII\tmin_distance\tweight_enumerator\n";
 for(int p=1;p<=20;p++){
   U lim=U(1)<<p;std::vector<bool>seen(lim);N masks=0,orbits=0,type=0,to=0;
   std::map<int,N>dist,td;U min3=0;bool have3=false;
   for(U x=1;x<lim;x++)if(!seen[x]&&accept(x,p)){
      auto o=orbit(x,p);for(U y:o){if(!accept(y,p))return 2;seen[y]=true;}
      auto w=enumerator(x,p);
      N total=std::accumulate(w.begin(),w.end(),N(0));if(total!=lim)return 3;
      bool t=(std::popcount(x)%4)==3;int d=1;while(!w[d])d++;
      for(int k=0;k<=2*p;k++){if(w[k]!=w[2*p-k])return 4;if(w[k]&&(k%2||(t&&k%4)))return 5;}
      masks+=o.size();orbits++;dist[d]+=o.size();if(t){type+=o.size();to++;td[d]+=o.size();}
      file<<p<<"\t"<<x<<"\t"<<o.size()<<"\t"<<std::popcount(x)<<"\t"<<t<<"\t"<<d<<"\t";
      for(int k=0;k<=2*p;k++)if(w[k])file<<k<<":"<<w[k]<<",";file<<"\n";
   }
   std::cout<<"p="<<p<<" accepted="<<masks<<" affine_orbits="<<orbits<<" typeII="<<type<<" typeII_orbits="<<to<<" distance={";
   for(auto [d,c]:dist)std::cout<<d<<":"<<c<<",";std::cout<<"} typeII_distance={";
   for(auto [d,c]:td)std::cout<<d<<":"<<c<<",";std::cout<<"}"<<std::endl;
 }
}
