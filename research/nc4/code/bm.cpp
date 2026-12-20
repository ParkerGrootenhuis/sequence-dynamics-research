#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;using ll=long long;using u=uint64_t;
u P; u powm(u a,u b){u r=1;for(;b;b>>=1,a=a*a%P)if(b&1)r=r*a%P;return r;}
vector<u> bm(const vector<u>&s){vector<u>C{1},B{1};int L=0,m=1;u b=1;for(int i=0;i<(int)s.size();i++){u d=s[i];for(int j=1;j<=L;j++)d=(d+C[j]*s[i-j])%P;if(!d){m++;continue;}u f=d*powm(b,P-2)%P;auto T=C;if(C.size()<B.size()+m)C.resize(B.size()+m);for(int j=0;j<(int)B.size();j++)C[j+m]=(C[j+m]+P-f*B[j]%P)%P;if(2*L<=i){L=i+1-L;B=T;b=d;m=1;}else m++;}C.resize(L+1);return C;}
int main(){int n,m;cin>>n>>m;vector<vector<pair<int,int>>> e(n);for(int i=0;i<m;i++){int a,b,c;cin>>a>>b>>c;e[a].push_back({b,c});}vector<u>w(n);for(auto&v:w)cin>>v;int root;cin>>root;while(cin>>P){vector<u>a=w,b(n),s;for(int t=0;t<2*n+10;t++){s.push_back(a[root]);for(int i=0;i<n;i++){u z=0;for(auto [j,c]:e[i])z+=a[j]*c;b[i]=z%P;}a.swap(b);}auto c=bm(s);cout<<P<<' '<<c.size()-1;for(auto x:c)cout<<' '<<x;cout<<endl;}}
