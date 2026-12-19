// c++ -std=c++17 -O3 -march=native ratio.cpp -o ratio
// Bit 0 is the last run. m marks length = digit. x marks 11 and 2.
// The remaining runs are triples. Every row ends in digit 1.
#include <cstdint>
#include <cassert>
#include <cstdio>
using U=uint64_t;
alignas(64) U m[65000],x[65000],carry[65000];
int main(){
 constexpr U odd=0x5555555555555555ULL;
 int r=1,prev=1; m[0]=1;
 long long ones=0,twos=0,check=0;
 puts("end_step,ones_in_block,twos_in_block,twos_fraction,excess");
 for(int n=1;n<=4000000;n++){
    int l=(r+63)/64, head=(r-1)/64;
    int grows=x[head]>>((r-1)%64);
    int ordinary=0,doubles=0;
    for(int j=0;j<l;j++){
      ordinary+=__builtin_popcountll(m[j]|x[j]);
      doubles+=__builtin_popcountll((m[j]&~odd)|(x[j]&odd));
    }
    int len=r+ordinary, d=r/2+doubles;
    assert(2*len+prev==d+9*(r/2)+5*(r%2));
    check+=31LL*r-182LL*(r-ordinary)-74LL*(len-prev)-37LL*(r%2);
    ones+=len-d;twos+=d;prev=len;
    if(n==1000||n==10000||n==100000||n%500000==0){
      assert(check==2*(17*twos-20*ones));
      printf("%d,%lld,%lld,%.12f,%lld\n", n,ones,twos,double(twos)/(ones+twos),17*twos-20*ones);
      fflush(stdout);ones=twos=check=0;
    }
    r+=grows;l=(r+63)/64;
    for(int j=1;j<l;j++)carry[j]=x[j-1]>>63;
    for(int j=0;j<l;j++){
      U a=m[j], z=(x[j]<<1)|carry[j];
      U one=~(a|z),two=a^z;
      m[j]=(one&odd)|(two&~odd);x[j]=(two&odd)|(one&~odd);
    }
    if(grows){m[l-1]^=1ULL<<((r-1)%64);x[l-1]^=1ULL<<((r-1)%64);}
    U mask=~0ULL>>((-r)&63);m[l-1]&=mask;x[l-1]&=mask;
 }
}
