#include <bits/stdc++.h>
using namespace std;
int main(){
cout<<"base,first,period,peak,stop,length\n";
for(int b=2;b<=129;++b){
 vector<int> s{1},t;
 int p=b*(b-1),L=1,n=0;map<vector<int>,int> seen;
 for(;;n++){
 if(n>=3*p+10||s.size()>12*b){
 cout<<b<<",-1,-1,"<<L<<","<<n<<","<<s.size()<<endl;break;}
 if(auto it=seen.find(s);it!=seen.end()){
 cout<<b<<","<<it->second<<","<<n-it->second<<","<<L<<","<<n<<","<<s.size()<<endl;break;}
 seen[s]=n;t.clear();
 for(int i=0,j;i<(int)s.size();i=j){
 for(j=i+1;j<(int)s.size()&&s[j]==s[i];j++){}
 if(i+1<j)continue;
 if(s[i]==b-1)t.push_back(1),t.push_back(0);else t.push_back(s[i]+1);
 }
 s.swap(t);L=max(L,(int)s.size());
 }
}
}
