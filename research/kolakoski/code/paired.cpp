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
void price(Graph&g,int d,L p,L q,bool paired){
 int n=g.size();vector<I> h(n);vector<int>pr(n,-1);
 auto denom=[](Edge e)->int{return e.critical?0:e.len;};
 auto relax=[&](L A,L B){
  bool changed=false;
  for(int i=0;i<n;i++)for(int j=0;j<2;j++){
   Edge e=g[i][j];I z=h[i]+B*(I(q)*e.k-I(p)*e.len)+I(A)*denom(e);
   if(z>h[e.to]){changed=true;h[e.to]=z;pr[e.to]=2*i+j;}
  }
  return changed;
 };
 int r=0;
 while(relax(0,1)){r++;assert(r<10000);}
 // Find strongly connected components of the equality graph.
 vector<int> label(n,-1),low(n),stack1,ids(n,-1),sizes;
 int tm=0;
 function<void(int)> dfs=[&](int x){
  label[x]=low[x]=tm++;stack1.push_back(x);
  for(auto e:g[x]){
   int y=e.to;auto gain=I(q)*e.k-I(p)*e.len;
   assert(y!=x&&gain<=h[y]-h[x]);if(gain!=h[y]-h[x])continue;
   if(label[y]<0){dfs(y);low[x]=min(low[x],low[y]);}
   else if(ids[y]<0)low[x]=min(low[x],label[y]);
  }
  if(low[x]==label[x]){
   int cnt=0,y;
   do{y=stack1.back();stack1.pop_back();ids[y]=sizes.size();cnt++;}while(y!=x);
   sizes.push_back(cnt);
  }
 };
 for(int i=0;i<n;i++)if(label[i]<0)dfs(i);
 int cnt=0;int mn=INT_MAX,mx=0;
 for(int i=0;i<n;i++){
  int deg=0;
  for(auto&e:g[i]){
   e.critical=(ids[i]==ids[e.to] && I(q)*e.k-I(p)*e.len==h[e.to]-h[i]);
   if(e.critical)deg++,cnt++;
   mn=min(mn,e.len);mx=max(mx,e.len);
  }
  assert(deg==(sizes[ids[i]]>1));
 }
 assert(cnt);
 // Start high. A positive cycle supplies a smaller trial rate.
 int extra=0,shared=0;
 if(d>=2){
  auto twin=[&](int s){return s^(3*n/4);};
  vector<pair<int,int>> mark;
  for(int i=0;i<n;i++)for(int j=0;j<2;j++){
   auto e=g[i][j];int v=i;
   for(int k=0;k<2;k++){
    int u=twin(v);assert(g[u][j].to==twin(g[v][j].to));
    if(k==0 && e.critical){if(!g[u][j].critical)extra++;else shared++;}
    if(e.critical)mark.push_back({u,j});
    v=u;
   }
   assert(v==i);
  }
  if(paired)for(auto [i,j]:mark)g[i][j].critical=true;
 }
 L A=q+1,B=1;int rounds=0;vector<int>witness;
 while(true){
  fill(pr.begin(),pr.end(),-1);fill(h.begin(),h.end(),0);
  while(true){
   if(!relax(A,B)){
    assert(!witness.empty());
    I cost=0,off=0,all=0;
    for(size_t i=0;i<witness.size();i++){
     int x=witness[i];auto e=g[x/2][x%2];
     assert(e.to==witness[(i+witness.size()-1)%witness.size()]/2);
     cost+=I(p)*e.len-I(q)*e.k;off+=denom(e);all+=e.len;
    }
    assert(cost*B==off*A&&off>0&&A>0);
    cout<<d<<" "<<p<<" "<<q<<" "<<cnt<<" "<<mn<<" "<<mx<<" "<<A<<" "<<B<<" "<<witness.size()<<" "<<(L)off<<" "<<(L)all<<" "<<extra<<" "<<shared<<endl;
    return;
   }
   rounds++;assert(rounds<50000);
   if(rounds%12)continue;
   vector<int> seen(n,-1);
   L P=A,Q=B;
   for(int i=0;i<n;i++){
    int x=i;
    while(pr[x]>=0&&seen[x]<0){seen[x]=i;x=pr[x]/2;}
    if(seen[x]!=i)continue;
    int v=x;I cost=0,off=0;
    do{auto e=g[pr[v]/2][pr[v]%2];cost+=I(p)*e.len-I(q)*e.k;off+=denom(e);v=pr[v]/2;}while(v!=x);
    if(cost*Q<off*P){
     assert(cost>0&&cost<=LLONG_MAX&&off<=LLONG_MAX);
     P=(L)cost;Q=(L)off;witness.clear();
     do{witness.push_back(pr[v]);v=pr[v]/2;}while(v!=x);
    }
   }
   if(I(P)*B<I(A)*Q){auto k=gcd(P,Q);A=P/k;B=Q/k;break;}
  }
 }
}
int main(int argc,char**argv){
#ifdef NDEBUG
#error Enable assertions
#endif
 Graph g(1);g[0]={Edge{0,1,1},Edge{0,0,1}};
 ifstream in("cycles.txt");assert(in);
 for(int i=1;i<=(argc>1?stoi(argv[1]):19);i++){
  int d,p,q;string line;in>>d>>p>>q;getline(in,line);assert(in&&d==i);
  g=lift(g);if(d>=3)price(g,d,p,q,true);
 }
}
