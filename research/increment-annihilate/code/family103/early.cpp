#include <bits/stdc++.h>
using namespace std;
int main(){
 cout<<"base,event,step,loss\n";
 for(int b:{6,10,18,34,66,130,258,514,1026}){
  vector<int>s{1,0,3},w;
  int prev=b-2,e=0;
  for(int n=1;n<=16*b*b&&e<5;++n){
   w.clear(); int c=0,last=-1;
   for(int i=0,j;i<(int)s.size();i=j){
    int v=s[i];j=i+1;
    if(j<(int)s.size()&&s[j]==v){while(j<(int)s.size()&&s[j]==v)++j;continue;}
    int x=v==b-1?1:v+1;
    if(last>=0)c+=last-x+(last<x?b:0);
    w.push_back(x);last=x;
    if(v==b-1){w.push_back(0);last=0;c++;}
   }
   int loss=prev+(s[0]==b-1)-c;
   if(loss)cout<<b<<","<<++e<<","<<n<<","<<loss<<endl;
   prev=c;s.swap(w);
  }
 }
}
