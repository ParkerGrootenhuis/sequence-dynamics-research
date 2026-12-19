#include <iostream>
#include <string>
#include <algorithm>
using namespace std;
int main(){
string s="1",t,ref=s;long long a=0,b=0,drop=0,up=0;int mx=1,rt=0;
for(int n=1;n<=4000000;n++){
 t.clear();
 for(int i=0,j;i<(int)s.size();i=j){
 for(j=i+1;j<(int)s.size()&&s[j]==s[i];j++);
 if(j-i>1){b+=j-i;continue;}
 if(s[i]=='9'){t+="10";a++;}else t+=char(s[i]+1);
 }
 drop+=t.size()<s.size();up+=t.size()>s.size();
 if(t==ref){cout<<"repeat "<<rt<<" "<<n<<endl;break;}
 if((n&(n-1))==0){ref=t;rt=n;}
 mx=max(mx,int(t.size()));s.swap(t);
 if(n%100000==0||n<24||n==1000||n==10000||n==65536)cout<<n<<" "<<s.size()<<" "<<mx<<" "<<a<<" "<<b<<" "<<drop<<" "<<up<<" "<<s.substr(0,45)<<endl;
}}
