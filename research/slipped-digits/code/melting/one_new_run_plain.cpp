// WAIT_STRUCTURE.md: the same numbers as one_new_run.cpp, without any pruning.   g++ -O3 -fopenmp -std=c++20;  ./one_new_run_plain S
#include <bits/stdc++.h>
using namespace std;
// every choice of c_2..c_{S-1} and of the two cases, texts as arrays from place 1 on, no pruning, no relative places
int main(int c,char**w){int S=atoi(w[1]);const int M=1200;long h[16]={0},end=0,cross=0;int mx=0,quiet=0;
 #pragma omp parallel for schedule(dynamic,256) reduction(+:h[:16],end,cross) reduction(max:mx,quiet)
 for(long z=0;z<(1L<<(S-1));z++){vector<int> C[2],V[2];for(int x=0;x<2;x++){C[x].assign(M+9,0);V[x].assign(M+9,0);V[x][0]=3;}
  // lengths of the groups 1..S: c_1 alone; group p holds v_{p-1}, and c_i goes left (bit 0) or right (bit 1)
  vector<int> L(S+1,1);for(int i=2;i<=S;i++){int right=z>>(i-2)&1;if(right){if(i+1<=S)L[i+1]++;}else L[i]++;}
  int s[2]={0,0},q[2]={1,1},dead=0;C[0][1]=1;C[1][1]=2;V[0][1]=2;V[1][1]=1;vector<pair<int,int>> ln;
  auto grp=[&](int x)->int{ // 0 dead, 1 moved, 2 stuck
   int p=q[x],len=p<=S?L[p]:C[1-x][p-S];if(!len)return 2;int i=s[x]/2+1;if(!V[x][i])return 2;int d;
   if(s[x]%2==0){if(len==1){d=6-V[x][i-1]-V[x][i];C[x][i]=d;if(p>S)ln.push_back({p,x});}else{d=V[x][i];C[x][i]=d;if(len==3)C[x][i+1]=d;}}
   else{if(len==3)return 0;d=V[x][i];if(len==2)C[x][i+1]=d;}
   V[1-x][p]=d;s[x]+=len;q[x]++;return 1;};
  while(true){bool mv=false;for(int x=0;x<2&&!dead;x++){if(q[x]>M-S-5)continue;int p=q[x],r=grp(x);if(r==1)mv=true;if(r==0){dead=p;while(q[1-x]<dead){int pp=q[1-x];r=grp(1-x);if(r==0){dead=pp;break;}if(r==2)break;}}}
   if(dead)break;if(!mv){if(min(q[0],q[1])>M-S-5){end++;dead=M;}else{cross++;dead=min(q[0],q[1]);}break;}}
  if(dead>2*S){for(int k=2;k<16;k++)if(dead>=S+S*(k+2)/4)h[k]++;}
  sort(ln.begin(),ln.end());int e=min(dead,min(q[0],q[1])),lp=2*S;for(auto&a:ln)if(a.first>2*S&&a.first<e){quiet=max(quiet,a.first-lp-1);lp=a.first;}if(e>2*S)quiet=max(quiet,e-lp-1);mx=max(mx,dead);}
 printf("S=%d endless %ld crossing %ld; alive at 3S, 3.25S, ..:",S,end,cross);for(int k=6;k<12;k++)printf(" %ld",h[k]);printf("; last %d, quiet %d\n",mx,quiet);}