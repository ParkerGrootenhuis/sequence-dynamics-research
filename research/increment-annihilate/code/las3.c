// Look-and-say with "run of exactly 3 -> single digit". Usage: ./las3 N  (prints n L every N/40, runs-length stats)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CAP 50000000
static char A[CAP],B[CAP];
int main(int c,char**v){long long N=atoll(v[1]);char*s=A,*t=B;int L=1;s[0]='1';long long rh[10]={0};int maxd='1';
for(long long n=0;n<N;n++){int tl=0;for(int i=0,j;i<L;i=j){for(j=i+1;j<L&&s[j]==s[i];j++);int k=j-i;if(n>N/2)rh[k<9?k:9]++;
 if(k==3)t[tl++]=s[i];else{ if(k>9){printf("run>9\n");return 0;} t[tl++]='0'+k;t[tl++]=s[i];}
 if(tl>CAP-30){printf("overflow n=%lld\n",n);return 0;}}
 char*x=s;s=t;t=x;L=tl;for(int i=0;i<L;i++)if(s[i]>maxd)maxd=s[i];
 if((n+1)%(N/40)==0)printf("%lld %d\n",n+1,L);}
printf("max digit %c; run lengths in 2nd half:",maxd);for(int k=1;k<10;k++)printf(" %d:%lld",k,rh[k]);printf("\n");}
