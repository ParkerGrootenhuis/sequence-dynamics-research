// Usage: ./graph_degree GRAPH TERMS     (GRAPH as written by slip_verify; TERMS at least twice the degree)
// Prints the number of states, the size of the largest component and its growth, and, modulo 2^31-1, the
// recurrence degree of its lengths and of a random linear read-out. Both leave out the first 300 terms, so
// parts of the grammar that die out (eigenvalue 0) are not counted. Written for this repository.
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long U;const U P=2147483647;U pw(U a,U e){U r=1;for(;e;e>>=1,a=a*a%P)if(e&1)r=r*a%P;return r;}
int bm(const vector<U>&s){vector<U>C{1},B{1};int L=0,m=1;U b=1;for(size_t n=0;n<s.size();n++){U d=0;int k=min<size_t>(L,C.size()-1);for(int i=0;i<=k;i++)d=(d+C[i]*s[n-i])%P;if(!d){m++;continue;}U c=d*pw(b,P-2)%P;auto T=C;if(C.size()<B.size()+m)C.resize(B.size()+m,0);for(size_t i=0;i<B.size();i++)C[i+m]=(C[i+m]+(P-c)*B[i])%P;if(2*L<=(int)n){L=n+1-L;B=T;b=d;m=1;}else m++;}return L;}
int main(int c,char**v){ifstream f(v[1]);int n,e;f>>n>>e;vector<array<int,3>>E(e);for(auto&x:E)f>>x[0]>>x[1]>>x[2];vector<U>w(n);for(auto&x:w)f>>x;
 vector<vector<int>>G(n),Rv(n);for(auto&x:E)G[x[0]].push_back(x[1]),Rv[x[1]].push_back(x[0]);vector<int>ord,seen(n),comp(n,-1);for(int s=0;s<n;s++)if(!seen[s]){vector<pair<int,size_t>>st{{s,0}};seen[s]=1;while(st.size()){auto&[x,i]=st.back();if(i<G[x].size()){int y=G[x][i++];if(!seen[y])seen[y]=1,st.push_back({y,0});}else ord.push_back(x),st.pop_back();}}
 int nc=0;vector<int>sz;for(int i=n-1;i>=0;i--)if(comp[ord[i]]<0){int k=0;vector<int>q{ord[i]};comp[ord[i]]=nc;while(q.size()){int x=q.back();q.pop_back();k++;for(int y:Rv[x])if(comp[y]<0)comp[y]=nc,q.push_back(y);}sz.push_back(k);nc++;}
 int D=max_element(sz.begin(),sz.end())-sz.begin();vector<array<int,3>>F;for(auto&x:E)if(comp[x[0]]==D&&comp[x[1]]==D)F.push_back(x);
 mt19937_64 g(3);auto run=[&](bool rnd,int terms){vector<U>a(n,0),z(w);for(int i=0;i<n;i++)if(comp[i]==D){a[i]=g()%P;if(rnd)z[i]=g()%P;}else z[i]=0;vector<U>s;int skip=300;for(int t=0;t<skip+terms;t++){if(t>=skip){U q=0;for(int i=0;i<n;i++)q=(q+a[i]*z[i])%P;s.push_back(q);}vector<U>b(n,0);for(auto&x:F)b[x[1]]=(b[x[1]]+a[x[0]]*x[2])%P;a.swap(b);}return bm(s);};
 int T=atoi(v[2]);double gr=0;{vector<double>a(n,1);for(int t=0;t<3000;t++){vector<double>b(n,0);for(auto&x:F)b[x[1]]+=a[x[0]]*x[2];gr=accumulate(b.begin(),b.end(),0.)/accumulate(a.begin(),a.end(),0.);double m=accumulate(b.begin(),b.end(),0.);for(auto&x:b)x/=m;a.swap(b);}}
 printf("states %d dominant %d growth %.10f length-recurrence %d nonzero-spectrum %d\n",n,sz[D],gr,run(false,T),run(true,T));}
