#include <bits/stdc++.h>
using namespace std;using V=vector<int>;constexpr int p=PRIME;
void trim(V&a){while(!a.empty()&&!a.back())a.pop_back();}
int inv(int a){for(int i=1;i<p;i++)if(a*i%p==1)return i;abort();}
V rem(V a,const V& b){int iv=inv(b.back());for(int i=(int)a.size()-1;i>=(int)b.size()-1;--i)if(a[i]){int c=a[i]*iv%p,k=i+1-b.size();for(int j=0;j<(int)b.size();++j)a[k+j]=(a[k+j]+p*p-c*b[j])%p;}trim(a);return a;}
V gcd(V a,V b){while(!b.empty()){V c=rem(a,b);a=b;b=c;}int t=inv(a.back());for(auto&x:a)x=x*t%p;return a;}
V divexact(V a,const V&b){V q(a.size()-b.size()+1);int iv=inv(b.back());for(int i=(int)a.size()-1;i>=(int)b.size()-1;--i)if(a[i]){int c=a[i]*iv%p,k=i+1-b.size();q[k]=c;for(int j=0;j<(int)b.size();++j)a[k+j]=(a[k+j]+p*p-c*b[j])%p;}trim(a);assert(a.empty());trim(q);return q;}
int main(int argc,char**argv){int lim=atoi(argv[2]);V f;int x;while(cin>>x)f.push_back((x%p+p)%p);trim(f);int n=f.size()-1;V df(n);for(int i=1;i<=n;i++)df[i-1]=(i%p)*f[i]%p;trim(df);V a={0,1};int total=0;for(int d=1;d<=lim&&f.size()>1;d++){V b(p*(a.size()-1)+1);for(int j=0;j<(int)a.size();j++)b[p*j]=a[j];a=rem(b,f);b=a;b.resize(max((int)b.size(),2));b[1]=(b[1]+p-1)%p;trim(b);V g=gcd(f,b);int ksum=0;while(g.size()>1){int k=(g.size()-1)/d;assert(k*d==g.size()-1);ksum+=k;total+=k*d;f=divexact(f,g);if(f.size()==1)break;g=gcd(f,b);}if(ksum)cout<<d<<" "<<ksum<<endl;if(f.size()==1)break;a=rem(a,f);if(2*d>=(int)f.size()-1)break;}cout<<"remaining degree "<<n-total<<endl;}
