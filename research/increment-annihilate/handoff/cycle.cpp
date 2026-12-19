#include <iostream>
#include <string>
#include <unordered_map>
#include <algorithm>
using namespace std;
int main(){
    string s="1",t;
    unordered_map<string,int> seen;
    int peak=1;
    for(int n=0;n<=1125095;n++){
        auto result=seen.emplace(s,n);
        if(!result.second){
            int start=result.first->second;
            cout<<start<<" "<<n<<" "<<n-start<<" "<<peak<<" "<<s<<endl;
            return (start==486959 && n==1125095 && peak==221)?0:1;
        }
        t.clear();
        for(int i=0,j;i<(int)s.size();i=j){
            for(j=i+1;j<(int)s.size() && s[j]==s[i];j++){}
            int k=j-i,d=s[i]-'0';
            if(d>=3)continue;
            t+=to_string(k);
            if(k+d<5)t+=s[i];
        }
        peak=max(peak,int(t.size()));
        s.swap(t);
    }
    return 1;
}
