// Exact certificate that the lengths from START follow a linear recurrence.  ./exact S r BASE START LOG2_SLOTS      r <= 96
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
    // corners and parts
    memset(tab, 0, N * sizeof(w32)); w32* up = big<w32>(E); size_t V = 0, parts = 0; vector<Z> dummy; auto low = [&](const Z& z) { W w = unpack(z); for (auto& p : w.p) p &= M1; return pack(w); }; auto high = [&](const Z& z) { W w = unpack(z); for (auto& p : w.p) p >>= 1; return pack(w); };
    auto corner = [&](const Z& z, u g) { size_t i = g >> (64 - lg); while (tab[i] && !(low(e[tab[i] - 1]) == z)) i = (i + 1) & m; return i; }; auto root = [&](w32 x) { while (up[x] != x) x = up[x] = up[up[x]]; return x; };
    for (size_t i = 0; i < E; i++) { Z z = low(e[i]); size_t s = corner(z, hsh(z)); if (!tab[s]) { tab[s] = i + 1; V++; } up[i] = i; } parts = V; bool closed = true;
    for (size_t i = 0; i < E; i++) { Z z = low(e[i]), y = high(e[i]); size_t s = corner(z, hsh(z)), t = corner(y, hsh(y)); if (!tab[t]) { closed = false; break; } w32 x = root(tab[s] - 1), w = root(tab[t] - 1); if (x != w) up[x] = w, parts--; }
    printf("S=%d r=%d start %s: arrows %zu (%zu in the first word), corners %zu, parts %zu, spare at least %d | order at most %zu | matrix agrees with 3 real steps: %s, every end is a corner: %s | %.0fs\n", S, r, a[4], E, first, V, parts, least, E - V + parts, good ? "yes" : "NO", closed ? "yes" : "NO", chrono::duration<double>(chrono::steady_clock::now() - t0).count());
    return !(good && closed);
}