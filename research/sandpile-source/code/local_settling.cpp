// Lemma 3 of LIMIT_PROOF.md: a disc of radius K settles in at most (7/4)|B_K|(K+1)^2 steps.
// Checks on random starts (heights 0..7, only sites of the disc topple) that the weight P falls by at
// least 4 per topple. Usage: ./local_settling [KMAX]   (default 48; data/local_settling.txt)
#include <bits/stdc++.h>
using namespace std;int main(int c,char**v){int kmax=c>1?atoi(v[1]):48;mt19937 g(1);long fail=0;for(int K:{2,4,6,8,12,16,24,32,48}){if(K>kmax)break;int W=2*K+5,o=K+2;auto id=[&](int x,int y){return (y+o)*W+x+o;};vector<int>in;for(int y=-K;y<=K;y++)for(int x=-K;x<=K;x++)if(x*x+y*y<=K*K)in.push_back(id(x,y));
 auto wt=[&](int i){int x=i%W-o,y=i/W-o;return (long)(K+1)*(K+1)-x*x-y*y;};int worst=0;long wt_top=0;double ratio=0;int full=0;
 for(int z=0;z<(K>24?20:200);z++){vector<int>s(W*W,0);vector<char>I(W*W,0);for(int i:in){I[i]=1;s[i]=z==0?7:z%2?g()%8:4+g()%4;}long P0=0;for(int i:in)P0+=s[i]*wt(i);long P=P0,top=0;int steps=0;for(;;){vector<int>T;for(int i:in)if(s[i]>=4)T.push_back(i);if(T.empty())break;steps++;top+=T.size();for(int i:T){s[i]-=4;for(int d:{1,-1,W,-W})if(I[i+d])s[i+d]++;}long Q=0;for(int i:in)Q+=s[i]*wt(i);if(Q>P-4*(long)T.size())fail++;P=Q;}
  if(4*top>P0)fail++;if(z==0)full=steps;worst=max(worst,steps);wt_top=max(wt_top,top);}
 double bound=7./4*in.size()*(K+1)*(K+1);printf("K=%d sites=%zu longest settle %d (from all 7s: %d) most topplings %ld bound %.0f  J/K^2=%.2f\n",K,in.size(),worst,full,wt_top,bound,(double)worst/K/K);fflush(stdout);}
 printf("violations %ld\n",fail);puts(fail?"FAILED":"PASSED");return fail!=0;}
