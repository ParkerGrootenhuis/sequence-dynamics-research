// Words for sftmix: left words (first LL symbols of ^S_n$, or the whole word if shorter) and interior
// length-l windows of ^S_n$ not containing '^', for n = 0..N.  Usage: ./mixblocks LL l N
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define CAP 100000
#define HS (1u<<25)
static char A[CAP],B[CAP],W[CAP]; static uint64_t *tab; static unsigned char *used;
static int add(uint64_t k){uint64_t h=k*0x9E3779B97F4A7C15ULL;unsigned i=(unsigned)(h>>39)&(HS-1);while(used[i]){if(tab[i]==k)return 0;i=(i+1)&(HS-1);}used[i]=1;tab[i]=k;return 1;}
static void out(const char*w,int n){uint64_t k=1469598103934665603ULL^n;for(int i=0;i<n;i++)k=(k^(uint64_t)(w[i]+1))*1099511628211ULL;if(!add(k))return;for(int i=0;i<n;i++)putchar(w[i]<10?'0'+w[i]:(w[i]==10?'^':'$'));putchar('\n');}
int main(int c,char**v){int LL=atoi(v[1]),l=atoi(v[2]);long long N=atoll(v[3]);tab=malloc(8ull*HS);used=calloc(HS,1);
 char*s=A,*t=B;int L=1;s[0]=1;
 for(long long n=0;n<=N;n++){int m=0;W[m++]=10;for(int i=0;i<L;i++)W[m++]=s[i];W[m++]=11;
  if(m<=LL)out(W,m);else out(W,LL);
  for(int i=1;i+l<=m;i++)out(W+i,l);
  int tl=0;for(int i=0,j;i<L;i=j){for(j=i+1;j<L&&s[j]==s[i];j++);if(j-i>1)continue;if(s[i]==9){t[tl++]=1;t[tl++]=0;}else t[tl++]=s[i]+1;}
  char*x=s;s=t;t=x;L=tl;}}
