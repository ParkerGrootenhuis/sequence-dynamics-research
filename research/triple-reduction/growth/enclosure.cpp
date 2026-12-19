// g++ -O3 -std=c++17 enclosure.cpp -o enclosure
// Exact forward closure of three sets of 20-run words. A ternary
// digit is the length minus one. Orientations 0,1 start with 1,2.
#include <iostream>
#include <deque>
#include <unordered_map>
#include <stdexcept>
#include <string>
#include <vector>
#include <cstdint>
using namespace std;
using U=uint64_t;
void check(bool v){if(!v) throw logic_error("certificate failed");}
int main(){
    constexpr int k=20;
    U N=1; for(int i=0;i<k;i++)N*=3;
    vector<int> row{1}, next;
    while(row.size()<k){
        int d=(row.size()+1)%2;
        next.clear();
        if(row.front()==2-d)next.push_back(1);
        for(size_t j=0;j<row.size();j++,d^=1){
            next.push_back(1+(row[j]==1+d)+(j+1<row.size()&&row[j+1]==1+d));
        }
        row.swap(next);
    }
    U root=0;
    for(int x:row)root=3*root+x-1;
    root+=N*((k+1)%2);
    unordered_map<U,unsigned char> flags;
    flags.reserve(6500000);
    deque<U> pending;
    constexpr int present=1, prefix=2, suffix=4;
    auto add=[&](U w,int f){
        auto &old=flags[w]; f|=present;
        if((f&old)!=f){old|=f; pending.push_back(w);}
    };
    auto step=[&](U w,int incoming){
        int d=w/N;
        U r=w%N,out=N*d,base=1;
        for(int j=k-1;j>=0;j--){
            int a=r%3, b=(d+j)%2;
            out+=base*((a==b)+incoming);
            incoming=(a==1-b);
            r/=3;base*=3;
        }
        return out;
    };
    auto creates=[&](U w){return (w%N)/(N/3)==1-w/N;};
    auto transmit=[&](U w,int f,int incoming){
        add(step(w,incoming),(f&prefix)&&!creates(w)?prefix:0);
    };
    add(root,prefix|suffix);
    while(!pending.empty()){
        U w=pending.front();pending.pop_front();
        const int d=w/N,f=flags.at(w);
        if(f&suffix){
            add(step(w,0),suffix);
            transmit(w,f,0);
        }
        if((f&prefix)&&creates(w)){
            // The new run has length 1. Drop the last updated run.
            add((1-d)*N+(step(w,0)%N)/3,prefix);
        }
        for(int a=0;a<3;a++){
            // A compatible neighbour may have been added before or after w.
            U right=(1-d)*N+3*(w%(N/3))+a;
            if(flags.count(right))transmit(w,f,a==(d+k-1)%2);
            U left=(1-d)*N+a*(N/3)+(w%N)/3;
            auto it=flags.find(left);
            if(it!=flags.end())transmit(left,it->second,w%3==(k-d)%2);
        }
    }
    cout<<"Width-20 enclosure: "<<flags.size()<<" windows\n";
    check(flags.size()==6285708);
    const string old="112223221312232213121232131212212312122122221221222322";
    const string improved="1122232211222322131223221312232213121232131212321312122123121221231212212222122122221221222322";
    const string lower="3122122311";
    auto phase=[&](const string& p,int start){
        U n=0;
        for(int i=0;i<k;i++)n=3*n+p[(start+i)%p.size()]-'1';
        return n+N*(start%2);
    };
    U forbidden=phase(old,45);
    check((old+old).substr(45,k)=="22122232211222322131");
    check(!flags.count(forbidden));
    for(auto p:{old, improved, lower,string("11222322112223221122232213122322131223221312232213121232131212321312123213121221231212212312122123121221222212212222122122221221222322"),string("112223221122232211222322112223221312232213122322131223221312232213121232131212321312123213121232131212212312122123121221231212212312122122221221222212212222122122221221222322")}){
        int missing=0;
        for(int i=0;i<p.size();i++)missing+=!flags.count(phase(p,i));
        cout<<"Period "<<p.size()<<": "<<missing<<" missing phases\n";
        check(missing==(p==old?12:0));
    }
}
