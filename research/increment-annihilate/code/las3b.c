// Triple-reduction look-and-say: report L, R, twos, and check (2n-1)/5 <= R <= (n+5)/2.
#include <stdio.h>
#include <stdlib.h>
#define CAP 50000000
static char A[CAP],B[CAP];
int main(int c,char**v){long long N=atoll(v[1]);char*s=A,*t=B;int L=1;s[0]='1';long long bad=0,sumL=0,sumR=0,tw=0,on=0;
for(long long n=0;n<=N;n++){int R=0;for(int i=0;i<L;i++){if(i==0||s[i]!=s[i-1])R++; if(n>=1){if(s[i]=='2')tw++;else on++;}}
 if(R*5<2*n-1||2*R>n+5)bad++; sumL+=L;sumR+=R;
 if(n&&n%(N/5)==0)printf("n=%lld L/n=%.5f R/n=%.5f L/R=%.5f cumG=%.5f twoFrac=%.6f boundViolations=%lld\n",n,(double)L/n,(double)R/n,(double)L/R,(double)sumL/sumR,(double)tw/(tw+on),bad);
 if(n==N)break;int tl=0;for(int i=0,j;i<L;i=j){for(j=i+1;j<L&&s[j]==s[i];j++);int k=j-i;if(k==3)t[tl++]=s[i];else{t[tl++]='0'+k;t[tl++]=s[i];}}
 char*x=s;s=t;t=x;L=tl;}}
