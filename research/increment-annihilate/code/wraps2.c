// Classify wrap events: for each maximal stretch of erased runs between two survivors whose gap sum >= 10,
// record the digit pattern  left-survivor [erased stretch] right-survivor.  Usage: ./wraps N0 N1
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CAP 100000
static char A[CAP],B[CAP],keep[CAP];
typedef struct{char k[48];long long c;}E; static E tab[200000]; static int ne=0;
static void add(const char*k){for(int i=0;i<ne;i++)if(!strcmp(tab[i].k,k)){tab[i].c++;return;}if(ne<200000){strcpy(tab[ne].k,k);tab[ne].c=1;ne++;}}
int cmp(const void*a,const void*b){long long x=((E*)a)->c,y=((E*)b)->c;return x<y?1:x>y?-1:0;}
int main(int c,char**v){long long N0=atoll(v[1]),N1=atoll(v[2]);char*s=A,*t=B;int L=1;s[0]=1;long long tot=0; static long long dec[10], absd[50];
for(long long n=0;n<N1;n++){
 for(int i=0,j;i<L;i=j){for(j=i+1;j<L&&s[j]==s[i];j++);for(int q=i;q<j;q++)keep[q]=(j-i==1);}
 if(n>=N0){int prev=-1;for(int i=0;i<L;i++)if(keep[i]){if(prev>=0&&i-prev>1){int sum=0;for(int q=prev;q<i;q++)sum+=(s[q]-s[q+1]+10)%10;
   if(sum>=10){char k[48];int m=0;for(int q=prev;q<=i&&m<44;q++){if(q==prev+1)k[m++]='[';k[m++]='0'+s[q];if(q==i-1)k[m++]=']';}k[m]=0;add(k);tot+=sum/10; dec[(10*prev)/L]++; absd[prev/20<49?prev/20:49]++;}}prev=i;}}
 int tl=0;for(int i=0;i<L;i++){if(!keep[i])continue;if(s[i]==9){t[tl++]=1;t[tl++]=0;}else t[tl++]=s[i]+1;}
 char*x=s;s=t;t=x;L=tl;}
qsort(tab,ne,sizeof(E),cmp);printf("total wrap units %lld over %lld steps (%.6f/step); distinct patterns %d\n",tot,N1-N0,(double)tot/(N1-N0),ne);
printf("position deciles (fraction of length from left):");for(int d=0;d<10;d++)printf(" %lld",dec[d]);printf("\nabsolute distance from left end, bins of 20:");for(int d=0;d<25;d++)printf(" %lld",absd[d]);printf("\n");
for(int i=0;i<3&&i<ne;i++)printf("%8lld  %s\n",tab[i].c,tab[i].k);}
