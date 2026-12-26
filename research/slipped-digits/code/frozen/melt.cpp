// Slip 1: slowest possible average melting of the right end e of a long frozen piece, over all right-hand sides.   ./melt W T
// How far a long frozen piece melts at least in T steps, whatever stands to its right (the argument: ../../FROZEN_PIECES.md).
// State: the last L=5 frozen runs and the next W runs; the piece ends at e because the window (e-1,e,e+1) is not frozen.
// One step: the new end is found from the new row itself. Minimum mean cycle by value iteration: m[T] = least total melting in T steps.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint32_t w32; struct R { int8_t v, k; }; static int W; static const int L = 5; static bool good[9][9][9]; static int id(R r) { return (r.v - 1) * 3 + r.k - 1; }
static bool g3(const R* r) { return good[id(r[0])][id(r[1])][id(r[2])]; }
int main(int c, char** a) { W = atoi(a[1]); int T = atoi(a[2]);
    const char* BL[4] = {"11331222", "1122133222", "112212233222", "112232233222"}; set<vector<int>> ls;
    for (int q = 0; q < 256; q++) { string s; for (int i = 0, z = q; i < 4; i++, z /= 4) s += BL[z % 4]; vector<R> r; for (char ch : s) if (r.size() && r.back().v == ch - '0') r.back().k++; else r.push_back({int8_t(ch - '0'), 1}); for (size_t i = 0; i + 2 < r.size(); i++) good[id(r[i])][id(r[i + 1])][id(r[i + 2])] = true; for (size_t i = 0; i + L <= r.size(); i++) { vector<int> l; for (int j = 0; j < L; j++) l.push_back(id(r[i + j])); ls.insert(l); } }
    vector<vector<int>> left(ls.begin(), ls.end()); map<vector<int>, int> lid; for (size_t i = 0; i < left.size(); i++) lid[left[i]] = i; size_t p6 = 1; for (int i = 0; i < W; i++) p6 *= 6; size_t N = left.size() * p6; vector<w32> to(N), cnt(N); vector<int8_t> d(N, -1); long bad = 0, longer = 0; map<int, long> hist;
    #pragma omp parallel reduction(+ : bad, longer)
    { vector<R> r, y; map<int, long> h;
      #pragma omp for schedule(static)
      for (size_t s = 0; s < N; s++) { size_t q = s % p6; r.clear(); for (int x : left[s / p6]) r.push_back({int8_t(x / 3 + 1), int8_t(x % 3 + 1)}); size_t e6 = p6; for (int i = 0; i < W; i++) { e6 /= 6; int x = q / e6 % 6; r.push_back({int8_t((r.back().v + x / 3) % 3 + 1), int8_t(x % 3 + 1)}); }
        if (g3(&r[L - 2])) continue; y.clear(); for (size_t i = 0; i + 2 < r.size(); i++) { int v = r[i].v, cc = r[i + 1].k, dd = r[i + 2].k; y.push_back({int8_t(v), int8_t(1 + (cc == v) + (dd == v))}); if (dd != v && dd != r[i + 1].v) y.push_back({int8_t(dd), 1}); }
        if (y[0].v != r[0].v || y[0].k != r[0].k) { bad++; continue; }
        if (!g3(&y[0])) { bad++; continue; } size_t end;
        // end = index of the last run of the good stretch
        end = 2; while (end + 1 < y.size() && g3(&y[end - 1])) end++; int melt = L - 1 - int(end); if (end + 1 >= y.size()) { longer++; }        // measured from the untouched left part
        if (melt < 0) longer++; h[melt]++;
        // new state: last L runs up to end; if fewer are known, any frozen continuation to the left: handled by taking every left word with that ending
        int have = min<int>(W, y.size() - 1 - end); size_t code = 0; for (int i = 0; i < have; i++) code = code * 6 + ((y[end + 1 + i].v - y[end + i].v + 3) % 3 - 1) * 3 + y[end + 1 + i].k - 1; size_t f = 1; for (int i = have; i < W; i++) f *= 6; to[s] = code * f; cnt[s] = f; d[s] = melt; }
      #pragma omp critical
      for (auto& [x, n] : h) hist[x] += n; }
    printf("W=%d: %zu left ends, %zu states; melting in one step:", W, left.size(), N); for (auto& [x, n] : hist) printf(" %d:%ld", x, n); printf(" | undecided %ld, longer %ld\n", bad, longer); fflush(stdout);
    if (bad || longer) { puts("NOT DECIDED: the states are too small for this rule"); return 1; }
    // successors: the left word after the step (known runs) with all frozen extensions
    vector<vector<w32>> succ; map<vector<int>, int> sid; vector<w32> sl(N, 0);
    { vector<R> r, y; for (size_t s = 0; s < N; s++) if (d[s] >= 0) { size_t q = s % p6; r.clear(); for (int x : left[s / p6]) r.push_back({int8_t(x / 3 + 1), int8_t(x % 3 + 1)}); size_t e6 = p6; for (int i = 0; i < 4 && i < W; i++) { e6 /= 6; int x = q / e6 % 6; r.push_back({int8_t((r.back().v + x / 3) % 3 + 1), int8_t(x % 3 + 1)}); }
        y.clear(); for (size_t i = 0; i + 2 < r.size(); i++) { int v = r[i].v, cc = r[i + 1].k, dd = r[i + 2].k; y.push_back({int8_t(v), int8_t(1 + (cc == v) + (dd == v))}); if (dd != v && dd != r[i + 1].v) y.push_back({int8_t(dd), 1}); }
        int end = L - 1 - d[s]; vector<int> k; for (int i = 0; i <= end; i++) k.push_back(id(y[i])); auto it = sid.find(k); if (it == sid.end()) { vector<w32> o; for (size_t z = 0; z < left.size(); z++) if (equal(k.begin(), k.end(), left[z].end() - k.size())) o.push_back(z); it = sid.emplace(k, succ.size()).first; succ.push_back(o); if (o.empty()) { printf("a frozen end without a left word\n"); return 1; } } sl[s] = it->second; } }
    const uint16_t INF = 60000; vector<uint16_t> m(N), nm(N); for (size_t s = 0; s < N; s++) m[s] = d[s] >= 0 ? 0 : INF; printf(" least melting after T steps:");
    // range minimum: blocks are aligned powers of 6, so keep minima per level
    vector<vector<uint16_t>> lev(W + 1);
    for (int t = 1; t <= T; t++) { lev[0] = m; for (int l = 1; l <= W; l++) { size_t n = lev[l - 1].size() / 6; lev[l].assign(n, INF); for (size_t i = 0; i < n; i++) for (int j = 0; j < 6; j++) lev[l][i] = min(lev[l][i], lev[l - 1][i * 6 + j]); }
        w32 best = INF;
        #pragma omp parallel for schedule(static) reduction(min : best)
        for (size_t s = 0; s < N; s++) { nm[s] = INF; if (d[s] < 0) continue; int l = 0; for (w32 f = cnt[s]; f > 1; f /= 6) l++; w32 b = INF; for (w32 z : succ[sl[s]]) b = min<w32>(b, lev[l][(z * p6 + to[s]) / cnt[s]]); if (b < INF) nm[s] = b + d[s]; best = min<w32>(best, nm[s]); }
        m.swap(nm); if (t <= 12 || t % 10 == 0) printf(" %d:%u", t, best); if (best == INF) break; }
    puts(""); }