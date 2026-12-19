// For the infinite periodic configuration P (given as its 7 time-states, one cyclic block per line in targets file),
// find the largest width w such that every width-w window of every time-state occurs somewhere in S_n, n<=N.
// Usage: ./scanw targets.txt N wmax
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define CAP 100000
static char A[CAP],B[CAP];
int main(int c,char**v){FILE*f=fopen(v[1],"r");long long N=atoll(v[2]);int wmax=atoi(v[3]);
 char st[64][128];int ns=0;while(ns<64&&fscanf(f,"%127s",st[ns])==1)ns++;
 // targets per width
 int nt[40]={0};uint64_t tk[40][4096];int found[40][4096];memset(found,0,sizeof found);
 for(int w=6;w<=wmax;w++)for(int s=0;s<ns;s++){int p=strlen(st[s]);for(int r=0;r<p;r++){uint64_t k=1;for(int j=0;j<w;j++)k=k*11+(st[s][(r+j)%p]-'0'+1);
   int dup=0;for(int q=0;q<nt[w];q++)if(tk[w][q]==k)dup=1;if(!dup)tk[w][nt[w]++]=k;}}
 char*s=A,*t=B;int L=1;s[0]=1;
 for(long long n=0;n<=N;n++){
  for(int w=6;w<=wmax;w++){for(int i=0;i+w<=L;i++){uint64_t k=1;for(int j=0;j<w;j++)k=k*11+s[i+j]+1;for(int q=0;q<nt[w];q++)if(!found[w][q]&&tk[w][q]==k)found[w][q]=1;}}
  int tl=0;for(int i=0,j;i<L;i=j){for(j=i+1;j<L&&s[j]==s[i];j++);if(j-i>1)continue;if(s[i]==9){t[tl++]=1;t[tl++]=0;}else t[tl++]=s[i]+1;}
  char*x=s;s=t;t=x;L=tl;}
 for(int w=6;w<=wmax;w++){int fc=0;for(int q=0;q<nt[w];q++)fc+=found[w][q];printf("width %d: %d of %d windows of P occur in rows <= %lld\n",w,fc,nt[w],N);}}
