#include <bits/stdc++.h>
using namespace std;
using I=__int128_t;
using L=long long;
struct E{int t,d,l;};
using G=vector<array<E,2>>;
G lift(const G&g){
 G f(2*g.size());
 for(int i=0;i<(int)f.size();i++){
  int b=i%2;auto a=g[i/2][b],c=g[a.t][b];
  f[i][0]={2*a.t+1-b,a.d,a.l};
  f[i][1]={2*c.t+1-b,a.d+c.d,a.l+c.l};
 }
 return f;
}
struct V{L x,y,z;}; // Dprev, Dfinal, Lprev
ostream& operator<<(ostream&o,V v){return o<<v.x<<","<<v.y<<","<<v.z;}
V line(V a,V b){
 L p=a.y*b.z-b.y*a.z,q=b.x*a.z-a.x*b.z,r=b.x*a.y-a.x*b.y;
 L g=gcd(gcd(p,q),r);assert(g>0);return {p/g,q/g,r/g};
}
I dot(V u,V v){return I(u.x)*v.x+I(u.y)*v.y-I(u.z)*v.z;}
struct Oracle{
 const G &g,&prev;
 V point(int u,int j){
  auto a=prev[u%(g.size()/2)][j];return {a.d,g[u][j].d,a.l};
 }
 V search(V l){
  int n=g.size();vector<I> h(n);vector<int> pr(n,-1),mark(n,-1);
  vector<array<I,2>> w(n);
  for(int i=0;i<n;i++)for(int j=0;j<2;j++)w[i][j]=dot(l,point(i,j));
  deque<int> Q;vector<char> on(n,1);for(int i=0;i<n;i++)Q.push_back(i);
  long long runs=0;
  while(!Q.empty()){
   int i=Q.front();Q.pop_front();on[i]=0;
   for(int j=0;j<2;j++){
    int v=g[i][j].t;
    if(h[v]<h[i]+w[i][j]){
     h[v]=h[i]+w[i][j];pr[v]=2*i+j;
     if(!on[v])on[v]=1,Q.push_back(v);
    }
   }
   if(++runs%(2*n))continue;
   fill(mark.begin(),mark.end(),-1); V best{0,0,0};I gain=0;
   for(int k=0;k<n;k++){
    int u=k;
    while(pr[u]>=0&&mark[u]<0)mark[u]=k,u=pr[u]/2;
    if(mark[u]!=k)continue;
    int v=u;V a{0,0,0};
    do{int j=pr[v]%2;v=pr[v]/2;auto b=point(v,j);a.x+=b.x;a.y+=b.y;a.z+=b.z;}while(v!=u);
    I val=dot(l,a);
    if(val>0&&(!best.z||val*best.z>gain*a.z))best=a,gain=val;
   }
   if(best.z)return best;
   assert(runs<10000LL*n);
  }
  for(int i=0;i<n;i++)for(int j=0;j<2;j++)assert(h[g[i][j].t]-h[i]>=w[i][j]);
  return {0,0,0};
 }
};
int main(){
#ifdef NDEBUG
#error Enable assertions
#endif
 G g(1);g[0]={E{0,1,1},E{0,-1,1}};
 ifstream f("bounds.csv");string s;getline(f,s);
 L u=1,v=3;
 cout<<"n,mode,ax,ay,az,bx,by,bz,p,q,r,queries\n";
 for(int n=1;n<=21;n++){
  G prev=move(g);g=lift(prev);if(n<3)continue;
  getline(f,s);replace(s.begin(),s.end(),',',' ');istringstream row(s);
  L d,x,y,z,t;row>>d>>x>>y>>z>>t;assert(d==n);
  Oracle solver{g,prev};
  for(int mode=0;mode<=1;mode++){
   V a{0,3*z,2*t},b{u,0,v};
   auto side=[&](V m)->I{ return 2*I(m.y)*m.z*(mode?u*y:1)-I(m.x)*(3*m.z-m.x)*(mode?v*x:1);};
   vector<V> samples{a,b};
   for(int iter=1;;iter++){
    V l=line(a,b);assert(l.x>=0&&l.y>0);
    V c=solver.search(l);
    if(!c.z){
     assert(side(a)>=0&&side(b)<=0);
     cout<<n<<","<<mode<<","<<a<<","<<b<<","<<l<<","<<iter<<endl;break;
    }
    c.x=abs(c.x);c.y=abs(c.y);assert(dot(l,c)>0);
    samples.push_back(c);
    sort(samples.begin(),samples.end(),[](V i,V j){
     if(i.x*j.z!=j.x*i.z)return i.x*j.z<j.x*i.z;
     return i.y*j.z>j.y*i.z;
    });
    vector<V> hull;
    for(V m:samples){
     if(hull.size()&&hull.back().x*m.z==m.x*hull.back().z)continue;
     while(hull.size()>1&&dot(line(hull[hull.size()-2],hull.back()),m)>=0)hull.pop_back();
     hull.push_back(m);
    }
    int k=1;while(k<(int)hull.size()&&side(hull[k])>0)k++;
    assert(k<(int)hull.size());a=hull[k-1];b=hull[k];
    assert(iter<100);
   }
  }
  u=x;v=y;
 }
}
