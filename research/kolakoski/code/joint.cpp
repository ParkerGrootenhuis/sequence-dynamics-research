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
void solve(const G&orig,int d){
 G g=orig;
 int mask=g.size()/8;
 auto F=[&](int v){return v^mask^((v&(2*mask))<<1);};
 for(int i=0;i<(int)g.size();i++)for(int j=0;j<2;j++){
  auto a=orig[F(i)][j];assert(a.t==F(g[i][j].t));
  g[i][j].k+=a.k;g[i][j].l+=a.l;
 }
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
 // Check the upper bound and require a tight cycle to certify attainment.
 vector<int> deg(n);vector<char> tight(2*n);
 for(int i=0;i<n;i++)for(int j=0;j<2;j++){
  auto [t,k,l]=g[i][j];__int128 v=(__int128)h[t]-h[i]-(__int128)q*k+(__int128)p*l;
  assert(v>=0);if(!v)tight[2*i+j]=1,deg[t]++;
 }
 deque<int> Q;int removed=0;
 for(int i=0;i<n;i++)if(!deg[i])Q.push_back(i);
 while(!Q.empty()){
  int u=Q.front();Q.pop_front();removed++;
  for(int j=0;j<2;j++)if(tight[2*u+j]&&!--deg[g[u][j].t])Q.push_back(g[u][j].t);
 }
 assert(removed<n);
 I z=gcd(2*p-q,q);
 cout<<d<<","<<(2*p-q)/z<<","<<q/z<<endl;
}
int main(){
#ifdef NDEBUG
#error Enable assertions
#endif
 G g(1);g[0]={Edge{0,1,1},Edge{0,0,1}};
 cout<<"depth,joint_num,joint_den\n";
 for(int d=1;d<=21;d++){g=lift(g);if(d>=3)solve(g,d);}
}
