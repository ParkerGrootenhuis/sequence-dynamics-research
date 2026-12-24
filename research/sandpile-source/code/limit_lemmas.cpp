// Tries to falsify each lemma of LIMIT_PROOF.md on real piles.
// usage: limit_lemmas NMAX N1 N2 ...   (rings at which to test, increasing, at most NMAX)
// Prints PASSED if no exact statement failed. The remaining figures are for information.
#include <bits/stdc++.h>
using namespace std;typedef int I;long fails=0;typedef vector<I> V;int R,W;inline int id(int x,int y){return (y+R)*W+x+R;}
mt19937 rng(7);
struct Src{V u,g;int r=0;long t=0;Src():u(W*W,0),g(W*W,0){}void step(){static vector<int>T;T.clear();int L=min(r+1,R-1);for(int y=-L;y<=L;y++)for(int x=-L;x<=L;x++){int i=id(x,y);if((x||y)&&g[i]>=4)T.push_back(i);}T.push_back(id(0,0));
  for(int i:T){u[i]++;g[i]-=4;g[i+1]++;g[i-1]++;g[i+W]++;g[i-W]++;int x=i%W-R,y=i/W-R;r=max(r,max(abs(x),abs(y)));}g[id(0,0)]=0;t++;}};
void settle(V&g,V&u,bool origin){bool any=true;while(any){any=false;for(int y=-R+1;y<R;y++)for(int x=-R+1;x<R;x++){int i=id(x,y);if(!origin&&!x&&!y)continue;int q=g[i]>>2;if(g[i]>=4){any=true;g[i]-=4*q;u[i]+=q;g[i+1]+=q;g[i-1]+=q;g[i+W]+=q;g[i-W]+=q;}}}}
int main(int c,char**a){
 {R=40;W=2*R+1;int bad=0,n=0;V g(W*W,0),u(W*W,0);for(int M=1;M<=3000;M++){g[id(0,0)]++;settle(g,u,true);int T=u[id(0,0)];if(M%50)continue;V h(W*W,0),v(W*W,0);int o=id(0,0);v[o]=T;h[o+1]=h[o-1]=h[o+W]=h[o-W]=T;settle(h,v,false);n++;bad+=v!=u;}
  fails+=bad;printf("Lemma 2: classic pile = stopped-source pile: %d tested, %d failures\n",n,bad);}
 R=atoi(a[1])+12;W=2*R+1;Src s;vector<int>want;for(int i=2;i<c;i++)want.push_back(atoi(a[i]));
 for(int n:want){while(s.r<n-1)s.step();int hmax=0;for(int x:s.g)hmax=max(hmax,x);
  V g=s.g,v=s.u;settle(g,v,false);int neg=0;long mu=0,mv=0;double sup=0,sup2=0;for(int y=-R;y<=R;y++)for(int x=-R;x<=R;x++){int i=id(x,y);neg+=v[i]<s.u[i];mu+=s.g[i];if(x||y)mv+=g[i];double q=hypot(x,y);if(q>=.1*n)sup=max(sup,double(v[i]-s.u[i]));if(q>=.3*n)sup2=max(sup2,double(v[i]-s.u[i]));}
  fails+=neg+(hmax>7);printf("n=%d t=%ld max height %d; u<=v failures %d; mass u/v %.4f; sup(v-u)/mass: |x|>.1n %.4f, |x|>.3n %.4f; t/(m ln m/4pi)=%.3f\n",n,s.t,hmax,neg,(double)mu/mv,sup/mv,sup2/mv,s.t/(mu*log((double)mu)/4/M_PI));
  // edge lemma on settled pile
  int bad=0,tot=0;double mr=9;for(int k=0;k<3000;k++){int x0=rng()%(2*n)-n,y0=rng()%(2*n)-n,q=1+rng()%(n/4);if(hypot(x0,y0)<q+2)continue;long e=0,m=0,F=0;for(int y=max(-R+2,y0-q-1);y<=min(R-2,y0+q+1);y++)for(int x=max(-R+2,x0-q-1);x<=min(R-2,x0+q+1);x++){int i=id(x,y);auto in=[&](int X,int Y){return (X-x0)*(X-x0)+(Y-y0)*(Y-y0)<=q*q&&v[id(X,Y)]>0;};bool f=in(x,y);F+=f;if(f||in(x+1,y)||in(x-1,y)||in(x,y+1)||in(x,y-1))m+=g[i];e+=(f||in(x+1,y));e+=(f||in(x,y+1));}
   // the box covers every edge except those leaving its left/bottom side, which touch no F site
   if(F){tot++;bad+=m<e;mr=min(mr,(double)m/F);}}
  fails+=bad+(mr<2);printf("   Lemma 4: %d balls, %d failures, least grains per toppled site %.3f (proof needs 2)\n",tot,bad,mr);
  // nondegeneracy
  double c0=1e9;for(int y=0;y<=n;y+=1)for(int x=y;x<=n;x+=1){if(v[id(x,y)]<1||v[id(x,y)]>3)continue;for(int q=4;q<hypot(x,y)/2;q*=2){int m=0;for(int Y=y-q;Y<=y+q;Y++)for(int X=x-q;X<=x+q;X++)if((X-x)*(X-x)+(Y-y)*(Y-y)<=q*q&&abs(X)<R&&abs(Y)<R)m=max(m,v[id(X,Y)]);c0=min(c0,(double)m/q/q);}}
  fails+=c0<=0;printf("   Lemma 7: topples within r of the rim: at least %.3f r^2\n",c0);
  // patches
  for(int K:{6,12,24}){if(2.5*K>.2*n)continue;double sum=0;int J=0,cnt=0,viol=0,mx=0;struct P{int x,y;V w;};vector<P>ps;for(int k=0;k<60;k++){double th=rng()*2*M_PI/4294967296.,q=n*(.25+.5*(rng()/4294967296.));int X=lround(q*cos(th)),Y=lround(q*sin(th));V w=s.u,h=s.g;int st=0;while(true){vector<int>T;for(int y=Y-K;y<=Y+K;y++)for(int x=X-K;x<=X+K;x++)if((x-X)*(x-X)+(y-Y)*(y-Y)<K*K&&h[id(x,y)]>=4)T.push_back(id(x,y));if(T.empty())break;st++;for(int i:T){w[i]++;h[i]-=4;h[i+1]++;h[i-1]++;h[i+W]++;h[i-W]++;}}J=max(J,st);int d=w[id(X,Y)]-s.u[id(X,Y)];sum+=d;mx=max(mx,d);cnt++;ps.push_back({X,Y,w});}
   Src z=s;for(int j=0;j<J;j++)z.step();for(auto&p:ps)for(int y=p.y-K;y<=p.y+K;y++)for(int x=p.x-K;x<=p.x+K;x++)viol+=p.w[id(x,y)]>z.u[id(x,y)];
   fails+=viol;printf("   patches K=%d: longest settle %d steps, topples owed at centre: mean %.2f max %d (scaled by K^2: %.4f); comparison failures %d\n",K,J,sum/cnt,mx,sum/cnt/K/K,viol);}
  fflush(stdout);}
 puts(fails?"FAILED":"PASSED");return fails!=0;}
