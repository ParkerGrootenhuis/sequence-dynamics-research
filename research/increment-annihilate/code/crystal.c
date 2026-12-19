// Longest stretch of S_n that matches the wrap-free crystal (any time-phase, any spatial shift). Usage: ./crystal P7.txt N
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CAP 100000
static char A[CAP],B[CAP];
int main(int c,char**v){FILE*f=fopen(v[1],"r");long long N=atoll(v[2]);char st[16][64];int ns=0;while(ns<16&&fscanf(f,"%63s",st[ns])==1)ns++;
 char*s=A,*t=B;int L=1;s[0]=1;int best=0;long long hist[64]={0};
 for(long long n=0;n<=N;n++){int mx=0;
  for(int i=0;i<L;i++)for(int q=0;q<ns;q++){int p=strlen(st[q]);for(int r=0;r<p;r++){int j=0;while(i+j<L&&s[i+j]==st[q][(r+j)%p]-'0')j++;if(j>mx)mx=j;}}
  hist[mx<63?mx:63]++; if(mx>best){best=mx;printf("n=%lld new longest crystal stretch %d\n",n,mx);fflush(stdout);}
  int tl=0;for(int i=0,j;i<L;i=j){for(j=i+1;j<L&&s[j]==s[i];j++);if(j-i>1)continue;if(s[i]==9){t[tl++]=1;t[tl++]=0;}else t[tl++]=s[i]+1;}
  char*x=s;s=t;t=x;L=tl;}
 printf("distribution of per-row longest stretch:");for(int k=0;k<64;k++)if(hist[k])printf(" %d:%lld",k,hist[k]);printf("\n");}
