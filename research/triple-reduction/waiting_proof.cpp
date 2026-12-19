// Build: c++ -std=c++17 -O3 -march=native waiting_proof.cpp -o waiting_proof
// Run: ./waiting_proof
// Finite certificates for the seed 1. These do not assume convergence.
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
using U = uint64_t;
void check(bool ok) { if (!ok) throw logic_error("Failed verification"); }

// Index runs from right to left starting at zero. Even indices carry digit 1.
// m marks runs whose length equals their digit; x marks runs whose count
// contributes a digit on their left (11 or 2). Triples have both bits clear.
// With z = x shifted to the next run, next length is 1 + m + z.
// A contribution beyond the leftmost run inserts a new length-one run.
string waiting() {
    const int N=2000000;
    vector<U> m(N/64+2), x(N/64+2), carry(N/64+2);
    m[0]=1;
    int r=1, last=-1;
    string w;
    for(int t=0;t<N;t++){
        bool grow=(x[(r-1)/64]>>((r-1)%64))&1;
        if(grow && r%2){
            if(last>=0){check(t-last>=3 && t-last<=5); w+=char('0'+t-last);}
            last=t;
        }
        r+=grow;
        int size=(r+63)/64;
        constexpr U ones=0x5555555555555555ULL;
        for(int i=1;i<size;i++) carry[i]=x[i-1]>>63;
        for(int i=0;i<size;i++){
            U z=(x[i]<<1)|carry[i], two=m[i]^z, one=~(m[i]|z);
            m[i]=(two&~ones)|(one&ones);
            x[i]=(two&ones)|(one&~ones);
        }
        // The inserted run has no existing base digit. Correct length 2 to 1.
        if(grow){
            U bit=U(1)<<((r-1)%64);
            m[size-1]^=bit; x[size-1]^=bit;
        }
        U mask=~U(0)>>((64-r%64)%64);
        m[size-1]&=mask; x[size-1]&=mask;
    }
    return w;
}

void substitution(const string& s, int end){
    // First three symbols are distinct. At 'end' all have appeared twice.
    check(s.substr(0,3)=="543" || s.substr(0,3)=="CBA");
    for(char c:s.substr(0,3)) check(s.find(c,s.find(c)+1)<size_t(end));
    // Hash collisions cannot lead to incorrect results: unordered_set
    // compares the strings for equality, not just their hashes.
    unordered_set<string> seen;
    for(size_t i=0;i+80<=s.size();i++) check(seen.insert(s.substr(i,80)).second);
    // Suppose a non-erasing substitution fixes the infinite word and the
    // three image lengths sum to at most N-80*end. After the first three
    // images, each symbol is encountered for a second time by 'end'.
    // In order of second occurrence, all intervening symbols have already
    // repeated, so their images have length <80 by induction. An image
    // of length >=80 would give two equal 80-character substrings.
    cout<<"Prefix size "<<s.size()<<", tested total image length through "
        <<s.size()-80*end<<"\n";
    vector<string> h(256);
    for(int a=1;a<80;a++) for(int b=1;b<80;b++) for(int c=1;c<80;c++){
        h[s[0]]=s.substr(0,a); h[s[1]]=s.substr(a,b); h[s[2]]=s.substr(a+b,c);
        size_t pos=0;
        for(int i=0;i<200;i++){
            const auto& v=h[s[i]];
            if(s.compare(pos,v.size(),v)!=0) break;
            pos+=v.size();
            if(i==199) check(a==1 && b==1 && c==1);
        }
    }
}
void witness(const string& b,int i,int j,int k,int standalone,int count){
    check(b.substr(i,k)==b.substr(j,k));
    int n=0, c=0;
    for(;i<j;i++){n+=1+(b[i]=='A'); c+=b[i]=='C';}
    check(n==count && c==standalone);
    cout<<"Matched context "<<k<<", interval ratio "<<c<<"/"<<n<<"\n";
}
int main(){
    string w=waiting(), b;
    check(w.size()==468509 && w.back()=='5');
    for(size_t i=0;i<w.size();++i){
        if(w[i]=='3'){check(w.at(++i)=='5'); b+='A';}
        else b+=(w[i]=='4'?'B':'C');
    }
    check(b.size()==329741);
    substitution(w,18); substitution(b,12);
    witness(b,78143,192648,37,43589,162933);
    witness(b,29394,66384,36,14225,52420);
    check(43589LL*52420!=14225LL*162933 && 43589*26!=162933*7);
    cout<<"Certificates verified.\n";
}
