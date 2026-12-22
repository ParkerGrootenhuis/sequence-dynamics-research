#include <iostream>
#include <vector>
#include <gmpxx.h>
using namespace std;
int main(){int n,m;cin>>n>>m;vector<vector<pair<int,unsigned long>>> e(n);for(int i=0;i<m;i++){int a,b;unsigned long c;cin>>a>>b>>c;e[a].push_back({b,c});}vector<mpz_class>w(n);for(auto&v:w)cin>>v;int root,d;cin>>root>>d;vector<mpz_class>p(d+1);for(auto&v:p)cin>>v;vector<mpz_class>a(n),b(n);for(int i=0;i<n;i++)a[i]=p[0]*w[i];for(int j=1;j<=d;j++){for(int i=0;i<n;i++){b[i]=p[j]*w[i];for(auto [k,c]:e[i])mpz_addmul_ui(b[i].get_mpz_t(),a[k].get_mpz_t(),c);}a.swap(b);}int nz=0;for(auto&v:a)if(v!=0)nz++;cout<<"Horner nonzero entries "<<nz<<endl;if(nz){for(int t=0;t<n;t++){if(a[root]!=0){cout<<"FAIL at "<<t<<endl;return 1;}for(int i=0;i<n;i++){b[i]=0;for(auto [k,c]:e[i])mpz_addmul_ui(b[i].get_mpz_t(),a[k].get_mpz_t(),c);}a.swap(b);}}cout<<"PASS exact recurrence all t by Cayley-Hamilton"<<endl;}
