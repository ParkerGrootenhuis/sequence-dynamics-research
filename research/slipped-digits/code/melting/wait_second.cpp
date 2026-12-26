// MELTING.md: the longest wait, second program. By ChatGPT (review of pull request 129); the slip is now an argument.  [Finite]
//     g++ -O3 -std=c++17 -o wait_second wait_second.cpp && ./wait_second S     (columns: slip, steps, possible or not, nodes)
#include <cstdio>
#include <cstdlib>
#include <cstring>
int S,T,n[32],r[32][4096];
long long nodes;
bool push(int t,int z){
 if(n[t]>=4096)std::abort();
 int j=n[t]++;
 r[t][j]=z;
 if(t && j<=S && z%4!=r[0][j]%4)return false;
 if(t==T || j<=S)return true;
 int i=j-S-1;
 int v=r[t][i]/4,w=r[t][i+1]/4,a=r[t][j-1]%4,b=z%4;
 int k=1+(a==v)+(b==v);
 bool insert=b!=v && b!=w;
 if(!i && !insert)return false;
 if(!push(t+1,4*v+k))return false;
 return !insert || push(t+1,4*b+1);
}
bool search(){
 if(n[T]>S)return true;
 int old[32];memcpy(old,n,sizeof n);
 for(int v=1;v<=3;v++){
  if(n[0] && r[0][n[0]-1]/4==v)continue;
  for(int k=1;k<=3;k++){
   ++nodes;
   if(push(0,4*v+k)&&search())return true;
   memcpy(n,old,sizeof n);
  }
 }
 return false;
}
int main(int c,char**q){
 int a[]={0,6,5,5,7,8,8};S=atoi(q[1]);if(S<1||S>6)return 2;
 for(T=a[S];T<=a[S]+1;T++){
  nodes=0;memset(n,0,sizeof n);bool ok=search();
  printf("%d %d %d %lld\n",S,T,ok,nodes);if(ok){for(int i=0;i<n[0];i++)printf("%d%d ",r[0][i]/4,r[0][i]%4);puts("");}
  fflush(stdout); if(!ok)break;
 }
}
