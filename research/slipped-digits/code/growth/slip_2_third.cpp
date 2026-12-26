// Third program for slip 2 (GROWTH_RATE.md), by ChatGPT, from its review of pull request 127: the main list, its pieces, the 85 outside and lambda.
// It writes out counts and digits, compares stretches in full, and uses whole numbers only.
//     g++ -O3 -std=c++17 -o third slip_2_third.cpp && ./third
#include<bits/stdc++.h>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
// encode (value,length) as 3*value+length-1
string emit(const string&s,int n,bool circle=false){
 // A partial block ends before a count owned by the next digit.
 assert(circle ? n==s.size() : n+3<=s.size());
 string a,b;
 for(int i=0;i<n+(circle?0:1);i++){
 a+=char(1+s[(i+2)%s.size()]%3);
 a+=char(s[i]/3);
 }
 if(circle){a+=a.substr(0,1);a[0]=0;}
 for(int i=1;i<=2*n;i++){
 if(!circle && i==2*n && a[i]==a[i+1])break;
 if(i==1||a[i]!=a[i-1])b+=char(3*a[i]);
 else b.back()++;
 if(i==1 && a[0]==a[1])b.back()++;
 }
 if(circle && b.front()/3==b.back()/3){b[0]+=b.back()%3+1;b.pop_back();}
 return b;
}
int main(){
 string s{3,9,6};
 while(s.size()<100000)s=emit(s,s.size(),true);
 unordered_map<string,int> idx;idx.reserve(3000000);vector<const string*> v;
 auto put=[&](string t){auto [it,ok]=idx.emplace(t,v.size());if(ok)v.push_back(&it->first);return it->second;};
 int m=s.size();s+=s.substr(0,89);for(int i=0;i<m;i++)put(s.substr(i,90));
 vector<array<int,2>> g; int spare=999;
 for(int i=0;i<v.size();i++){
 auto &w=*v[i];auto y=emit(w,87);int k=emit(w,1).size();
 spare=min(spare,int(y.size())-89-k);assert(spare>=0);
 g.push_back({put(y.substr(0,90)),k==2?put(y.substr(1,90)):-1});
 }
 int n=v.size();cout<<n<<" spare "<<spare<<endl;
 // iterative Kosaraju
 vector<int>d(n),order,head(n,-1),prev,src;
 for(int i=0;i<n;i++)for(int j:g[i])if(j>=0){prev.push_back(head[j]);head[j]=src.size();src.push_back(i);}
 for(int a=0;a<n;a++)if(!d[a]){
 vector<int>st{a};while(st.size()){int i=st.back();st.pop_back();if(i<0){order.push_back(~i);continue;}if(d[i])continue;d[i]=1;st.push_back(~i);for(int j:g[i])if(j>=0)st.push_back(j);}
 }
 vector<int>c(n,-1),sz;reverse(order.begin(),order.end());
 for(int a:order)if(c[a]<0){vector<int>q{a};c[a]=sz.size();for(int h=0;h<q.size();h++)for(int e=head[q[h]];e>=0;e=prev[e])if(c[src[e]]<0)c[src[e]]=c[a],q.push_back(src[e]);sz.push_back(q.size());}
 int root=order[0];cout<<"components "<<sz.size()<<" first "<<sz[0]<<endl;
 vector<int>q{root};fill(d.begin(),d.end(),-1);d[root]=0;int p=0;
 for(int h=0;h<q.size();h++){int i=q[h];for(int j:g[i])if(j>=0){if(d[j]<0)d[j]=d[i]+1,q.push_back(j);if(!c[j])p=gcd(p,d[i]+1-d[j]);}}
 cout<<"period "<<p<<" accessible "<<q.size()<<endl;
 map<int,int> digits; int pairs=0; for(int i=0;i<n;i++)if(c[i]){digits[(*v[i])[0]/3]++;for(int j=0;j<n;j++)if(c[j]&&v[i]->substr(1)==v[j]->substr(0,89))pairs++;} for(auto [a,b]:digits)cout<<"digit "<<a<<" count "<<b<<endl;cout<<"pairs "<<pairs<<endl;
 assert(n==2848039 && spare==4 && sz.size()==59 && sz[0]==2847954);
 assert(p==1 && q.size()==n && digits[1]==85 && !pairs);
 map<int,int> hist;set<string> prefixes;
 for(int i=0;i<n;i++)if(c[i]){
 assert(g[i][1]<0&&c[g[i][0]]);int j=i,t=0;while(sz[c[j]]==1){++t;assert(t<100);j=g[j][0];}assert(sz[c[j]]==28);hist[t]++;
 if(!t){string x;int h=i;do{x+=char('0'+(*v[h])[0]%3+1);h=g[h][0];}while(h!=i);if(prefixes.empty())cout<<"length sequence "<<x<<endl;prefixes.insert(x);}
 }
 for(auto [a,b]:hist)cout<<a<<" steps: "<<b<<endl;
 cout<<"distinct length cycles "<<prefixes.size()<<endl;
 assert(hist[0]==28 && hist.rbegin()->first==21 && prefixes.size()==14);
 string motif="23122122222322";
 assert(prefixes.count(motif+motif));
 // Compute positive trial weights on the core, zero elsewhere.
 using I=unsigned __int128;
 using L=I;
 vector<I> u(n),w(n);for(int i=0;i<n;i++)if(!c[i])u[i]=I(1)<<108;
 for(int t=1;t<=1200;t++){
 I peak=0;
 for(int i=0;i<n;i++){
 auto [a,b]=g[i];w[i]=u[a]+(b<0?0:u[b]);peak=max(peak,w[i]);
 }
 if(peak>(I(1)<<114))for(auto &x:w)x>>=1;
 swap(w,u);
 if(t%600==0){
 L scale=1;for(int j=0;j<24;j++)scale*=10;L lo=scale*3,hi=0;
 for(int i=0;i<n;i++)if(!c[i]){auto [a,b]=g[i];assert(u[i]>0);L z=u[a]+(b<0?0:u[b]),k=z/u[i];assert(k<10);z%=u[i];for(int l=0;l<8;l++){z*=1000;k=k*1000+z/u[i];z%=u[i];}lo=min(lo,k);hi=max(hi,L(k+1));}
 if(t==1200){
   assert(lo==I(1264767044754ULL)*1000000000000ULL+373972627641ULL);
   assert(hi==I(1264767044754ULL)*1000000000000ULL+373972635272ULL);
 }
 auto str=[](I x){string s;while(x){s=char(48+x%10)+s;x/=10;}return s;};cout<<t<<" lo "<<str(lo)<<" hi "<<str(hi)<<" /1e24"<<endl;
 }
 }
}
