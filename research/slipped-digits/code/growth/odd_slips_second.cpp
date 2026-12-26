// Second program for the growth rates of slips 1 and 2 (GROWTH_RATE.md): ChatGPT's odd_third.cpp, changed by Claude to work for any slip S.
// Words are compared in full, all counts are whole numbers. The jobs are separate, so that they can run side by side.
//     g++ -O3 -std=c++17 -o second odd_slips_second.cpp
//     ./second S core;  ./second S late K n L;  ./second S stage m n L R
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
// Enumerate all length-(k+S+1) paths using the overlap graph on A.
Set outputs(const Set& A) {
    int k=A.begin()->size(); Set B;
    Set W=A; for(int i=0;i<=S;i++) W=extend(A,W);
    for(auto& w:W) {
        string y=step(w,k);
        int count=step(w,1).size();
        assert((int)y.size()>=k+count-1);
        for(int j=0;j<count;j++) B.insert(y.substr(j,k));
    }
    return B;
}
// A hyperedge (S+2 consecutive windows -> one output) is a witness.
// When one of the inputs disappears, discard each affected witness once.
Set late(int K){
    Set A{""};
    for(int k=1;k<=4;k++) {
        Set B;
        for(auto& w:A)for(char c=5;c<=15;c++)
            if(c%4 && (!w.size()||w.back()%4!=c%4)) B.insert(w+c);
        A.swap(B);
    }
    for(int k=4;k<=K;k++){
        if(k>4) A=extend(A,A);
        unordered_map<string,int> id;
        for(auto& w:A) id.emplace(w,id.size());
        vector<Vec> uses(A.size());
        Vec support(A.size()),target;
        Set W=A; for(int i=0;i<=S;i++) W=extend(A,W);
        for(auto& w:W) {
            string y=step(w,k); int count=step(w,1).size();
            for(int j=0;j<count;j++){
                auto it=id.find(y.substr(j,k));
                if(it==id.end()) continue;
                for(int l=0;l<S+2;l++) uses[id.at(w.substr(l,k))].push_back(target.size());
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
    Links(const vector<string>& states,const Set& normal,int n,int L) {
        int N=states.at(0).size();
        map<pair<int,int>,unordered_map<string,int>> lookup;
        for(auto& w:states) {
            arcs.emplace_back();
            auto odd=[&](int j){return !normal.count(w.substr(j,n));};
            assert(odd(L) && L>=S+1 && N>=L+n+S+1);
            string y=step(w,N-S-1);
            for(int j=L-S-1;j<=L;j++) {
                int parent=j;
                while(!odd(parent)) parent++;
                if(parent!=L)continue;
                int lo=step(w,j).size(),hi=step(w,j+1).size();
                for(int q=lo;q<hi;q++) {
                    assert(q+n<=y.size());
                    if(normal.count(y.substr(q,n)))continue;
                    int l=max(0,L-q),h=min(N,L+(int)y.size()-q);
                    auto& m=lookup[{l,h}];
                    string key=y.substr(q-L+l,h-l);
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
Set closed(const vector<const string*>& mainlist, int n) {
    Set U;
    for (auto p : mainlist) U.insert(p->substr(0, n));
    while (true) { Set B = outputs(U); auto sz = U.size(); U.insert(B.begin(), B.end()); if (sz == U.size()) return U; }
}
int main(int argc, char** argv) {
    assert(argc > 2); S = atoi(argv[1]); string job = argv[2]; auto I = [&](int i) { assert(i < argc); return atoi(argv[i]); };
    string w; for (char x : string("132")) w += char(4 + x - '0');
    while (w.size() < 100000) w = step(w, w.size());
    string z = w + w.substr(0, r);
    unordered_map<string, int> edges; vector<const string*> queue;
    auto add = [&](const string& t) { auto p = edges.emplace(t, queue.size()); if (p.second) queue.push_back(&p.first->first); return p.first->second; };
    for (size_t i = 0; i < w.size(); ++i) add(z.substr(i, r));
    vector<array<int, 2>> adj; int spare = INT_MAX;
    for (size_t i = 0; i < queue.size(); ++i) {
        auto& t = *queue[i]; auto y = step(t, r - S - 1); int d = t[S + 1] / 4; int extra = d != t[0] % 4 && d != t[1] % 4;
        spare = min(spare, int(y.size()) - r - extra); assert(spare >= 0);
        int a = add(y.substr(0, r)), b = extra ? add(y.substr(1, r)) : -1; adj.push_back({a, b});
    }
    int n = queue.size();
    if (job == "core") {
        // The core: what is reached from x and reaches x, for an x far along from the first stretch. Everything must reach it or stay bounded.
        vector<Vec> back(n); for (int i = 0; i < n; i++) for (int y : adj[i]) if (y >= 0) back[y].push_back(i);
        int root = -1; vector<char> F, B; auto walk = [&](int s, bool fwd) { vector<char> seen(n, 0); Vec q{s}; seen[s] = 1; for (size_t i = 0; i < q.size(); i++) { auto go = [&](int y) { if (y >= 0 && !seen[y]) seen[y] = 1, q.push_back(y); }; if (fwd) for (int y : adj[q[i]]) go(y); else for (int y : back[q[i]]) go(y); } return seen; };
        for (int s = 0; s < n && root < 0; s++) { F = walk(s, true); B = walk(s, false); long c = 0; for (int i = 0; i < n; i++) c += F[i] && B[i]; if (2 * c > n) root = s; } assert(root >= 0);
        vector<char> core(n); long size = 0, reached = 0; for (int i = 0; i < n; i++) core[i] = F[i] && B[i], size += core[i], reached += F[i];
        Vec depth(n, -1), q{root}; depth[root] = 0; for (size_t i = 0; i < q.size(); i++) for (int y : adj[q[i]]) if (y >= 0 && core[y] && depth[y] < 0) depth[y] = depth[q[i]] + 1, q.push_back(y);
        int period = 0; for (int i = 0; i < n; i++) if (core[i]) for (int y : adj[i]) if (y >= 0 && core[y]) period = gcd(period, depth[i] + 1 - depth[y]); assert(period == 1);
        // Outside the core: x_t(i) = number of descendants after t steps of i along stretches outside the core. x_200 = x_(200+p) makes it bounded for ever.
        Vec x(n, 1), old; int p = 0, top = 0; auto next = [&](const Vec& a) { Vec c(n, 0); for (int i = 0; i < n; i++) if (!core[i]) for (int y : adj[i]) if (y >= 0 && !core[y]) c[i] += a[y]; return c; }; for (int i = 0; i < n; i++) x[i] = !core[i];
        for (int t = 0; t < 200; t++) x = next(x), top = max(top, *max_element(x.begin(), x.end())); old = x; do { x = next(x); p++; assert(p < 5000); } while (x != old);
        cout << "S=" << S << " main list " << n << " spare " << spare << " core " << size << " period " << period << " outside " << n - size << ", of them made by the core or later " << reached - size << ", at most " << top << " descendants outside; their number, not the stretches, repeats after " << p << endl;
        vector<double> u(n, 0), v(n, 0); for (int i = 0; i < n; i++) u[i] = core[i]; for (int t = 0; t < (S == 1 ? 400 : 1200); t++) { double s = 0; for (int i = 0; i < n; i++) if (core[i]) { v[i] = 0; for (int y : adj[i]) if (y >= 0 && core[y]) v[i] += u[y]; s += v[i]; } for (auto& a : v) a *= size / s; swap(u, v); }
        using W = __int128; vector<W> weight(n, 0); double small = 1e9, large = 0; for (int i = 0; i < n; i++) if (core[i]) small = min(small, u[i]), large = max(large, u[i]); for (int i = 0; i < n; i++) if (core[i]) { weight[i] = W(u[i] / large * 1e23); assert(weight[i] > 0); } long long lo = LLONG_MAX, hi = 0;
        for (int i = 0; i < n; i++) if (core[i]) { W a = 0; for (int y : adj[i]) if (y >= 0 && core[y]) a += weight[y]; a *= 100000000000000LL; lo = min(lo, (long long)(a / weight[i])); hi = max(hi, (long long)((a + weight[i] - 1) / weight[i])); }
        cout << "S=" << S << " rate between " << lo << " and " << hi << " / 10^14" << endl; cerr << "weights from " << small << " to " << large << endl; return 0;
    }
    if (job == "late") {
        int K = I(3), m = I(4), L = I(5); Set normal = closed(queue, m); edges.clear(); queue.clear(); vector<string> states; auto U = late(K); for (auto& s : U) if (!normal.count(s.substr(L, m))) states.push_back(s); size_t last = U.size(); U.clear();
        Links graph(states, normal, m, L); Vec v(states.size(), 1), base, b; for (int i = 1; i <= 220; i++) { v = graph.apply(v); if (i == 200) base = v; }
        for (size_t i = 0; i < v.size(); i++) b.push_back(max(0, (v[i] - base[i] + 19) / 20)); bool good = false; for (int j = 0; j < 100 && !good; j++) { auto y = graph.apply(b); good = true; for (size_t i = 0; i < b.size(); i++) if (y[i] > b[i]) b[i] = y[i], good = false; } assert(good);
        auto y = graph.apply(b); for (size_t i = 0; i < b.size(); i++) assert(y[i] <= b[i] && v[i] <= base[i] + 20 * b[i]);
        cout << "S=" << S << " late " << K << " " << m << " " << L << ": last " << last << " normal " << normal.size() << " states " << states.size() << " V200 max " << *max_element(base.begin(), base.end()) << " b max " << *max_element(b.begin(), b.end()) << endl; return 0;
    }
    assert(job == "stage"); int m = I(3), k = I(4), L = I(5), R = I(6); Set normal = closed(queue, m), a = closed(queue, k); edges.clear(); queue.clear(); if (k == r) assert((int)a.size() == n);
    Set W = normal; for (int i = m; i < k; i++) W = extend(normal, W); for (auto& s : a) W.erase(s); size_t odd = W.size(); for (int i = 0; i < R; i++) W = extend(normal, W);
    Set rev, rr; for (auto& s : normal) rev.emplace(s.rbegin(), s.rend()); for (auto& s : W) rr.emplace(s.rbegin(), s.rend()); W.clear(); for (int i = 0; i < L; i++) rr = extend(rev, rr); rev.clear(); normal.clear(); vector<string> states; for (auto& s : rr) states.emplace_back(s.rbegin(), s.rend()); rr.clear();
    Links graph(states, a, k, L); Vec v(states.size(), 1); int t = 0; while (*max_element(v.begin(), v.end()) > 0) { assert(t < 200); v = graph.apply(v); t++; }
    cout << "S=" << S << " stage " << m << " " << k << " " << L << " " << R << ": normal " << a.size() << " odd " << odd << " states " << states.size() << " tau " << t << endl;
}
