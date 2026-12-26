// Third program for GROWTH_RATE.md. By ChatGPT, from its review of pull request 124, unchanged below this line.
// PR 124, independent exact word and integer checks for slip 1.
// g++ -O3 -std=c++17 check124.cpp -o check124 && ./check124
// Encoding: 4 * length + digit. E is generated from circular 132.
// Look for successful exit in addition to the printed counts.
#ifdef NDEBUG
#error This verifier requires assertions
#endif
#include <bits/stdc++.h>
using namespace std;
int S;
constexpr int r = 90;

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

using Set=unordered_set<string>;
using Vec=vector<int>;
Set extend(const Set& A,const Set& words) {
    int k=A.begin()->size();
    unordered_map<string,string> tail;
    for(auto& w:A) tail[w.substr(0,k-1)]+=w.back();
    Set B;
    for(auto& w:words) {
        auto p=tail.find(w.substr(w.size()-k+1));
        if(p!=tail.end()) for(char c:p->second) B.insert(w+c);
    }
    return B;
}
// Enumerate all length-(k+2) paths using the overlap graph on A.
Set outputs(const Set& A) {
    int k=A.begin()->size(); Set B;
    for(auto& w:extend(A,extend(A,A))) {
        string y=step(w,k);
        int count=step(w,1).size();
        assert((int)y.size()>=k+count-1);
        for(int j=0;j<count;j++) B.insert(y.substr(j,k));
    }
    return B;
}
// A hyperedge (three consecutive windows -> one output) is a witness.
// When one of the inputs disappears, discard each affected witness once.
Set late(){
    Set A{""};
    for(int k=1;k<=4;k++) {
        Set B;
        for(auto& w:A)for(char c=5;c<=15;c++)
            if(c%4 && (!w.size()||w.back()%4!=c%4)) B.insert(w+c);
        A.swap(B);
    }
    for(int k=4;k<=18;k++){
        if(k>4) A=extend(A,A);
        unordered_map<string,int> id;
        for(auto& w:A) id.emplace(w,id.size());
        vector<Vec> uses(A.size());
        Vec support(A.size()),target;
        for(auto& w:extend(A,extend(A,A))) {
            string y=step(w,k); int count=step(w,1).size();
            for(int j=0;j<count;j++){
                auto it=id.find(y.substr(j,k));
                if(it==id.end()) continue;
                for(int l=0;l<3;l++) uses[id.at(w.substr(l,k))].push_back(target.size());
                target.push_back(it->second);
                support[it->second]++;
            }
        }
        Vec q;
        for(int i=0;i<(int)support.size();i++) if(!support[i])q.push_back(i);
        for(size_t i=0;i<q.size();i++) for(int h:uses[q[i]])if(target[h]>=0){
            int a=target[h];target[h]=-1;
            if(!--support[a])q.push_back(a);
        }
        for(auto& [w,i]:id) if(!support[i]) A.erase(w);
        cerr<<k<<" "<<A.size()<<endl;
    }
    return A;
}
// Each child is a partially known word. Index only slices actually requested.
struct Links {
    vector<Vec> arcs;

    int groups=0;
    vector<Vec> buckets;
    Links(const vector<string>& states,const Set& normal,int n) {
        int N=states.at(0).size();
        map<pair<int,int>,unordered_map<string,int>> lookup;
        for(auto& w:states) {
            arcs.emplace_back();
            auto odd=[&](int j){return !normal.count(w.substr(j,n));};
            assert(odd(4));
            string y=step(w,N-2);
            for(int j=2;j<=4;j++) {
                int parent=j;
                while(!odd(parent)) parent++;
                if(parent!=4)continue;
                int lo=step(w,j).size(),hi=step(w,j+1).size();
                for(int q=lo;q<hi;q++) {
                    assert(q+n<=y.size());
                    if(normal.count(y.substr(q,n)))continue;
                    int l=max(0,4-q),h=min(N,4+(int)y.size()-q);
                    auto& m=lookup[{l,h}];
                    string key=y.substr(q-4+l,h-l);
                    if(!m.count(key)) m.emplace(key,groups++);
                    arcs.back().push_back(m.at(key));
                }
            }
        }
        buckets.resize(groups);
        for(auto& [lh,m]:lookup) {
            auto [l,h]=lh;
            for(int i=0;i<states.size();i++) {
                auto it=m.find(states[i].substr(l,h-l));
                if(it!=m.end()) buckets[it->second].push_back(i);
            }
        }
        for(auto& b:buckets)assert(!b.empty());
    }
    Vec apply(const Vec& x)const {
        Vec best(groups),z(arcs.size());
        for(int i=0;i<groups;i++) for(int j:buckets[i]) best[i]=max(best[i],x[j]);
        for(int i=0;i<z.size();i++) for(int j:arcs[i]) {
            assert(best[j]<=INT_MAX-z[i]); z[i]+=best[j];
        }
        return z;
    }
};
void verify(const Set& mainlist){
    auto A=[&](int n) {
        Set U;
        for(auto& w:mainlist) U.insert(w.substr(0,n));
        while(true){
            Set B=outputs(U);
            auto sz=U.size();U.insert(B.begin(),B.end());
            if(sz==U.size())return U;
        }
    };
    Set normal=A(12);
    {
        vector<string> states;
        for(auto& w:late())if(!normal.count(w.substr(4,12)))states.push_back(w);
        cout<<"normal "<<normal.size()<<" states "<<states.size()<<endl;
        Links graph(states,normal,12);
        Vec v(states.size(),1),base,b;
        for(int i=1;i<=220;i++){
            v=graph.apply(v);if(i==200)base=v;
        }
        // Try the smallest nonnegative integer b allowed by the 20-step check.
        for(int i=0;i<v.size();i++) b.push_back(max(0,(v[i]-base[i]+19)/20));
        for(int j=0;j<100;j++) {
            auto z=graph.apply(b);
            if(z==b||equal(b.begin(),b.end(),z.begin(),greater_equal<int>()))break;
            for(int i=0;i<b.size();i++) b[i]=max(b[i],z[i]);
        }
        auto z=graph.apply(b);
        for(int i=0;i<b.size();i++)assert(z[i]<=b[i] && v[i]<=base[i]+20*b[i]);
        cout<<"V200 max "<<*max_element(base.begin(),base.end())<<" b max "<<*max_element(b.begin(),b.end())<<endl;
    }
    for(int n:{14,18,24,35,50,70,90}) {
        int m=normal.begin()->size();Set a=A(n);
        // Enumerate the middle first and extend at both ends using the m graph.
        Set W=normal;
        for(int k=m;k<n;k++)W=extend(normal,W);
        for(auto& w:a) W.erase(w);
        for(int k=0;k<4;k++)W=extend(normal,W);
        Set rev,rr;
        for(auto& w:normal) rev.emplace(w.rbegin(),w.rend());
        for(auto& w:W) rr.emplace(w.rbegin(),w.rend());
        for(int k=0;k<4;k++)rr=extend(rev,rr);
        vector<string> states;
        for(auto& w:rr)states.emplace_back(w.rbegin(),w.rend());
        Links graph(states,a,n);
        Vec v(states.size(),1);
        int t=0;
        while(*max_element(v.begin(),v.end())>0) {
            assert(t<30);v=graph.apply(v);t++;
        }
        cout<<m<<" -> "<<n<<" normal "<<a.size()<<" states "<<states.size()<<" tau "<<t<<endl;
        normal.swap(a);
    }
    assert(normal==mainlist);
}
int main(){
    S=1;
    string w;
    for(char x:string("132"))w+=char(4+x-'0');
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
    cout<<S<<" "<<"132"<<" N "<<n<<" spare "<<spare<<" reachable "<<q.size()<<endl;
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
    // Produce a trial positive vector. All decisions below use integer comparisons.
    vector<double> u(n,1),v(n);
    for(int step=0;step<400;step++){
        for(int i=0;i<n;i++) {
            auto [a,b]=adj[i];
            v[i]=(u[a]+(b<0?0:u[b]))/1.212452262;
        }
        swap(u,v);
    }
    using I=__int128;
    vector<long long> weight(n);
    for(int i=0;i<n;i++){assert(u[i]>0&&u[i]<1000);weight[i]=llround(1.e15*u[i]);assert(weight[i]>0);}
    long long lo=LLONG_MAX,hi=0;
    for(int i=0;i<n;i++) {
        auto [a,b]=adj[i];
        I z=I(100000000000000LL)*(I(weight[a])+(b<0?0:weight[b]));
        lo=min(lo,(long long)(z/weight[i]));
        hi=max(hi,(long long)((z+weight[i]-1)/weight[i]));
    }
    cout<<"root bounds / 10^14: "<<lo<<" "<<hi<<endl;

    assert(spare>=2 && q.size()==size_t(n));
    Set U;
    for(auto& entry: edges) U.insert(entry.first);
    verify(U);
}
