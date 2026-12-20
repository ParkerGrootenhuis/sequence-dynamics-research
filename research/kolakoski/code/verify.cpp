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
int maxDepth;
bool smooth(string w){
 int h=0;
 while(w.size()){
  string v;
  for(int i=0,j;i<(int)w.size();i=j){
   j=i+1;while(j<(int)w.size()&&w[i]==w[j])j++;
   if(j-i>=3){maxDepth=max(maxDepth,h+1);return false;}
   if(j-i==2||(i>0&&j<(int)w.size()))v+=char('0'+j-i);
  }
  w=v;h++;
 }
 return true;
}
void test(Graph g,int d,L p,L q,L a,L b,bool pair){
 int n=g.size();
 auto crit=tight(g,p,q,0,1);
 for(int x:crit)g[x/2][x%2].critical=true;
 // Explicitly check the partner cycles and both their lengths.
 int twinmask=3*n/4;
 vector<char>seen(n);
 for(int x:crit)if(!seen[x/2]){
  int u=x/2; L l=0,r=0,first=0,second=0,m=0,shared=0;
  do{
   assert(!seen[u]);seen[u]=true;
   int j=g[u][1].critical;
   auto e=g[u][j],f=g[u^twinmask][j];
   assert(f.to==(e.to^twinmask));
   l+=e.len;r+=f.len;first+=2*e.k-e.len;second+=2*f.k-f.len;
   shared+=f.critical;u=e.to;m++;
  }while(u!=x/2);
  assert(first==second && r>=l && (r+l)%6==0);
  if(!pair)cerr<<d<<" "<<m<<" "<<l<<" "<<r<<" "<<first<<" "<<shared<<endl;
 }
 if(pair)for(int x:crit)g[(x/2)^(3*n/4)][x%2].critical=true;
 int paid=0;for(auto x:tight(g,p,q,a,b))paid+=!g[x/2][x%2].critical;
 assert(paid>0);
 maxDepth=0;
 L f=1,t=1;int longest=0;
 for(int x=0;x<n;x++)for(int j=0;j<2;j++){
  auto e=g[x][j];int y=e.to;
  string s(1,'1'+j);L l=e.len;
  while(g[y][0].critical||g[y][1].critical){
   assert(!(g[y][0].critical&&g[y][1].critical));
   int k=g[y][1].critical;
   s+=char('1'+k);if(!smooth(s))break;
   l+=g[y][k].len;y=g[y][k].to;
   assert(s.size()<1000);
  }
  if(e.critical)longest=max(longest,(int)s.size()-1);
  else if(e.len*t<f*l)f=e.len,t=l;
 }
 cout<<d<<" "<<pair<<" "<<p<<" "<<q<<" "<<a<<" "<<b<<" "<<f<<" "<<t<<" "<<longest<<" "<<maxDepth<<endl;
}
int main(int argc,char**argv){
#ifdef NDEBUG
#error Assertions required
#endif
 Graph g(1);g[0]={Edge{0,1,1},Edge{0,0,1}};
 ifstream in("rates.txt");
 int d,p,q; L a,b,c,e;
 int i=0;
 while(in>>d>>p>>q>>a>>b>>c>>e){
  assert(d>=3 && d<=21 && a>0 && b>0 && c>0 && e>0);
  while(i<d)g=lift(g),i++;
  test(g,d,p,q,a,b,false);
  test(g,d,p,q,c,e,true);
 }
 assert(i==21);
}
