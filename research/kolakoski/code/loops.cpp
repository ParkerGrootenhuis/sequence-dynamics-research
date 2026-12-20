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
// Every path satisfies (q*k-p*len) + tax*den <= potential difference,
// where den counts length away from the maximizing loops.

vector<int> tight(const Graph&g,L p,L q,L a,L b){
 int n=g.size();
 vector<I>h(n);
 auto gain=[&](Edge e)->I{return I(b)*(I(q)*e.k-I(p)*e.len)+(e.critical?0:I(a)*e.len);};
 vector<char> in(n,true);
 deque<int>Q;
 for(int i=0;i<n;i++)Q.push_back(i);
 while(!Q.empty()){
  int x=Q.front();Q.pop_front();in[x]=false;
  for(auto e:g[x])if(h[e.to]<h[x]+gain(e)){
   h[e.to]=h[x]+gain(e);
   if(!in[e.to])Q.push_back(e.to),in[e.to]=true;
  }
 }
 vector<int> visit(n,-1),low(n),stack1,ids(n,-1);
 int tm=0,id=0;
 function<void(int)> dfs=[&](int x){
  visit[x]=low[x]=tm++;stack1.push_back(x);
  for(auto e:g[x]){
   int y=e.to;assert(x!=y && h[y]>=h[x]+gain(e));
   if(h[y]!=h[x]+gain(e))continue;
   if(visit[y]<0){dfs(y);low[x]=min(low[x],low[y]);}
   else if(ids[y]<0)low[x]=min(low[x],visit[y]);
  }
  if(low[x]==visit[x]){
   int y;
   do{y=stack1.back();stack1.pop_back();ids[y]=id;}while(y!=x);
   id++;
  }
 };
 for(int i=0;i<n;i++)if(visit[i]<0)dfs(i);
 vector<int>edges;
 for(int i=0;i<n;i++)for(int j=0;j<2;j++){
  auto e=g[i][j];
  if(ids[i]==ids[e.to]&&h[e.to]==h[i]+gain(e))edges.push_back(i*2+j);
 }
 assert(!edges.empty());return edges;
}
int main(){
#ifdef NDEBUG
#error Assertions required
#endif
 Graph g(1);g[0]={Edge{0,1,1},Edge{0,0,1}};
 ifstream in("rates.txt"); int d,p,q,i=0; L a,b,c,e;
 cout<<"depth,start,steps,length,twin,D,F_length,F_twin,F_D,reverse_cycle,twin_cycle\n";
 while(in>>d>>p>>q>>a>>b>>c>>e){
  assert(d==i+1||(!i&&d==3));
  while(i<d)g=lift(g),i++;
  int n=g.size();auto crit=tight(g,p,q,0,1);
  for(int x:crit)g[x/2][x%2].critical=true;
  vector<int> ids(n,-1);
  map<int,string> stats; for(int x:crit)if(ids[x/2]<0){
   int s=x/2,u=s,m=0;L l[8]={},D[8]={};
   auto act=[&](int v,int t){
    if(t&4)v^=n/8|((v&n/4)<<1);
    return v^((t&1)*n/2)^((t&2)*n/8);
   };
   do{
    assert(ids[u]<0 && g[u][0].critical!=g[u][1].critical);
    ids[u]=s; int j=g[u][1].critical;auto z=g[u][j];
    auto rev=g[n-1-z.to][j];assert(rev.critical&&rev.to==n-1-u&&rev.len==z.len&&rev.k==z.k);
    for(int t=0;t<8;t++){
     auto f=g[act(u,t)][j];assert(f.to==act(z.to,t));
     l[t]+=f.len;D[t]+=2*f.k-f.len;
    }
    m++;u=z.to;
   }while(u!=s);
   for(int t:{0,4})assert(D[t]==D[t+3]&&D[t]==-D[t+1]&&D[t]==-D[t+2]&&l[t]==l[t+1]&&l[t+2]==l[t+3]);
   assert(q*D[0]==(2*p-q)*l[0]);
   ostringstream ss; ss<<d<<","<<s<<","<<m<<","<<l[0]<<","<<l[3]<<","<<D[0]<<","<<l[4]<<","<<l[7]<<","<<D[4]<<",";stats[s]=ss.str();
  }
  for(auto [s,str]:stats)cout<<str<<ids[n-1-s]<<","<<ids[s^(3*n/4)]<<endl;
 }
 assert(i==21);
}
