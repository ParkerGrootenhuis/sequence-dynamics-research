// Collision left-survivor depths over a long run; also the last step at which any collision reached depth < 65 or < 100.
#include <bits/stdc++.h>
using namespace std;typedef uint64_t u64;const int B=10;
int main(int c,char**v){u64 N=atoll(v[1]);vector<int>w={1},x,dep;vector<u64>hist(2048,0);u64 last65=0,last100=0;int mind=1<<30;u64 mindat=0;
 for(u64 n=0;n<N;n++){size_t L=w.size();dep.resize(L);dep[0]=0;for(size_t k=1;k<L;k++)dep[k]=dep[k-1]+(w[k-1]-w[k]+B)%B;
  x.clear();int prev=-1;bool br=false;
  for(size_t i=0;i<L;){size_t j=i;while(j<L&&w[j]==w[i])j++;
   if(j-i>1){br=true;if(i==0){printf("LEFT END ERASED %llu\n",(unsigned long long)n);}}
   else{if(prev>=0&&br){long S=dep[i]-dep[prev];int a=w[prev],cc=w[i];int a2=a==9?0:a+1,cf=cc==9?1:cc+1;long nw=(a2-cf+B)%B+(cc==9?1:0);
      if(S>nw){int d=dep[prev];if(d<65)last65=n+1;if(d<100)last100=n+1;if(n>=100000){hist[min(d,2047)]++;if(d<mind){mind=d;mindat=n+1;}}}}
     br=false;prev=i;if(w[i]==9){x.push_back(1);x.push_back(0);}else x.push_back(w[i]+1);}i=j;}
  w.swap(x);}
 printf("steps %llu. last collision reaching depth <65: step %llu; <100: step %llu. shallowest after step 1e5: %d at %llu\n",(unsigned long long)N,(unsigned long long)last65,(unsigned long long)last100,mind,(unsigned long long)mindat);
 printf("collisions by left depth, in bins of 10 sites:\n");for(int b=0;b<40;b++){u64 s=0;for(int d=10*b;d<10*b+10;d++)s+=hist[d];if(s)printf(" %d-%d:%llu",10*b,10*b+9,(unsigned long long)s);}puts("");}
