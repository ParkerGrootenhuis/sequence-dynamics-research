// alternate exact merges of a weighted graph with start state r and output weights:
//  backward: states with equal incoming weight from every class always have equal counts;
//  forward:  states with equal output weight and equal outgoing weight to every class.
// Usage: ./merge_states IN OUT   (graph format of slip_verify; state 0 is the start on output)
// Written for this repository.
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t U;
typedef __int128 I;
static U mx(U x) {
    x ^= x >> 31;
    x *= 0x7fb5d329728ea185ull;
    x ^= x >> 27;
    x *= 0x81dadef4bc2dd44dull;
    return x ^ x >> 33;
}
struct E {
    int a, b;
    long w;
};
int n, root;
vector<E> e;
vector<long> len;
static size_t refine(vector<int>& cl, bool back) {
    size_t k = 0;
    {
        map<long, int> q;
        for (int i = 0; i < n; i++) {
            long key = back ? (i == root) : len[i];
            cl[i] = q.emplace(key, q.size()).first->second;
        }
        k = q.size();
    }
    struct H {
        size_t operator()(const pair<U, U>& p) const { return p.first; }
    };
    while (1) {
        vector<U> s(n, 0), t(n, 0);
        for (auto& x : e) {
            int me = back ? x.b : x.a, ot = back ? x.a : x.b;
            s[me] += mx(cl[ot] * 2654435761ull + 17) * (U)x.w;
            t[me] += mx(cl[ot] + 0x9e3779b97f4a7c15ull) * (U)x.w;
        }
        unordered_map<pair<U, U>, int, H> q;
        q.reserve(2 * k);
        vector<int> nc(n);
        for (int i = 0; i < n; i++)
            nc[i] = q.emplace(make_pair(mx(s[i] + cl[i] * 1000003ull), mx(t[i] ^ mx(cl[i] + 5))), q.size())
                        .first->second;
        size_t k2 = q.size();
        cl = nc;
        if (k2 == k) return k;
        k = k2;
    }
}
static bool apply(const vector<int>& cl, size_t k, bool back) {  // exact check (no hashing), then quotient
    vector<E> f;
    f.reserve(e.size());
    for (auto& x : e) f.push_back(back ? E{x.b, cl[x.a], x.w} : E{x.a, cl[x.b], x.w});
    sort(f.begin(), f.end(), [](const E& p, const E& q) { return tie(p.a, p.b) < tie(q.a, q.b); });
    size_t z = 0;
    for (size_t i = 0; i < f.size(); i++) {
        if (z && f[z - 1].a == f[i].a && f[z - 1].b == f[i].b)
            f[z - 1].w += f[i].w;
        else
            f[z++] = f[i];
    }
    f.resize(z);
    vector<size_t> st(n + 1, 0);
    for (auto& x : f) st[x.a + 1]++;
    for (int i = 0; i < n; i++) st[i + 1] += st[i];
    vector<int> rep(k, -1);
    for (int i = 0; i < n; i++) {
        int& r = rep[cl[i]];
        if (r < 0) {
            r = i;
            continue;
        }
        if (st[i + 1] - st[i] != st[r + 1] - st[r]) return false;
        for (size_t q = 0; q < st[i + 1] - st[i]; q++)
            if (f[st[i] + q].b != f[st[r] + q].b || f[st[i] + q].w != f[st[r] + q].w) return false;
        if (!back && len[i] != len[r]) return false;
        if (back && (i == root || r == root)) return false;
    }
    vector<E> g;
    vector<long> nl(k, 0);
    if (back)
        for (int i = 0; i < n; i++) nl[cl[i]] += len[i];
    else
        for (size_t c = 0; c < k; c++) nl[c] = len[rep[c]];
    for (size_t c = 0; c < k; c++)
        for (size_t q = st[rep[c]]; q < st[rep[c] + 1]; q++)
            g.push_back(back ? E{f[q].b, (int)c, f[q].w} : E{(int)c, f[q].b, f[q].w});
    root = cl[root];
    n = k;
    e = g;
    len = nl;
    return true;
}
int main(int c, char** v) {
    FILE* f = fopen(v[1], "r");
    int m;
    fscanf(f, "%d %d", &n, &m);
    e.resize(m);
    for (auto& x : e) fscanf(f, "%d %d %ld", &x.a, &x.b, &x.w);
    len.resize(n);
    for (auto& x : len) fscanf(f, "%ld", &x);
    fscanf(f, "%d", &root);
    for (int r = 0; r < 20; r++) {
        int n0 = n;
        for (int back = 1; back >= 0; back--) {
            vector<int> cl(n);
            size_t k = refine(cl, back);
            if (!apply(cl, k, back)) {
                puts("EXACT CHECK FAILED");
                return 1;
            }
            printf("%s merge: %d states, %zu edges (exact check passed)\n", back ? "backward" : "forward", n,
                   e.size());
            fflush(stdout);
        }
        if (n == n0) break;
    }
    // move the root to position 0 for the sequence program
    for (auto& x : e) {
        for (int* p : {&x.a, &x.b}) *p = *p == root ? 0 : *p == 0 ? root : *p;
    }
    swap(len[0], len[root]);
    FILE* g = fopen(v[2], "w");
    fprintf(g, "%d %zu\n", n, e.size());
    for (auto& x : e) fprintf(g, "%d %d %ld\n", x.a, x.b, x.w);
    for (long x : len) fprintf(g, "%ld ", x);
    fprintf(g, "\n0\n");
    fclose(g);
}
