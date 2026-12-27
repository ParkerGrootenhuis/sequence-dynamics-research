// FEW_INSERTIONS.md: the search of few_insertions.cpp again, by ChatGPT, written independently.   g++ -O3 -std=c++17
//   ./few_insertions_third V0 G FROM TO     One row for each slip: digit, cap, S, candidates, furthest place, how many get to 3S
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <cstdlib>
#include <vector>
using namespace std;
constexpr int M=2100;
int root,cap,lo,hi,mirror[4],best[M];
long long tried[M],ok[M],nodes;
struct Tape{
 int d[3*M+8],c[3*M+8];
};
Tape a,b;
// Positions in c1 v1 c2 v2 ... start at zero. j is first digit slot index (one based).
bool writeGroup(Tape &u,Tape &other,int i,int len,int &slot,int &used){
 if((slot&1)&&len==3)return false;
 int j=slot/2+1;
 assert(j<i);
 bool single=!(slot&1)&&len==1;
 int symbol=single?6-u.d[j-1]-u.d[j]:u.d[j];
 other.d[i]=symbol;
 used+=single;
 for(int end=slot+len;slot<end;slot++)if(!(slot&1))u.c[slot/2+1]=symbol;
 return true;
}
void finish(int s,int slots,int h){
 tried[s]++;
 int x=slots,y=slots,used=2*h,i=s+1;
 for(;i<=3*s;i++){
  assert(i-s<=(x+1)/2 && i-s<=(y+1)/2);
  int l=b.c[i-s],r=a.c[i-s];
  if(!writeGroup(a,b,i,l,x,used)||!writeGroup(b,a,i,r,y,used)||used>cap)break;
 }
 best[s]=max(best[s],i-1);
 ok[s]+=i==3*s+1;
}
// For each hypothetical common start parity of level 2, charge all mandatory
// singletons there from the counts generated so far. Odd lengths flip parity.
struct Cost{
 int paid[2]={0,0},odd=0;
 void take(int symbol){
  for(int bit=0;bit<2;bit++){
   if(bit^odd){if(symbol==3)paid[bit]=100000;}
   else if(symbol==1)paid[bit]++;
  }
  odd^=symbol&1;
 }
};
void visit(int n,int slot,int h,Cost l,Cost r){
 nodes++;
 if(n>=lo && l.paid[slot&1]+r.paid[slot&1]+2*h<=cap)finish(n,slot,h);
 if(n==hi)return;
 int j=1+slot/2;
 for(int len=1;len<=3-(slot&1);len++){
  bool single=len==1&&!(slot&1);
  int k=h+single;
  if(2*k>cap)continue;
  int z=single?6-a.d[j-1]-a.d[j]:a.d[j];
  a.d[n+1]=mirror[z];b.d[n+1]=z;
  Cost u=l,v=r;
  for(int t=slot;t<slot+len;t++)if(!(t&1)){
   a.c[t/2+1]=z;b.c[t/2+1]=mirror[z];
   u.take(z);v.take(mirror[z]);
  }
  if(2*k+min(u.paid[0]+v.paid[0],u.paid[1]+v.paid[1])<=cap)
   visit(n+1,slot+len,k,u,v);
 }
}
int main(int argc,char**argv){
 if(argc!=5)return 2;
 root=atoi(argv[1]);cap=atoi(argv[2]);lo=atoi(argv[3]);hi=atoi(argv[4]);
 assert((root==1||root==3)&&lo>cap&&lo<=hi&&hi<M);
 for(int i=1;i<=3;i++)mirror[i]=i==root?root:6-i-root;
 a.d[0]=b.d[0]=root;
 a.d[1]=b.c[1]=2; b.d[1]=a.c[1]=mirror[2];
 Cost l,r;l.take(a.c[1]);r.take(b.c[1]);
 visit(1,1,1,l,r);
 for(int s=lo;s<=hi;s++)cout<<root<<" "<<cap<<" "<<s<<" "<<tried[s]<<" "<<best[s]<<" "<<ok[s]<<"\n";
 cerr<<"nodes "<<nodes<<"\n";
}
