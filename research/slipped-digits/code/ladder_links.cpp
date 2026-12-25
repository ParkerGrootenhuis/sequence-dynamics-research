// Links between pattern lengths for the ladder: worst case over all possible words. See ../LADDER.md.
//   ./ladder_links 0 15 > links_counts     (20 min on two cores)      ./ladder_links 1 14 > links_digits   (15 min)
// Run in the directory with the files laws and possible from ladder_laws.py. Output:
//   C n j x y   a difference in words of j counts, all used, adds at most x to n new counts and y to n new digits
//   V n m x     the same from words of m digits
//   U1 G x      largest (2*P(no insertion)+P(one)) / growth in G gaps with given counts ;  U2 G x   P(no insertion) / growth, given digits
// Written for this repository.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;typedef double D;const int M=12;
int main(int c,char**v){int mode=atoi(v[1]),Gm=atoi(v[2]);ifstream f("laws");int od,oc;D L;f>>od>>oc>>L;int O=mode==0?od:oc;long P=1;for(int i=0;i<O;i++)P*=3;
 vector<int>id,pos(P,-1);vector<D>s;vector<array<D,3>>q;for(int k=0;k<2;k++){int m;f>>m;for(int i=0;i<m;i++){int a;D b;array<D,3>r;f>>a>>b>>r[0]>>r[1]>>r[2];if(k==mode){pos[a]=id.size();id.push_back(a);s.push_back(b);q.push_back(r);}}}
 int S=id.size();vector<array<int,3>>nx(S);for(int i=0;i<S;i++)for(int w=0;w<3;w++){nx[i][w]=q[i][w]>0?pos[id[i]%(P/3)*3+w]:-1;if(q[i][w]>0&&nx[i][w]<0)q[i][w]=0;}
 vector<vector<char>>ps(9);{ifstream z("possible");int m,k;while(z>>m>>k){int p=1;for(int i=0;i<m;i++)p*=3;ps[m].assign(p,0);for(int i=0;i<k;i++){int w;z>>w;ps[m][w]=1;}}}
 struct R{D g[40][40]={},q[40][40]={},h[40][40]={},U[40]={};};int nt=omp_get_max_threads();vector<R>rs(nt);
 #pragma omp parallel for schedule(dynamic,1)
 for(int job=0;job<27;job++){R&r=rs[omp_get_thread_num()];vector<vector<D>>st(Gm+2,vector<D>((size_t)S*2*M));int pre[3]={job/9,job/3%3,job%3};vector<int>path;
  // mode 1: first letter of the digit word is pre[0]
  function<void(int,int)>rec=[&](int G,int last){ if(G==Gm)return;const vector<D>&cur=st[G];vector<D>&t=st[G+1];
   for(int a=0;a<3;a++){int lvl=mode==0?G:G+1;if(lvl<3&&a!=pre[lvl])continue;if(mode==1&&a==last)continue;
    if(mode==0){path.push_back(a);int m=min<int>(8,path.size()),w=0;for(int i=path.size()-m;i<(int)path.size();i++)w=w*3+path[i];if(!ps[m][w]){path.pop_back();continue;}}
    fill(t.begin(),t.end(),0);D T[M][2][2]={};int top=min(M,G+1);
    for(int x=0;x<S;x++){int lv=id[x]%3;const D*p0=&cur[(size_t)x*2*M];
     for(int w=0;w<3;w++){D qq=q[x][w];if(qq==0)continue;bool in=mode==0?(lv!=a&&w!=a&&w!=lv):(w!=a&&w!=last);D*o0=&t[(size_t)nx[x][w]*2*M];
      for(int F=0;F<2;F++){const D*p=p0+F*M;int nF=G==0?in:F;D*o=o0+nF*M;for(int i=0;i<top;i++){int k=min(M-1,i+in);D y=p[i]*qq;o[k]+=y;T[k][nF][in]+=y;}if(G==0)break;}}}
    int g=G+1;auto all=[&](int i){return i<0||i>=M?0.:T[i][0][0]+T[i][0][1]+T[i][1][0]+T[i][1][1];};auto fi=[&](int i){return i<0||i>=M?0.:T[i][1][0]+T[i][1][1];};auto la=[&](int i){return i<0||i>=M?0.:T[i][0][1]+T[i][1][1];};auto bo=[&](int i){return i<0||i>=M?0.:T[i][1][1];};
    r.U[g]=max(r.U[g],(mode==0?2*all(0)+all(1):all(0))/L);
    if(mode==0){int j=g;if(j>=2)for(int n=max(1,j-1);n<=j-1+M-2;n++){D x=0;for(int F=0;F<2;F++)for(int l=0;l<2;l++)for(int i=0;i<M;i++){int in_=i-F-l;if(in_<0)continue;x+=T[i][F][l]*((in_==n-j+1)+(in_==n-j)*(F+l)+(in_==n-j-1)*(F&&l));}r.g[n][j]=max(r.g[n][j],x/L);}
     for(int n=max(1,j-1);n<=j+M-2;n++){D x=all(n-j-1)+fi(n-j)+la(n-j)+(j>=2?bo(n-j+1):0);r.q[n][j]=max(r.q[n][j],x/L);}}
    else{int m=g+1;for(int n=max(1,m-1);n<=m+M-2;n++){D x=all(n-m)+fi(n-m+1)+la(n-m+1)+(m>=3?bo(n-m+2):0);r.h[n][m]=max(r.h[n][m],x/L);}}
    rec(G+1,a);if(mode==0)path.pop_back();}};
  for(int i=0;i<S;i++)st[0][(size_t)i*2*M]=s[i];rec(0,mode==0?-1:pre[0]);}
 R r=rs[0];for(auto&x:rs){for(int i=0;i<40;i++){r.U[i]=max(r.U[i],x.U[i]);for(int j=0;j<40;j++){r.g[i][j]=max(r.g[i][j],x.g[i][j]);r.q[i][j]=max(r.q[i][j],x.q[i][j]);r.h[i][j]=max(r.h[i][j],x.h[i][j]);}}}
 for(int n=1;n<40;n++)for(int j=1;j<40;j++){if(r.g[n][j]>0||r.q[n][j]>0)printf("C %d %d %.9f %.9f\n",n,j,r.g[n][j],r.q[n][j]);if(r.h[n][j]>0)printf("V %d %d %.9f\n",n,j,r.h[n][j]);}
 for(int g=1;g<=Gm;g++)printf("%s %d %.9f\n",mode==0?"U1":"U2",g,r.U[g]);}
