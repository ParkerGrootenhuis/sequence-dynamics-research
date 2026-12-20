#include <bits/stdc++.h>
using namespace std;
using I=__int128_t;
using L=long long;
struct Edge {int to,k,len;bool critical=false;};
using Graph=vector<array<Edge,2>>;
Graph lift(const Graph& g){
 Graph f(2*g.size());
 for(int s=0;s<(int)f.size();s++){
  auto a=g[s/2][s%2], b=g[a.to][s%2];
  f[s][0]={2*a.to+1-s%2,a.k,a.len};
  f[s][1]={2*b.to+1-s%2,a.k+b.k,a.len+b.len};
 }
 return f;
}
// Check paired optimum against every directed edge using exact integer potentials.
// A walk's denominator is twice its mean output length over its two twins.
int main(){
#ifdef NDEBUG
#error Enable assertions
#endif
 Graph g(1);g[0]={Edge{0,1,1},Edge{0,0,1}};
 ifstream in("rates.txt");
 int d,p,q,i=0; L a,b,c,e;
 cout<<"depth,bias_num,bias_den,symmetric_num,symmetric_den,loss_num,loss_den\n";
 while(in>>d>>p>>q>>a>>b>>c>>e){
  assert(d==i+1||(!i&&d==3));while(i<d)g=lift(g),i++;
  int n=g.size(),mask=3*n/4;
  for(int mode=0;mode<2;mode++){
   L P=2*p-q,Q=q;
   auto weight=[&](int u,int j){
    auto x=g[u][j],y=g[u^mask][j];
    assert((x.to^mask)==y.to);
    return pair<L,L>{mode?2*(x.k+y.k)-x.len-y.len:2*x.k-x.len,mode?x.len+y.len:x.len};
   };
   // Start with a certified maximizing cycle of the original objective.
   static L pp,qq;
   if(mode)P=pp,Q=qq;
   vector<I>h(n);
   vector<int>pred(n,-1),cnt(n,0);
   deque<int> queue;
   vector<char> inq(n,true);
   for(int u=0;u<n;u++)queue.push_back(u);
   while(!queue.empty()){
    int u=queue.front();queue.pop_front();inq[u]=false;
    for(int j=0;j<2;j++){
     auto [x,y]=weight(u,j);int v=g[u][j].to;
     I val=h[u]+I(Q)*x-I(P)*y;
     if(h[v]<val){
      h[v]=val;assert(++cnt[v]<10000);
      if(!inq[v])queue.push_back(v),inq[v]=true;
     }
    }
   }
   // Every zero-weight cycle consists entirely of tight edges.
   vector<int> deg(n);vector<char> edges(2*n);
   for(int u=0;u<n;u++)for(int j=0;j<2;j++){
    auto [x,y]=weight(u,j);int v=g[u][j].to;
    I slack=h[v]-h[u]-I(Q)*x+I(P)*y;assert(slack>=0);
    if(!slack)edges[2*u+j]=1,deg[v]++;
   }
   for(int u=0;u<n;u++)if(!deg[u])queue.push_back(u);
   while(!queue.empty()){
    int u=queue.front();queue.pop_front();
    for(int j=0;j<2;j++)if(edges[2*u+j]&&!--deg[g[u][j].to])queue.push_back(g[u][j].to);
   }
   for(int u=0;u<n;u++)if(deg[u])for(int j=0;j<2;j++)if(edges[2*u+j])pred[g[u][j].to]=2*u+j;
   int u=0;while(u<n&&!deg[u])u++;assert(u<n);
   for(int k=0;k<n;k++){assert(pred[u]>=0);u=pred[u]/2;}
   int s=u;L X=0,Y=0,Z=0;
   do{int j=pred[u]%2;u=pred[u]/2;auto [x,y]=weight(u,j);X+=x;Y+=y;Z+=g[u^mask][j].len;}while(u!=s);
   assert(I(X)*Q==I(Y)*P);
   if(!mode){X*=2;Y+=Z;L r=gcd(X,Y);pp=X/r;qq=Y/r;}
   else{
    L w=2*p-q,t=q,r=gcd(w,t);w/=r;t/=r;
    L l=w*Q-t*P,m=t*Q;r=gcd(l,m);assert(l>=0);
    cout<<d<<","<<w<<","<<t<<","<<P<<","<<Q<<","<<l/r<<","<<m/r<<endl;
   }
  }
 }
 assert(i==21);
}
