// How fast can a long frozen piece melt or grow at its ends?
// python3 check_ends.py windows S > win.txt;  ./ends win.txt right p q out.txt;  ./ends win.txt left 0 0 out.txt
//
// A state is a core (the last 2(S+1) runs of the piece; for the left end its first S+1 runs) and a leaf of a tree: the runs outside, nearest
// first, as far as needed. Runs that are not known may be anything. The program looks for whole numbers h <= 0 with, for every state x and
// every state y that can follow it,
//     right:  q * (runs lost in x) - p + h(y) >= h(x)          left:  S - (runs gained in x) + h(y) >= h(x).
// Added up along any course of T steps, the right end loses at least (p T + min h)/q runs and the left end gains at most S T - min h.
// While there are courses that are too slow it splits the leaves on the slowest ones. The result is checked by check_ends.py.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint32_t w32; typedef uint64_t u64; typedef unsigned __int128 U; struct R { int8_t v, k; };
static int S, K, M, L; static vector<bool> good; static int id(R r) { return (r.v - 1) * 3 + r.k - 1; } static R un(int x) { return {int8_t(x / 3 + 1), int8_t(x % 3 + 1)}; }
static bool g(const R* r) { int x = 0; for (int i = 0; i < M; i++) x = x * 9 + id(r[i]); return good[x]; }
static void block(const R* r, R* y, int& m) { int v = r->v, c = r[S].k, d = r[K].k; y[m++] = {int8_t(v), int8_t(1 + (c == v) + (d == v))}; if (d != v && d != r[1].v) y[m++] = {int8_t(d), 1}; }
static R turned(R near, int x) { return {int8_t((near.v + x / 3) % 3 + 1), int8_t(x % 3 + 1)}; }
static int turn(R near, R r) { return ((r.v - near.v + 3) % 3 - 1) * 3 + r.k - 1; }
static inline void amin(int& x, int v) { int o = __atomic_load_n(&x, __ATOMIC_RELAXED); while (v < o && !__atomic_compare_exchange_n(&x, &o, v, true, __ATOMIC_RELAXED, __ATOMIC_RELAXED)); }
int main(int argc, char** a) { ifstream f(a[1]); bool rt = string(a[2]) == "right"; int p = atoi(a[3]), q = atoi(a[4]), nw, nl; f >> S >> M >> L >> nw >> nl; K = S + 1; if (!rt) p = S, q = 1; good.assign(pow(9, M) + .5, false);
    for (int i = 0; i < nw; i++) { int x = 0, z; for (int j = 0; j < M; j++) f >> z, x = x * 9 + z; good[x] = true; } vector<vector<int>> core(nl, vector<int>(L)); for (auto& l : core) for (auto& x : l) f >> x;
    if (!rt) { set<vector<int>> h; for (auto& l : core) for (int j = 0; j + K <= L; j++) h.insert(vector<int>(l.begin() + j, l.begin() + j + K)); core.assign(h.begin(), h.end()); nl = core.size(); L = K; }
    auto t0 = chrono::steady_clock::now(); auto sec = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    vector<w32> kid(nl, 0); vector<U> code(nl, 0); vector<uint8_t> dep(nl, 0); vector<uint16_t> lw(nl); iota(lw.begin(), lw.end(), 0); vector<int8_t> d(nl, -3);          // d: -3 not looked at, -2 undecided, -1 cannot be, else runs lost or gained
    vector<U> goal(nl); vector<uint8_t> hv(nl); vector<uint16_t> sl(nl); vector<vector<w32>> succ; map<vector<int>, int> sid;
    auto split = [&](w32 n) { w32 k = kid.size(); kid[n] = k; for (int j = 0; j < 6; j++) kid.push_back(0), code.push_back(code[n] * 6 + j), dep.push_back(dep[n] + 1), lw.push_back(lw[n]), d.push_back(-3), goal.push_back(0), hv.push_back(0), sl.push_back(0); };
    auto look = [&](w32 n) { R r[80], y[160]; int W = dep[n], x[48]; U z = code[n]; for (int i = W; i--;) x[i] = z % 6, z /= 6; vector<int> key; int m = 0, have; U cd = 0;
        if (rt) { for (int i = 0; i < L; i++) r[i] = un(core[lw[n]][i]); for (int i = 0; i < W; i++) r[L + i] = turned(r[L + i - 1], x[i]); if (W == 0) return void(d[n] = -2); if (g(r + L - M + 1)) return void(d[n] = -1);
            for (int i = 0; i + K < L + W; i++) block(r + i, y, m); int end = L - K - 1; while (end + 1 < m && g(y + end + 2 - M)) end++; if (end + 1 >= m) return void(d[n] = -2); if (end > L - 1) puts("the right end grew"), exit(1);
            d[n] = L - 1 - end; have = min(40, m - 1 - end); for (int i = 0; i < have; i++) cd = cd * 6 + turn(y[end + i], y[end + 1 + i]); for (int i = 0; i <= end; i++) key.push_back(id(y[i])); }
        else { for (int i = 0; i < K; i++) r[W + i] = un(core[lw[n]][i]); for (int i = 0; i < W; i++) r[W - 1 - i] = turned(r[W - i], x[i]); if (W == 0) return void(d[n] = -2); if (g(r + W - 1)) return void(d[n] = -1);
            for (int i = 0; i < W; i++) block(r + i, y, m); int b = m; for (int i = 0; i < K; i++) y[m + i] = r[W + i]; while (b > 0 && g(y + b - 1)) b--; if (b == 0) return void(d[n] = -2);
            d[n] = m - b; have = min(40, b); for (int i = 0; i < have; i++) cd = cd * 6 + turn(y[b - i], y[b - 1 - i]); for (int i = 0; i < K; i++) key.push_back(id(y[b + i])); }
        goal[n] = cd; hv[n] = have;
        #pragma omp critical
        { auto jt = sid.find(key); if (jt == sid.end()) { vector<w32> o; for (int c = 0; c < nl; c++) if (equal(key.begin(), key.end(), core[c].end() - key.size())) o.push_back(c); if (o.empty()) puts("no core"), exit(1); jt = sid.emplace(key, succ.size()).first; succ.push_back(o); } sl[n] = jt->second; } };
    const int INF = 1 << 28; int T = 40; size_t from = 0;
    for (int round = 0;; round++) {
        for (;;) { size_t N = kid.size();
            #pragma omp parallel for schedule(dynamic, 1024)
            for (size_t n = from; n < N; n++) look(n);
            for (size_t n = from; n < N; n++) if (d[n] == -2) split(n); from = N; if (kid.size() == N) break; }
        size_t N = kid.size(); vector<w32> live; size_t Q = 0; for (size_t n = 0; n < N; n++) if (!kid[n]) { Q++; if (d[n] >= 0) live.push_back(n); } size_t A = live.size(); vector<u64> st(A + 1, 0); for (size_t i = 0; i < A; i++) st[i + 1] = st[i] + succ[sl[live[i]]].size(); vector<w32> to(st[A]);
        #pragma omp parallel for schedule(static)
        for (size_t i = 0; i < A; i++) { w32 n0 = live[i]; size_t e = st[i]; U cd = goal[n0]; int h = hv[n0], x[48]; for (int j = h; j--;) x[j] = cd % 6, cd /= 6; for (w32 z : succ[sl[n0]]) { w32 n = z; for (int j = 0; j < h && kid[n]; j++) n = kid[n] + x[j]; to[e++] = n; } }
        int D = *max_element(dep.begin(), dep.end()); vector<vector<w32>> in(D + 1); for (size_t n = 0; n < N; n++) if (kid[n]) in[dep[n]].push_back(n);
        auto cost = [&](w32 n) { return rt ? q * d[n] - p : S - d[n]; }; vector<int> B(N, INF), F(N, INF), X(N, INF); for (w32 n : live) B[n] = F[n] = 0; bool done = false; int t = 0, low = 0;
        for (; t < T && !done; t++) { for (int l = D; l >= 0; l--)
                #pragma omp parallel for schedule(static)
                for (size_t i = 0; i < in[l].size(); i++) { w32 n = in[l][i]; int b = INF; for (int j = 0; j < 6; j++) b = min(b, B[kid[n] + j]); B[n] = b; }
            long ch = 0; low = 0;
            #pragma omp parallel for schedule(static) reduction(+ : ch) reduction(min : low)
            for (size_t i = 0; i < A; i++) { w32 n = live[i]; int b = INF; for (u64 e = st[i]; e < st[i + 1]; e++) b = min(b, B[to[e]]); X[n] = b >= INF ? 0 : min(0, b + cost(n)); ch += X[n] != B[n]; low = min(low, X[n]); }
            #pragma omp parallel for schedule(static)
            for (size_t i = 0; i < A; i++) B[live[i]] = X[live[i]];
            done = !ch; }
        printf("round %d: %zu leaves, %zu can be, deepest %d, lowest h %d after %d steps%s | %.0f s\n", round, Q, A, D, low, t, done ? ", settled" : "", sec()); fflush(stdout);
        if (done) { FILE* o = fopen(a[5], "w"); fprintf(o, "%d %s %d %d\n", S, rt ? "right" : "left", p, q); for (size_t n = 0; n < N; n++) if (!kid[n]) { for (int x : core[lw[n]]) fputc('0' + x, o); fputc(' ', o); string s; U z = code[n]; for (int i = 0; i < dep[n]; i++) s += char('0' + z % 6), z /= 6; reverse(s.begin(), s.end()); fprintf(o, "%s %d\n", s.c_str(), d[n] < 0 ? 1 : B[n]); } fclose(o);
            if (rt) printf("S=%d: in T steps the right end loses at least (%d T - %d)/%d runs\n", S, p, -low, q); else printf("S=%d: in T steps the left end gains at most %d T + %d runs\n", S, S, -low); return 0; }
        printf("   slowest: %.3f runs per step over %d steps\n", (p + double(low) / t) / q, t); if (rt && low > -p * t * 0.6 && T < 160) { T *= 2; printf("   longer count: %d steps\n", T); round--; continue; } if (Q > 1.1e8 || sec() > 3600) { puts("stopped"); return 2; }
        for (int t = 0; t < T; t++) { fill(X.begin(), X.end(), INF);
            #pragma omp parallel for schedule(static)
            for (size_t i = 0; i < A; i++) { w32 n = live[i]; int v = F[n] + cost(n); for (u64 e = st[i]; e < st[i + 1]; e++) amin(X[to[e]], v); }
            for (int l = 0; l <= D; l++)
                #pragma omp parallel for schedule(static)
                for (size_t i = 0; i < in[l].size(); i++) { w32 n = in[l][i]; for (int j = 0; j < 6; j++) X[kid[n] + j] = min(X[kid[n] + j], X[n]); }
            #pragma omp parallel for schedule(static)
            for (size_t i = 0; i < A; i++) F[live[i]] = min(0, X[live[i]]); }
        int worst = 0; for (w32 n : live) worst = min(worst, F[n] + B[n]); size_t cut = 0; for (w32 n : live) if (F[n] + B[n] <= worst * 0.97 && dep[n] < 40) split(n), cut++; if (!cut) { puts("nothing to split"); return 3; } } }