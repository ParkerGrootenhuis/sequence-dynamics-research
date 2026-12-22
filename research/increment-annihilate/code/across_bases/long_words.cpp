// Long random words: registers (=1+ascents) and length over time. Leading digit nonzero.
#include <bits/stdc++.h>
using namespace std;typedef vector<unsigned char> W;int b;
void stepw(const W&w,W&x){x.clear();size_t L=w.size();for(size_t i=0;i<L;){size_t j=i+1;while(j<L&&w[j]==w[i])j++;if(j==i+1){if(w[i]==b-1){x.push_back(1);x.push_back(0);}else x.push_back(w[i]+1);}i=j;}}
int main(int c,char**v){b=atoi(v[1]);int L0=atoi(v[2]);long T=atol(v[3]);mt19937_64 g(atoi(v[4]));W w(L0),x;for(auto&d:w)d=g()%b;if(!w[0])w[0]=1;
 printf("b=%d L0=%d:",b,L0);long nx=0;size_t pk=0;for(long t=0;t<=T&&w.size();t++){pk=max(pk,w.size());if(t==nx){long r=1;for(size_t i=1;i<w.size();i++)r+=w[i-1]<w[i];printf(" t%ld:%ld/%zu",t,r,w.size());nx=nx?nx*2:250;}stepw(w,x);w.swap(x);}
 printf("  peak len %zu\n",pk);}
