// By ChatGPT, from issue 119, unchanged below this line.
// g++ -O3 -std=c++17 core.cpp -o core
// for s in 0 1 2; do for seed in 132 1232; do ./core $s 100 $seed; done; done
// Each run is one byte, 4 * length + digit. All keys use full string equality.
#ifdef NDEBUG
#error This verifier requires assertions
#endif
#include <bits/stdc++.h>
using namespace std;
int S;
constexpr int r = 100;

// Emit the blocks owned by the first n positions. Only whole circles wrap.
string step(const string& w, int n) {
    string y;
    int z = w.size();
    for (int i = 0; i < n; ++i) {
        int v = w[i]%4, x = w[(i+1)%z]%4;
        int c = w[(i+S)%z]/4, d = w[(i+S+1)%z]/4;
        y += char(4*(1+(v==c)+(v==d))+v);
        if (d!=v && d!=x) y += char(4+d);
    }
    return y;
}

int main(int argc, char** argv) {
    if (argc!=4 || !set<string>{"0","1","2"}.count(argv[1]) ||
        string(argv[2])!="100" || !set<string>{"132","1232"}.count(argv[3])) {
        cerr << "Usage: ./core {0|1|2} 100 {132|1232}\n";
        return 2;
    }
    S = atoi(argv[1]);
    string w;
    for (char x : string(argv[3])) w += char(4+x-'0');
    while (w.size()<100000) w = step(w,w.size());
    string z = w+w.substr(0,r);
    unordered_map<string,int> edges;
    vector<const string*> queue; // rehash preserves pointers to elements
    auto add = [&](const string& t) {
        auto p = edges.emplace(t,queue.size());
        if (p.second) queue.push_back(&p.first->first);
        return p.first->second;
    };
    for (size_t i=0; i<w.size(); ++i) add(z.substr(i,r));

    // Each input position owns one or two output starts. Both r-windows
    // must be determined by the input r-window alone, without wrapping.
    vector<array<int,2>> adj;
    int spare = INT_MAX;
    for (size_t i=0; i<queue.size(); ++i) {
        auto& t = *queue[i];
        auto y = step(t,r-S-1);
        int d = t[S+1]/4;
        int extra = d!=t[0]%4 && d!=t[1]%4;
        spare = min(spare,int(y.size())-r-extra);
        if (spare<0) { cerr << "Insufficient context\n"; return 1; }
        int a=add(y.substr(0,r));int b=extra?add(y.substr(1,r)):-1;adj.push_back({a,b});
    }

    // Every vertex is reached from a candidate root. The vertices reaching
    // that root constitute its strongly connected component.
    int n=queue.size();
    string other;
    for (char x:string(string(argv[3])=="132"?"1232":"132")) other+=char(4+x-'0');
    while(other.size()<100000) other=step(other,other.size());
    string zz=other+other.substr(0,r);
    for(size_t i=0;i<other.size();i++) assert(edges.count(zz.substr(i,r)));
    edges.clear(); queue.clear();

    int root=0;
    vector<char> seen(n);
    vector<int> st;
    for(int i=0;i<n;i++) if(!seen[i]){
        root=i;st.push_back(i);seen[i]=1;
        while(!st.empty()){
            int u=st.back();st.pop_back();
            for(int v:adj[u]) if(v>=0 && !seen[v]){seen[v]=1;st.push_back(v);}
        }
    }
    vector<int> depth(n,-1),q{root},first(n,-1),next(2*n,-1);
    depth[root]=0;
    for(size_t i=0;i<q.size();i++){
        int u=q[i];
        for(int k=0;k<2;k++){
            int v=adj[u][k];
            if(v<0) continue;
            if(depth[v]<0){depth[v]=depth[u]+1;q.push_back(v);}
            next[2*u+k]=first[v];first[v]=2*u+k;
        }
    }
    cout<<S<<" "<<argv[3]<<" N "<<n<<" spare "<<spare<<" reachable "<<q.size()<<endl;
    assert(q.size()==size_t(n));
    vector<int> back(n,-1);
    back[root]=0;q.resize(1);
    for(size_t i=0;i<q.size();i++){
        int u=q[i];
        for(int e=first[u];e>=0;e=next[e]){
            int v=e/2;
            if(back[v]<0){back[v]=back[u]+1;q.push_back(v);}
        }
    }
    int period=0,internal=0;
    for(int u:q) for(int v:adj[u]) if(v>=0 && back[v]>=0) {
        period=gcd(period,depth[u]+1-depth[v]);internal++;
    }
    cout<<"core "<<q.size()<<" period "<<period<<" excess "<<internal-int(q.size())<<endl;
    assert(period==1 && internal>int(q.size()));
    // A fixed point of the vector of outside lengths proves boundedness.
    // All words are non-erasing. Equality for consecutive iterates suffices.
    vector<int> outside;
    for(int i=0;i<n;i++) if(back[i]<0) outside.push_back(i);
    vector<int> len(n,1),tmp(n,1);
    for(int t=1;t<=1000;t++){
        bool changed=false;int mx=0;
        for(int u:outside){
            int L=0;
            for(int v:adj[u])if(v>=0){assert(back[v]<0);L+=len[v];}
            assert(L>=len[u] && L<1000000);
            tmp[u]=L;mx=max(mx,L);
            if(L!=len[u])changed=true;
        }
        if(!changed){cout<<"outside "<<outside.size()<<" stable at "<<t-1<<" max "<<mx<<endl;return 0;}
        swap(tmp,len);
    }
    return 1;
}
