// Test of CLOSED_WALKS.md on many circles at once.
//
// Usage: ./walks S CIRCLES FROM TO N...       g++ -O3 -fopenmp -std=c++17 -o walks walks.cpp
// Takes random circles, all their words of FROM to TO runs, and for each N the vectors that count every stretch of N runs. Prints
//   s, c    new stretches from N-1 to N runs, and connected parts of the graph with the stretches of N-1 runs as corners
//   bound   s + c, which the rank may not exceed
//   rank    of the count vectors; then the rank when each vector is joined to that of the next word. If the second
//           is larger, one step is not linear on their span. If they are equal, no sign of that was found.
// Ranks are taken modulo 2^31-1 after a random projection to slightly more coordinates than vectors. Both can only lower a rank, so both can hide a difference.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint64_t u; typedef vector<int8_t> B; const u Q = 2147483647;
static u mix(u x) { x ^= x >> 32; x *= 0xD6E8FEB86659FD93ull; x ^= x >> 32; x *= 0xD6E8FEB86659FD93ull; return x ^ x >> 32; }
static int S; static void step(B& v, B& k) { B a, b; size_t n = v.size(); for (size_t i = 0; i < n; i++) { int w = v[i], c = k[(i + S) % n], d = k[(i + S + 1) % n], x = v[(i + 1) % n]; a.push_back(w); b.push_back(1 + (c == w) + (d == w)); if (d != w && d != x) a.push_back(d), b.push_back(1); } v.swap(a); k.swap(b); }
static u inv(u a) { u r = 1, e = Q - 2; for (; e; e >>= 1, a = a * a % Q) if (e & 1) r = r * a % Q; return r; }
static int rnk(vector<vector<u>> m) { int R = m.size(), C = m[0].size(), r = 0; for (int c = 0; c < C && r < R; c++) { int p = r; while (p < R && !m[p][c]) p++; if (p == R) continue; swap(m[p], m[r]); u z = inv(m[r][c]); for (int j = c; j < C; j++) m[r][j] = m[r][j] * z % Q;
        #pragma omp parallel for schedule(static)
        for (int i = r + 1; i < R; i++) if (u f = m[i][c]) { u g = Q - f; for (int j = c; j < C; j++) m[i][j] = (m[i][j] + g * m[r][j]) % Q; } r++; } return r; }
int main(int c, char** a) {
    S = atoi(a[1]); int want = atoi(a[2]); size_t lo = atof(a[3]), hi = atof(a[4]); mt19937 g(5); vector<pair<B, B>> W; vector<int> from; int starts = 0;
    while (starts < want) { int L = 4 + g() % 14; B s; for (int i = 0; i < L; i++) s.push_back(1 + g() % 3); if (s[0] == s.back()) continue; B v, k; for (int x : s) if (v.size() && v.back() == x) k.back()++; else v.push_back(x), k.push_back(1); if (*max_element(k.begin(), k.end()) > 3 || v.size() < 2) continue;
        int t = 0; while (v.size() < lo && t++ < 150) step(v, k); if (v.size() < lo) continue; starts++; while (true) { W.push_back({v, k}); if (v.size() >= hi) break; from.push_back(W.size() - 1); step(v, k); } }
    int R = from.size(), D = R + 40; printf("S=%d: %d circles, %d words of %zu to %zu runs and their successors\n", S, starts, R, lo, hi);
    for (int q = 5; q < c; q++) { int n = atoi(a[q]); int N = W.size(); vector<vector<u>> P(N, vector<u>(D)); vector<vector<u>> E(N); vector<vector<array<u, 3>>> G(N);
        #pragma omp parallel for schedule(dynamic)
        for (int i = 0; i < N; i++) { auto& [v, k] = W[i]; size_t m = v.size(); auto h = [&](size_t s, int len) { u z = 7; for (int j = 0; j < len; j++) z = mix(z + 4 * v[(s + j) % m] + k[(s + j) % m] + 0x9E3779B97F4A7C15ull); return z; };
            for (size_t s = 0; s < m; s++) { u z = h(s, n), y = z; for (int j = 0; j < 8; j++) { y = mix(y + 0x632BE59BD9B4E019ull); u& t = P[i][(y >> 32) % D]; t = (t + (y & 0x7fffffff)) % Q; } G[i].push_back({z, h(s, n - 1), h(s + 1, n - 1)}); }
            sort(G[i].begin(), G[i].end()); G[i].erase(unique(G[i].begin(), G[i].end()), G[i].end()); G[i].shrink_to_fit(); }
        unordered_map<u, u> up; unordered_set<u> ed; function<u(u)> root = [&](u x) { while (up[x] != x) x = up[x] = up[up[x]]; return x; }; for (auto& z : G) for (auto& e : z) if (ed.insert(e[0]).second) { up.try_emplace(e[1], e[1]); up.try_emplace(e[2], e[2]); u x = root(e[1]), y = root(e[2]); if (x != y) up[x] = y; }
        size_t cc = 0; for (auto& x : up) cc += x.first == x.second; size_t bound = ed.size() - up.size() + cc; vector<vector<u>> X, Y; for (int i : from) { X.push_back(P[i]); auto z = P[i]; z.insert(z.end(), P[i + 1].begin(), P[i + 1].end()); Y.push_back(z); }
        set<vector<u>> dis(X.begin(), X.end()); printf("[%zu different rows] ", dis.size()); int r1 = rnk(X), r2 = rnk(Y); printf("n=%2d  stretches %7zu  s=%zu c=%zu  bound %zu  rank %d %s  with next word %d %s\n", n, ed.size(), ed.size() - up.size(), cc, bound, r1, size_t(r1) <= bound ? "ok" : "VIOLATED", r2, r1 == r2 ? "-> no rank increase found" : ""); fflush(stdout); }
}