// How far does information travel? Measured on the words alone, without any grammar.  [Empirical]
//
// Usage: ./reach RULE SAMPLES MAXLENGTH     e.g. ./reach S1 300 150000
// Rules: S0 S1 ... and S-1 S-2 ... (slipped counts, no +1), selfleft (previous + this), NC1, NC2, bsum,
// bmax (blind sum and max), median, range, cons, reb, NC4, NC4b (own length twice).
// data/reach.txt was made with SAMPLES = 300 and MAXLENGTH = 150000.
//
// How many runs of A (counted back from the join) ever have descendants that differ? Same from the left.
#include <bits/stdc++.h>
using namespace std;typedef vector<int> V;string R;mt19937_64 g(5);
int f(const V&k,int i,bool circ){int n=k.size();auto L=[&](int j){j+=i;if(circ)return k[((j%n)+n)%n];return j<0||j>=n?0:k[j];};
 int p=L(-1),s=L(0),l=L(1);
 if(R[0]=='S')return L(stoi(R.substr(1)));if(R=="selfleft")return p+s;if(R=="NC1")return s+l;if(R=="NC2")return p+s+l;if(R=="bsum")return p+l;if(R=="bmax")return max(p,l);
 if(R=="median")return max(min(p,s),min(max(p,s),l));if(R=="range")return max({p,s,l})-min({p,s,l});if(R=="cons")return p==l?p:s;
 if(R=="reb"){if(s>p&&s>l)return min(p,l);if(s<p&&s<l)return max(p,l);return s;}
 if(R=="NC4")return L(-2)+p+s+l+L(2);if(R=="NC4b")return L(-2)+p+2*s+l+L(2);abort();}
struct Wd{V a,id;};
void step(Wd&w,bool circ){V v,k,q;int n=w.a.size();for(int i=0;i<n;){int j=i;while(j<n&&w.a[j]==w.a[i])j++;v.push_back(w.a[i]);k.push_back(j-i);q.push_back(w.id[i]);i=j;}
 if(circ&&v.size()>1&&v[0]==v.back()){k[0]+=k.back();v.pop_back();k.pop_back();q.pop_back();}
 int m=v.size();Wd o;o.a.resize(2*m);o.id.resize(2*m);for(int i=0;i<m;i++){o.a[2*i]=f(k,i,circ);o.a[2*i+1]=v[i];o.id[2*i]=o.id[2*i+1]=q[i];}w=move(o);}
int main(int c,char**av){R=av[1];int N=atoi(av[2]);double cap=atof(av[3]);Wd w;for(int i=0;i<400;i++)w.a.push_back(1+g()%3);w.id=w.a;while(w.a.size()<3e6)step(w,true);
 V v,k;for(size_t i=0;i<w.a.size();){size_t j=i;while(j<w.a.size()&&w.a[j]==w.a[i])j++;v.push_back(w.a[i]);k.push_back(j-i);i=j;}
 // entropy per run from blocks of 7 and 8 runs
 double H[2];for(int b=0;b<2;b++){unordered_map<string,int>m;int n=0;for(size_t i=0;i+8<v.size();i++){string s;for(int j=0;j<7+b;j++)s+=char(v[i+j]),s+=char(k[i+j]);m[s]++;n++;}H[b]=0;for(auto&x:m)H[b]-=x.second/(double)n*log(x.second/(double)n);}double h=H[1]-H[0];
 const int A=70;double tot[2]={0,0};vector<double>all,times;int cens=0;
 for(int side=0;side<2;side++){vector<double>r;for(int z=0;z<N;z++){size_t a=g()%(v.size()-A),b,b2;
   auto join=[&](size_t x,size_t y){return v[x+A-1]!=v[y];};
   if(side==0){do b=g()%(v.size()-A);while(!join(a,b));do b2=g()%(v.size()-A);while(!join(a,b2)||b2==b);}else{do b=g()%(v.size()-A);while(!join(b,a));do b2=g()%(v.size()-A);while(!join(b2,a)||b2==b);}
   auto mk=[&](size_t x,size_t y){Wd o;for(int s=0;s<2;s++)for(int i=0;i<A;i++){size_t q=(s?y:x)+i;for(int j=0;j<k[q];j++){o.a.push_back(v[q]);o.id.push_back(s*A+i);}}return o;};
   Wd p=side?mk(b,a):mk(a,b),q=side?mk(b2,a):mk(a,b2);int best=0,when=0,t=0;while(p.a.size()<cap&&t<400){step(p,false);step(q,false);t++;size_t n=min(p.a.size(),q.a.size()),i=0;int d;
     if(!side){while(i<n&&p.a[i]==q.a[i])i++;int e=min(i<p.a.size()?p.id[i]:2*A,i<q.a.size()?q.id[i]:2*A);d=A-e;}
     else{size_t P=p.a.size(),Q=q.a.size();while(i<n&&p.a[P-1-i]==q.a[Q-1-i])i++;int e=max(i<P?p.id[P-1-i]:0,i<Q?q.id[Q-1-i]:0);d=e-A+1;}
     if(d>best)best=d,when=t;}
   if(best>A-6)cens++;r.push_back(max(best,0));times.push_back(when);}
  double s=0;for(double x:r)s+=x;tot[side]=s/N;sort(r.begin(),r.end());all.push_back(r[N*9/10]);}
 double tm=0;for(double x:times)tm+=x;sort(times.begin(),times.end());
 printf("%s from_right=%.2f from_left=%.2f total=%.2f q90=%g/%g entropy=%.3f info=%.2f time_mean=%.1f time_q90=%g near_end=%d\n",R.c_str(),tot[0],tot[1],tot[0]+tot[1],all[0],all[1],h,h*(tot[0]+tot[1]),tm/times.size(),times[times.size()*9/10],cens);}
