// By ChatGPT, from its review of pull request 120, unchanged below this line.
// g++ -O3 -std=c++17 frozen_rows.cpp -o frozen_rows
// for s in 1 2 3 4 5 6; do ./frozen_rows "$s" || exit 1; done
// Independent test of the two bi-infinite row implications in PR 120.
// Read RIGHT TO LEFT. Both digits and counts use 0,1,2 for 1,2,3.
// A vertex knows the digit immediately to the right of the position to read.
// An edge carries the original run (v,k), latest output count y, and whether
// the FIRST step changes this run or inserts after it. No DFA minimization.
#ifdef NDEBUG
#error Assertions must be enabled
#endif
#include <bits/stdc++.h>
using namespace std;
int K,P; // K=S+1, P=3^K. Low ternary digit is the nearest count.
struct Edge { int a,b,v,k,y; bool changed; };
struct Graph {
    vector<int> digit;
    vector<Edge> edges;
    int add(int d) { digit.push_back(d); return digit.size()-1; }

    // Delete sources and sinks iteratively. Every surviving edge extends
    // infinitely both ways, including bridges between different cycles.
    int trim() {
        int n=digit.size();
        vector<vector<int>> in(n),out(n);
        for(auto e:edges) { in[e.b].push_back(e.a); out[e.a].push_back(e.b); }
        vector<int> x(n),y(n),id(n,-1),q;
        for(int i=0;i<n;i++) {
            x[i]=in[i].size(); y[i]=out[i].size();
            if(!x[i]||!y[i]) q.push_back(i);
        }
        for(size_t i=0;i<q.size();i++) {
            int a=q[i];
            for(int b:in[a]) if(!--y[b] && x[b]) q.push_back(b);
            for(int b:out[a]) if(!--x[b] && y[b]) q.push_back(b);
        }
        vector<int> D;
        for(int i=0;i<n;i++) if(x[i]&&y[i]) { id[i]=D.size(); D.push_back(digit[i]); }
        int m=0,bad=0;
        for(auto e:edges) if(id[e.a]>=0&&id[e.b]>=0) {
            e.a=id[e.a]; e.b=id[e.b]; edges[m++]=e; bad+=e.changed;
        }
        edges.resize(m); digit.swap(D);
        cout<<"states "<<digit.size()<<" edges "<<m<<" changed "<<bad<<endl;
        return bad;
    }
};

Graph first(bool frozen) {
    Graph g;
    for(int x=0;x<3;x++) for(int buf=0;buf<P;buf++) {
        int a=g.add(x),c=buf/(P/9)%3,d=buf/(P/3);
        for(int v=0;v<3;v++) if(v!=x && (d==x||d==v))
            for(int k=0;k<3;k++) {
                int y=(c==v)+(d==v);
                if(!frozen||y==k) g.edges.push_back({a,v*P+buf*3%P+k,v,k,y,y!=k});
            }
    }
    return g;
}

// For every old vertex obtain all K-count histories on incoming paths.
// The history shifts by one on each edge. On any bi-infinite path this
// forces the history to be precisely its previous K emitted counts.
// Since no insertion is allowed, the adjacent digits stay unchanged.
Graph lift(const Graph& g) {
    Graph h;
    int n=g.digit.size();
    vector<vector<int>> hist(n);
    for(auto& a:hist) a.push_back(0);
    for(int i=0;i<K;i++) {
        vector<vector<int>> t(n);
        for(auto e:g.edges) for(int x:hist[e.a]) t[e.b].push_back(x*3+e.y);
        for(auto& a:t) { sort(a.begin(),a.end()); a.erase(unique(a.begin(),a.end()),a.end()); }
        hist.swap(t);
    }
    vector<int> base(n);
    for(int i=0;i<n;i++) {
        base[i]=h.digit.size();
        for(size_t j=0;j<hist[i].size();j++) h.add(g.digit[i]);
    }
    for(auto e:g.edges) {
        int a=base[e.a];
        for(int x:hist[e.a]) {
            int d=x/(P/3),c=x/(P/9)%3;
            if(d==e.v||d==g.digit[e.a]) {
                int z=x*3%P+e.y;
                auto& L=hist[e.b];
                auto it=lower_bound(L.begin(),L.end(),z);
                assert(it!=L.end()&&*it==z);
                h.edges.push_back({a,base[e.b]+int(it-L.begin()),e.v,e.k,
                                   (c==e.v)+(d==e.v),e.changed});
            }
            a++;
        }
    }
    return h;
}

// Allow insertions, matching the whole output against the frozen graph.
// At an input boundary the next digit equals the first digit of the next
// output block. In reverse reading order consume the insertion first.
Graph preimage(const Graph& f) {
    Graph pre;
    vector<array<int,9>> go(f.digit.size());
    for(auto& a:go) a.fill(-1);
    for(auto e:f.edges) { assert(go[e.a][3*e.v+e.k]<0); go[e.a][3*e.v+e.k]=e.b; }
    for(int i=0;i<int(f.digit.size());i++) for(int x=0;x<P;x++) {
        int a=pre.add(f.digit[i]),c=x/(P/9)%3,d=x/(P/3);
        for(int v=0;v<3;v++) if(v!=f.digit[i]) {
            int j=i;
            bool ins=d!=v&&d!=f.digit[i];
            if(ins) j=go[j][3*d];
            if(j<0) continue;
            int y=(c==v)+(d==v);
            j=go[j][3*v+y];
            if(j<0) continue;
            for(int k=0;k<3;k++)
                pre.edges.push_back({a,j*P+x*3%P+k,v,k,y,ins||k!=y});
        }
    }
    return pre;
}
int main(int argc,char** argv) {
    if(argc!=2||string(argv[1]).size()!=1||argv[1][0]<'1'||argv[1][0]>'6') return 2;
    K=atoi(argv[1])+1; P=1;
    for(int i=0;i<K;i++) P*=3;
    cout<<"S="<<K-1<<endl;
    auto g=first(false);
    for(int j=1;j<=5;j++) {
        if(j>1) g=lift(g);
        cout<<"quiet "<<j<<" ";
        int bad=g.trim();
        assert(!g.edges.empty());
        if(j==4) assert(bad>0);
        if(j==5) assert(bad==0);
    }
    auto f=first(true);
    cout<<"fixed "; int a=f.trim();
    assert(!f.edges.empty() && a==0);
    auto pre=preimage(f);
    cout<<"preimage "; int b=pre.trim();
    assert(!pre.edges.empty() && b==0);
}
