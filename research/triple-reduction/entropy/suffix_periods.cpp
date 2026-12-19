// Compile using c++ -O3 -std=c++17 suffix_periods.cpp -o periods
// Track the rightmost 64 runs from their actual births. For each k,
// the rightmost k runs are autonomous. Length 3 means both flags are zero.
#include <cstdint>
#include <cstdio>
#include <cassert>
using U=uint64_t;
struct Row {U m,x;}; // m: run length equals digit. x: 11 or 2 (sends left).
Row step(Row a,U mask){
    U bit=a.x<<1;
    U two=a.m^bit, one=~(a.m|bit);
    U odd=0x5555555555555555ULL;
    return {mask & ((one&odd)|(two&~odd)),mask & ((two&odd)|(one&~odd))};
}
bool eq(Row a, Row b){return a.m==b.m && a.x==b.x;}
int main(){
 Row birth{1,0}; U time=0;
 puts("k birth period log2_period");
 for(int k=1;k<=64;k++){
    U top=U(1)<<(k-1),mask=top|(top-1);
    Row a=birth,b=birth;
    U p=1;int e=0;
    // Compare states at times p and 2p after birth, for powers of 2.
    // Equality certifies periodicity from that point forward.
    a=step(a,mask);b=step(a,mask);
    while(!eq(a,b)){
        a=b;
        p*=2;++e;
        for(U i=0;i<p;i++)b=step(b,mask);
    }
    // Test proper divisors to obtain the least eventual period.
    while(p>1){
        Row c=a;
        for(U i=0;i<p/2;i++)c=step(c,mask);
        if(!eq(c,a))break;
        p/=2;--e;
    }
    printf("%d %llu %llu %d\n",k,(unsigned long long)time,(unsigned long long)p,e);
    if(k==64)break;
    while(!(birth.x&top)){birth=step(birth,mask);++time;}
    birth=step(birth,mask);++time;
    if(k%2)birth.x|=top<<1; else birth.m|=top<<1;
 }
}
