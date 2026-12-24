// Links between pattern lengths for the ladder, worst case over all words. Estimates in floating point; see ../LADDER.md.
// ./ladder_links 0 G   counts given, digits random:  "C n j x y" = most that a difference in words of j counts adds to
//                      n new counts (x) and to n new digits (y), for words needed in full, j <= G
// ./ladder_links 1 G   digits given, counts random:  "V n m x"   = the same from words of m digits, m <= G+1
// Reads laws_table, written by  python3 ladder_close.py laws. G = 14 takes a minute, G = 16 ten. Written for this repository.
#include <bits/stdc++.h>
using namespace std;typedef double D;
int O;D L;int P;struct Law{vector<int>id;vector<D>s;vector<array<D,3>>c;vector<int>pos;}law[2];
const int M=9; // insertions tracked 0..M-1 (last = more)
int mode,Gmax;
D gCC[40][40],gVC[40][40],h[40][40]; // [n][j]
int main(int c,char**v){mode=atoi(v[1]);Gmax=atoi(v[2]);ifstream f("laws_table");f>>O>>L;P=1;for(int i=0;i<O;i++)P*=3;
 for(int k=0;k<2;k++){int m;f>>m;law[k].pos.assign(P,-1);for(int i=0;i<m;i++){int id;D s;array<D,3>q;f>>id>>s>>q[0]>>q[1]>>q[2];law[k].pos[id]=i;law[k].id.push_back(id);law[k].s.push_back(s);law[k].c.push_back(q);}}
 Law&R=law[mode==0?1:0];int S=R.id.size();
 // next-state table
 vector<array<int,3>>nx(S);for(int i=0;i<S;i++)for(int w=0;w<3;w++)nx[i][w]=R.pos[R.id[i]%(P/3)*3+w];
 // T[i][F][l] = P(i insertions in all gaps so far, F first gap inserted, l last gap inserted) ; keep vector over states x F x i, and record last flag at the leaf
 auto rec=[&](auto&&self,int G,const vector<D>&cur,int last)->void{ // cur[s*2*M+F*M+i], G gaps read
  if(G==Gmax)return;
  for(int a=0;a<3;a++){ if(mode==1&&a==last)continue;
   vector<D>t(S*2*M,0);D T[M][2][2]={};
   for(int s=0;s<S;s++){int lv=R.id[s]%3;for(int F=0;F<2;F++){const D*p=&cur[s*2*M+F*M];D any=0;for(int i=0;i<M;i++)any+=p[i];if(any==0)continue;
     for(int w=0;w<3;w++){D q=R.c[s][w];if(q==0)continue;int ns=nx[s][w];if(ns<0){fprintf(stderr,"state\n");exit(1);}
      bool in=mode==0?(lv!=a&&w!=a&&w!=lv):(w!=a&&w!=last);
      int nF=G==0?in:F;D*o=&t[ns*2*M+nF*M];
      for(int i=0;i<M;i++){int k=min(M-1,i+in);D x=p[i]*q;o[k]+=x;T[k][nF][in]+=x;}}}}
   int g=G+1;
   // marginal helpers
   auto all=[&](int i){return i<0||i>=M?0.:T[i][0][0]+T[i][0][1]+T[i][1][0]+T[i][1][1];};
   auto fi=[&](int i){return i<0||i>=M?0.:T[i][1][0]+T[i][1][1];};auto la=[&](int i){return i<0||i>=M?0.:T[i][0][1]+T[i][1][1];};auto bo=[&](int i){return i<0||i>=M?0.:T[i][1][1];};
   if(mode==0){ // word of j=g counts, digits v0..vj
     int j=g;
     if(j>=2)for(int n=max(1,j-1);n<=j-1+M-2;n++){ // i_in = all - first - last
       D x=0;for(int F=0;F<2;F++)for(int l=0;l<2;l++)for(int i=0;i<M;i++){int in_=i-F-l;if(in_<0)continue;D p=T[i][F][l];
          x+=p*((in_==n-j+1)+(in_==n-j)*(F+l)+(in_==n-j-1)*(F&&l));}
       gCC[n][j]=max(gCC[n][j],x/L);}
     for(int n=max(1,j-1);n<=j+M-2;n++){D x=all(n-j-1)+fi(n-j)+la(n-j)+(j>=2?bo(n-j+1):0);gVC[n][j]=max(gVC[n][j],x/L);}
   }else{ int m=g+1; for(int n=max(1,m-1);n<=m+M-2;n++){D x=all(n-m)+fi(n-m+1)+la(n-m+1)+(m>=3?bo(n-m+2):0);h[n][m]=max(h[n][m],x/L);} }
   self(self,G+1,t,a);
  }};
 if(mode==0){vector<D>c0(S*2*M,0);for(int s=0;s<S;s++)c0[s*2*M]=R.s[s];rec(rec,0,c0,-1);}
 else for(int a=0;a<3;a++){vector<D>c0(S*2*M,0);for(int s=0;s<S;s++)c0[s*2*M]=R.s[s];rec(rec,0,c0,a);}
 if(mode==0){for(int n=1;n<=Gmax+M;n++)for(int j=1;j<=Gmax;j++)if(gCC[n][j]||gVC[n][j])printf("C %d %d %.6f %.6f\n",n,j,gCC[n][j],gVC[n][j]);}
 else for(int n=1;n<=Gmax+M;n++)for(int m=1;m<=Gmax+1;m++)if(h[n][m])printf("V %d %d %.6f\n",n,m,h[n][m]);
}
