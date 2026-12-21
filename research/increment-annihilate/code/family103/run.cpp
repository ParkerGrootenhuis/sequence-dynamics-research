#include <bits/stdc++.h>
using namespace std;
using W=vector<unsigned char>;
int charge(const W& a,int b){
 int s=0;
 for(int i=1;i<(int)a.size();i++){int d=a[i-1]-a[i];s+=d<0?d+b:d;}
 return s;
}
void tick(const W& a,W& w,int b){
 w.clear();
 for(int i=0,j;i<(int)a.size();i=j){
  int x=a[i];j=i+1;
  if(j<(int)a.size()&&x==a[j]){while(j<(int)a.size()&&x==a[j])++j;continue;}
  if(x==b-1){w.push_back(1);w.push_back(0);}else w.push_back(x+1);
 }
}
int main(){
#ifdef NDEBUG
#error Enable assertions
#endif
ofstream out("trajectory.csv"),ev("events.csv");
out<<"base,step,length,peak,mean_last_window,charge,wraps,boundary_steps,clock_errors\n";
ev<<"base,step,charge_before,charge_after,wraps,left_run,right_run,clock_error\n";
for(int b:{6,10,18,34,66}){
 W a{1,0,3},w;int C=b-2,wrap=0,peak=3,clockerrors=0,boundary=0;
 long long sum=0;
 unordered_map<unsigned long long,int> seen;
 int period=0,start=-1;
 for(int n=0;n<=500000;n++){
  if(!period){
   unsigned long long h=7;
   for(auto x:a)h=h*131+x+1;
   auto [it,ok]=seen.emplace(h,n);
   if(!ok){
    W z{1,0,3},y;
    for(int i=0;i<it->second;i++){tick(z,y,b);z.swap(y);}
    assert(z==a);start=it->second;period=n-start;
   }
  }
  if(n%1000==0){
   out<<b<<","<<n<<","<<a.size()<<","<<peak<<","<<sum/1000.0<<","<<C<<","<<wrap<<","<<boundary<<","<<clockerrors<<"\n";
   sum=0;
  }
  if(n==500000)break;
  int left=a.size()>1&&a[0]==a[1],right=a.size()>1&&a.back()==a[a.size()-2];
  int err=a.front()!=n%(b-1)+1;
  boundary+=(left||right);clockerrors+=err;
  tick(a,w,b);assert(!w.empty());
  int D=charge(w,b),lost=C+(a.front()==b-1)-D;
  if(!left&&!right){assert(lost>=0&&lost%b==0);wrap+=lost/b;}
  if((left||right||lost||err)&&n<30000)ev<<b<<","<<n+1<<","<<C<<","<<D<<","<<((left||right)?-1:lost/b)<<","<<left<<","<<right<<","<<err<<"\n";
  C=D;a.swap(w);peak=max(peak,(int)a.size());sum+=a.size();
 }
 cerr<<b<<" "<<start<<" "<<period<<" "<<peak<<" "<<C<<" "<<wrap<<" "<<boundary<<" "<<clockerrors<<endl;
 out.flush();ev.flush();
}
}
