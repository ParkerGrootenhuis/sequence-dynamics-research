#include <bits/stdc++.h>
using namespace std; const int P=65521;
int inv(int a){int b=P-2,r=1;while(b){if(b&1)r=(long long)r*a%P;a=(long long)a*a%P;b>>=1;}return r;}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int nr,n,m;cin>>nr>>n>>m;vector<map<int,int>> A(nr);vector<set<int>> col(n);for(int e=0;e<m;e++){int i,j,k;cin>>i>>j>>k;k=(k%P+P)%P;if(k){A[i][j]=k;col[j].insert(i);}}vector<int> piv(nr,-1),order;vector<bool> used(nr),usedc(n);vector<vector<pair<int,int>>> R(nr);
for(int t=0;t<n;t++){
 int i=-1,j=-1;long long best=LLONG_MAX;
 for(int r=0;r<nr;r++)if(!used[r]&&!A[r].empty()) {long long a=A[r].size()-1; if(a>best)continue;for(auto [c,k]:A[r]) {long long v=a*(col[c].size()-1);if(v<best){best=v;i=r;j=c;if(!v)break;}}if(!best)break;}
 if(i<0)break;int iv=inv(A[i][j]);for(auto &[c,k]:A[i]){k=(long long)k*iv%P;col[c].erase(i);}R[i].assign(A[i].begin(),A[i].end());used[i]=true;usedc[j]=true;piv[i]=j;order.push_back(i);
 vector<int> rs(col[j].begin(),col[j].end());for(int r:rs){int factor=A[r][j];for(auto [c,k]:R[i]){auto it=A[r].find(c);int old=it==A[r].end()?0:it->second;int v=(old-(long long)factor*k)%P;if(v<0)v+=P;if(v){A[r][c]=v;if(!old)col[c].insert(r);}else if(old){A[r].erase(c);col[c].erase(r);}}}
 A[i].clear();
}
vector<int> free;for(int j=0;j<n;j++)if(!usedc[j])free.push_back(j);cout<<free.size()<<'\n';for(int j:free){vector<int>x(n);x[j]=1;for(int k=(int)order.size()-1;k>=0;k--){int i=order[k];long long sum=0;for(auto [c,v]:R[i])if(c!=piv[i])sum+=(long long)v*x[c];x[piv[i]]=(P-sum%P)%P;}for(int v:x)cout<<(v>P/2?v-P:v)<<' ';cout<<'\n';}}
