// Checks for ChatGPT's proof that the number of different stretches grows linearly (issue 119).  ./linear S r BASE START LOG2_SLOTS   r <= 96
// Lists all stretches of r runs, comparing them in full (no fingerprints). If every listed stretch determines all stretches that begin
// in its first block, the counts of the next word are a fixed whole-number matrix times the counts of this word. The counts lie in the
// circulations of the graph with the listed stretches as arrows, so the order of the recurrence is at most arrows - corners + parts.
// Needs a processor with BMI2:  g++ -O3 -mbmi2 -mpopcnt -std=c++17 -o exact exact.cpp
#include <bits/stdc++.h>
#include <immintrin.h>
#include <sys/mman.h>
using namespace std; typedef uint64_t u; typedef uint32_t w32; typedef unsigned __int128 U; struct W { U p[4]; }; struct Z { u x[6]; bool operator==(const Z& o) const { return !memcmp(x, o.x, 48); } };
static int S; static inline Z pack(const W& w) { Z z; for (int i = 0; i < 4; i++) z.x[i] = u(w.p[i]); z.x[4] = u(w.p[0] >> 64) | u(w.p[1] >> 64) << 32; z.x[5] = u(w.p[2] >> 64) | u(w.p[3] >> 64) << 32; return z; }
static inline W unpack(const Z& z) { W w; for (int i = 0; i < 4; i++) w.p[i] = z.x[i]; w.p[0] |= U(w32(z.x[4])) << 64; w.p[1] |= U(z.x[4] >> 32) << 64; w.p[2] |= U(w32(z.x[5])) << 64; w.p[3] |= U(z.x[5] >> 32) << 64; return w; }
static inline u hsh(const Z& z) { u h = 0x9E3779B97F4A7C15ull; for (u x : z.x) { h = (h ^ x) * 0xD6E8FEB86659FD93ull; h ^= h >> 32; } return h * 0x9FB21C651E98DF25ull; }
template <class T> static T* big(size_t n) { void* p = mmap(0, n * sizeof(T), PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS | MAP_NORESERVE, -1, 0); if (p == MAP_FAILED) { perror("mmap"); exit(1); } madvise(p, n * sizeof(T), MADV_HUGEPAGE); return (T*)p; }
static void plain(vector<int8_t>& v, vector<int8_t>& k) { vector<int8_t> a, b; size_t n = v.size(); for (size_t i = 0; i < n; i++) { int w = v[i], c = k[(i + S) % n], d = k[(i + S + 1) % n], x = v[(i + 1) % n]; a.push_back(w); b.push_back(1 + (c == w) + (d == w)); if (d != w && d != x) a.push_back(d), b.push_back(1); } v.swap(a); k.swap(b); }
static inline int image(const W& x, int r, U o[4], bool& two) {      // the first 128 runs of the image; returns how many are known
    int m = r - S - 1; U V0 = x.p[0], V1 = x.p[1], k0 = x.p[2], k1 = x.p[3], a0 = k0 >> S, a1 = k1 >> S, c0 = k0 >> (S + 1), c1 = k1 >> (S + 1), n0 = V0 >> 1, n1 = V1 >> 1;
    U na = (a0 ^ V0) | (a1 ^ V1), nb = (c0 ^ V0) | (c1 ^ V1), ins = nb & ((c0 ^ n0) | (c1 ^ n1)), lo = ~(na ^ nb), hi = ~na | ~nb; two = u(ins) & 1; const u E = 0x5555555555555555ull, O = ~E; int n = 0; for (int i = 0; i < 4; i++) o[i] = 0;
    for (int s = 0; s < m && n < 128; s += 32) { int use = min(32, m - s); u cut = use == 32 ? ~0ull : (1ull << 2 * use) - 1, q = (E | _pdep_u64(u(ins >> s), O)) & cut;
        o[0] |= U(_pext_u64(_pdep_u64(u(V0 >> s), E) | _pdep_u64(u(c0 >> s), O), q)) << n; o[1] |= U(_pext_u64(_pdep_u64(u(V1 >> s), E) | _pdep_u64(u(c1 >> s), O), q)) << n; o[2] |= U(_pext_u64(_pdep_u64(u(lo >> s), E) | O, q)) << n; o[3] |= U(_pext_u64(_pdep_u64(u(hi >> s), E), q)) << n; n += _mm_popcnt_u64(q); }
    return n;
}
int main(int argc, char** a) {
    S = atoi(a[1]); int r = atoi(a[2]); size_t base = atof(a[3]); int lg = atoi(a[5]); vector<int8_t> v, k; for (char* p = a[4]; *p; p++) if (v.size() && v.back() == *p - '0') k.back()++; else v.push_back(*p - '0'), k.push_back(1);
    if (r > 96 || r <= S + 1) return puts("r out of range"), 1; while (v.size() < base) plain(v, k); auto t0 = chrono::steady_clock::now(); const U M = (U(1) << r) - 1, M1 = M >> 1; size_t N = size_t(1) << lg, m = N - 1, most = N / 10 * 8, E = 0; Z* e = big<Z>(most + 256); w32* tab = big<w32>(N);
    auto find = [&](const Z& z, u h) { size_t i = h >> (64 - lg); while (tab[i] && !(e[tab[i] - 1] == z)) i = (i + 1) & m; return i; };
    auto add = [&](const Z& z, u h) { size_t i = find(z, h); if (!tab[i]) { if (E >= most) { puts("table full"); exit(1); } e[E] = z; tab[i] = ++E; } };
    auto window = [&](const vector<int8_t>& v, const vector<int8_t>& k, size_t i) { size_t n = v.size(); W w{}; for (int j = 0; j < r; j++) { size_t q = (i + j) % n; w.p[0] |= U(v[q] & 1) << j; w.p[1] |= U(v[q] >> 1) << j; w.p[2] |= U(k[q] & 1) << j; w.p[3] |= U(k[q] >> 1) << j; } return w; };
    auto images = [&](const Z& z, auto&& f) { U o[4]; bool two; int n = image(unpack(z), r, o, two); int spare = min(n, 128) - r - two; if (spare < 0) return spare; for (int s = 0; s <= two; s++) { W y; for (int i = 0; i < 4; i++) y.p[i] = (o[i] >> s) & M; f(pack(y)); } return spare; };
    for (size_t i = 0; i < v.size(); i++) { Z z = pack(window(v, k, i)); add(z, hsh(z)); } size_t first = E; int least = 999; vector<Z> q; vector<u> h;
    for (size_t i = 0; i < E;) { size_t j = min(E, i + 64); q.clear(); h.clear(); for (; i < j; i++) { int s = images(e[i], [&](const Z& y) { u g = hsh(y); __builtin_prefetch(tab + (g >> (64 - lg))); q.push_back(y); h.push_back(g); }); least = min(least, s); if (s < 0) { puts("a stretch does not determine enough: no certificate"); return 1; } } for (u g : h) if (w32 t = tab[g >> (64 - lg)]) __builtin_prefetch(e + t - 1); for (size_t x = 0; x < q.size(); x++) add(q[x], h[x]); }
    // the matrix against counts in real words
    auto count = [&](const vector<int8_t>& v, const vector<int8_t>& k) { map<w32, long> c; for (size_t i = 0; i < v.size(); i++) { Z z = pack(window(v, k, i)); c[tab[find(z, hsh(z))]]++; } return c; };
    auto c = count(v, k); bool good = !c.count(0); for (int g = 0; g < 3; g++) { map<w32, long> d; for (auto& [id, x] : c) images(e[id - 1], [&, x = x](const Z& y) { d[tab[find(y, hsh(y))]] += x; }); plain(v, k); c = count(v, k); good &= c == d; }
    // which stretches follow which: the graph of ChatGPT's proof in issue 119
    if (!good || least < 1) { printf("spare %d, matrix %d\n", least, good); return 1; }
    bool other = true; { string o = string(a[4]) == "132" ? "1232" : "132"; vector<int8_t> v2, k2; for (char x : o) v2.push_back(x - '0'), k2.push_back(1); vector<int8_t> v3, k3; for (size_t i = 0; i < v2.size(); i++) if (v3.size() && v3.back() == v2[i]) k3.back()++; else v3.push_back(v2[i]), k3.push_back(1); while (v3.size() < base) plain(v3, k3); for (size_t i = 0; i < v3.size(); i++) { Z z = pack(window(v3, k3, i)); other &= tab[find(z, hsh(z))] != 0; } }
    w32* to = big<w32>(2 * E);
    #pragma omp parallel for schedule(static, 4096)
    for (size_t i = 0; i < E; i++) { int n = 0; images(e[i], [&](const Z& y) { to[2 * i + n++] = tab[find(y, hsh(y))]; }); }       // numbers from 1; 0 = none
    munmap(tab, N * sizeof(w32)); munmap(e, (most + 256) * sizeof(Z)); size_t edges = 0; for (size_t i = 0; i < 2 * E; i++) edges += to[i] != 0;
    // a root: the last start of a search that covers everything
    vector<bool> seen(E); vector<w32> q2; q2.reserve(E); size_t rootv = 0; for (size_t i = 0; i < E; i++) if (!seen[i]) { rootv = i; seen[i] = true; q2.assign(1, i); while (q2.size()) { w32 u = q2.back(); q2.pop_back(); for (int j = 0; j < 2; j++) if (w32 y = to[2 * size_t(u) + j]; y && !seen[y - 1]) seen[y - 1] = true, q2.push_back(y - 1); } }
    vector<uint16_t> depth(E, 65535); q2.assign(1, rootv); depth[rootv] = 0; for (size_t i = 0; i < q2.size(); i++) for (int j = 0; j < 2; j++) if (w32 y = to[2 * size_t(q2[i]) + j]; y && depth[y - 1] == 65535) depth[y - 1] = depth[q2[i]] + 1, q2.push_back(y - 1); size_t reach = q2.size();
    vector<w32> st(E + 2, 0), from(edges); for (size_t i = 0; i < 2 * E; i++) if (to[i]) st[to[i] + 1]++; for (size_t i = 1; i <= E + 1; i++) st[i] += st[i - 1]; for (size_t i = 0; i < 2 * E; i++) if (to[i]) from[st[to[i]]++] = i / 2;       // now those into x (from 0) are st[x] .. st[x+1]
    vector<bool> core(E); q2.assign(1, rootv); core[rootv] = true; for (size_t i = 0; i < q2.size(); i++) for (w32 p = st[q2[i]]; p < st[size_t(q2[i]) + 1]; p++) if (!core[from[p]]) core[from[p]] = true, q2.push_back(from[p]);
    long period = 0; size_t inside = 0, C = q2.size(); bool leaks = false; for (size_t i = 0; i < E; i++) for (int j = 0; j < 2; j++) if (w32 y = to[2 * i + j]) { if (core[i] && core[y - 1]) inside++, period = gcd(period, long(depth[i]) + 1 - depth[y - 1]); if (!core[i] && core[y - 1]) leaks = true; }
    vector<w32> out; for (size_t i = 0; i < E; i++) if (!core[i]) out.push_back(i); vector<w32> len(E, 1), tmp(out.size()); int rounds = 0; w32 mx = out.size() ? 1 : 0; bool stable = false; for (; rounds < 300 && !stable; rounds++) { stable = true; for (size_t i = 0; i < out.size(); i++) { w32 L = 0; for (int j = 0; j < 2; j++) if (w32 y = to[2 * size_t(out[i]) + j]) L += len[y - 1]; tmp[i] = L; if (L != len[out[i]]) stable = false; } for (size_t i = 0; i < out.size(); i++) len[out[i]] = tmp[i], mx = max(mx, tmp[i]); if (mx > 1000000) break; }
    bool ok = reach == E && period == 1 && inside > C && !leaks && stable && other;
    printf("S=%d r=%d start %s: stretches %zu, spare %d, reached %zu, core %zu, inner arrows minus core %zu, period %ld, outside %zu settled %s after %d with at most %u, other start inside: %s | %s | %.0fs\n", S, r, a[4], E, least, reach, C, inside - C, period, E - C, stable ? "yes" : "NO", rounds - 1, mx, other ? "yes" : "NO", ok ? "CERTIFICATE" : "FAILED", chrono::duration<double>(chrono::steady_clock::now() - t0).count());
    return !ok;
}
