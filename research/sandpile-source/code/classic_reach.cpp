// usage: classic_reach K   piles of 2^(k/2) grains up to 2^K; K = 21 takes several minutes
// classic pile of N grains: odometer by monotone relaxation from the previous (half-size) pile; exact by abelian property
#include <bits/stdc++.h>
using namespace std;typedef long long ll;
int main(int c,char**v){int kmax=atoi(v[1]);const int W=1700;vector<ll>g((W+2)*(W+2),0),u((W+2)*(W+2),0);auto I=[&](int y,int x){return (size_t)(abs(y)*(W+2)+abs(x));};
 int r=0;ll N=0;for(int k=0;k<=kmax;k++)for(int h=0;h<(k<kmax?2:1);h++){ll M=h?(ll)llround(pow(2,k+.5)):(1LL<<k);if(M<=N)continue;g[0]+=M-N;N=M;bool any=true;
  while(any){any=false;for(int col=0;col<2;col++)for(int y=0;y<=r;y++)for(int x=(y+col)&1;x<=r;x+=2){size_t i=I(y,x);ll q=g[i]>>2;if(q<=0)continue;any=true;g[i]-=4*q;u[i]+=q;if(x==r||y==r)r=max(x,y)+1;
     // quarter-plane with mirror axes: a neighbour on an axis gets grains from both mirror images
     g[I(y,x+1)]+=q; g[I(y+1,x)]+=q; if(x>0)g[I(y,x-1)]+=x==1?2*q:q; if(y>0)g[I(y-1,x)]+=y==1?2*q:q;}}
  int R=0,R0=0;for(int y=0;y<=r;y++)for(int x=0;x<=r;x++)if(g[I(y,x)]||u[I(y,x)]){R=max(R,max(x,y));if(y==0)R0=max(R0,x);}
  ll tot=0;for(int y=0;y<=r;y++)for(int x=0;x<=r;x++)tot+=g[I(y,x)]*(y?2:1)*(x?2:1);
  if(k>=8)printf("N=%lld ok=%d reach=%d axis=%d N/n^2=%.4f  C=N/(2pi n^2)=%.4f topples at centre=%lld\n",N,tot==N,R,R0,(double)N/R/R,N/(2*M_PI*R*R),u[0]);fflush(stdout);}}
