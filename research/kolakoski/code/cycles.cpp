#include <bits/stdc++.h>
using namespace std;
using I=long long;
struct Edge {int t,k,l;};
using G=vector<array<Edge,2>>;
G lift(const G&g){
 G f(2*g.size());
 for(int s=0;s<(int)f.size();s++){
  auto a=g[s/2][s%2], b=g[a.t][s%2];
  f[s][0]={2*a.t+1-s%2,a.k,a.l};
  f[s][1]={2*b.t+1-s%2,a.k+b.k,a.l+b.l};
 }
 return f;
}
// Solve a maximum ones/output-length cycle ratio, then certify via edge inequalities.
void solve(const G&g,int d){
 int n=g.size();I p=1,q=2;
 vector<I>h(n);vector<int>pr(n,-1);
 int rounds=0;
 while(true){
  bool changed=false;rounds++;
  for(int i=0;i<n;i++)for(int j=0;j<2;j++){
   auto [t,k,l]=g[i][j];I w=h[i]+q*k-p*l;
   if(h[t]<w)h[t]=w,pr[t]=2*i+j,changed=true;
  }
  if(!changed)break;
  if(rounds%8)continue;
  vector<int>a(n,-1);
  I P=p,Q=q;
  for(int i=0;i<n;i++){
   int u=i;while(pr[u]>=0&&a[u]==-1){a[u]=i;u=pr[u]/2;}
   if(a[u]!=i)continue;
   I x=0,y=0;int v=u;
   do{auto e=g[pr[v]/2][pr[v]%2];x+=e.k;y+=e.l;v=pr[v]/2;}while(v!=u);
   if((__int128)x*Q>(__int128)P*y)P=x,Q=y;
  }
  if((__int128)P*q>(__int128)p*Q){I b=gcd(P,Q);p=P/b;q=Q/b;fill(h.begin(),h.end(),0);fill(pr.begin(),pr.end(),-1);}
 }
 vector<vector<pair<int,int>>> adj(n),rev(n);
 for(int i=0;i<n;i++)for(int j=0;j<2;j++){
  auto [t,k,l]=g[i][j];assert(t!=i);I slack=h[t]-h[i]-q*k+p*l;assert(slack>=0);
  if(!slack){adj[i].push_back({t,j});rev[t].push_back({i,j});}
 }
 vector<int>a(n),order,b(n,-1);vector<vector<int>> comps;
 function<void(int)> dfs=[&](int i){if(a[i])return;a[i]=1;for(auto [t,j]:adj[i])dfs(t);order.push_back(i);};
 function<void(int)> dfs2=[&](int i){if(b[i]>=0)return;b[i]=comps.size()-1;comps.back().push_back(i);for(auto [t,j]:rev[i])dfs2(t);};
 for(int i=0;i<n;i++)dfs(i);
 reverse(order.begin(),order.end());
 for(int i:order)if(b[i]<0)comps.emplace_back(),dfs2(i);
 I M=0;
 for(int i=0;i<n;i++)for(int j=0;j<2;j++){
  auto e=g[i][j],f=g[i^(n/2)][j];
  assert(e.l==f.l&&e.k+f.k==e.l&&(e.t^(n/2))==f.t);
  M=max(M,(I)e.l);
 }
 vector<string> cycles;
 for(auto &c:comps)if(c.size()>1){
  int m=0;for(int i:c)for(auto [t,j]:adj[i])if(b[t]==b[i])m++;
  // Only valid for nonbranching critical components.
  assert(m==(int)c.size());
  int i=c[0];string w;I ones=0,len=0;
  do{for(auto [t,j]:adj[i])if(b[t]==b[i]){
    w+=char('1'+j);ones+=g[i][j].k;len+=g[i][j].l;i=t;break;
  }}while(i!=c[0]);
  assert((__int128)ones*q==(__int128)p*len&&w.size()==c.size());
  cycles.push_back(w);
 }
 assert(cycles.size());
 cout<<d<<" "<<p<<" "<<q<<" "<<M<<" "<<*max_element(h.begin(),h.end());
 for(auto w:cycles)cout<<" "<<w;
 cout<<endl;
}
int main(int argc,char**argv){
 if(argc!=2 || atoi(argv[1])<1 || atoi(argv[1])>21)return 1;
#ifdef NDEBUG
#error Use assertions for verification
#endif
 G g(1);g[0]={Edge{0,1,1},Edge{0,0,1}};
 for(int d=1;d<=atoi(argv[1]);d++){g=lift(g);solve(g,d);}
}
