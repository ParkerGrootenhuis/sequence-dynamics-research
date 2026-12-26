// The same list as distinct.cpp in less memory and on many threads: all different stretches of r <= 112 runs that ever occur.
//
// Usage: ./compact S r BASE START THREADS SLOTS BATCH      for example ./compact 3 100 1e6 132 16 1.8e8 1e6
// Needs BMI2 and Linux:  g++ -O3 -mbmi2 -mpopcnt -fopenmp -std=c++17 -o compact compact.cpp
//
// The table is cut into 4,096 sections by the fingerprint, so threads do not meet and lookups stay in the cache. A stretch takes 5 bytes:
// 40 bits of its fingerprint, in a slot found from other bits. Two different stretches are only confused if they also meet in the same
// cluster of slots. The expected number of such mix-ups, lookups * slots compared / 2^40, is printed. SLOTS must exceed the number of
// stretches by some 5%. New stretches wait on a pile; the newest are handled first, BATCH at a time.
// Also printed: how many different first q runs the list has (q = 20, 40, ...), estimated from 1 in 4,096 of them.
#include <bits/stdc++.h>
#include <immintrin.h>
#include <sys/mman.h>
#include <omp.h>
using namespace std; typedef uint64_t u; typedef unsigned __int128 U; struct W { U p[4]; }; struct Z { u x[7]; }; static inline Z pack(const W& w) { Z z; u h[4]; for (int i = 0; i < 4; i++) z.x[i] = u(w.p[i]), h[i] = u(w.p[i] >> 64); z.x[4] = h[0] | h[3] << 48; z.x[5] = h[1] | (h[3] >> 16) << 48; z.x[6] = h[2] | (h[3] >> 32) << 48; return z; } static inline W unpack(const Z& z) { const u m = (1ull << 48) - 1; u h[4] = {z.x[4] & m, z.x[5] & m, z.x[6] & m, z.x[4] >> 48 | (z.x[5] >> 48) << 16 | (z.x[6] >> 48) << 32}; W w; for (int i = 0; i < 4; i++) w.p[i] = U(h[i]) << 64 | z.x[i]; return w; }
static int S; static inline u mix(u x) { x ^= x >> 32; x *= 0xD6E8FEB86659FD93ull; x ^= x >> 32; x *= 0xD6E8FEB86659FD93ull; return x ^ x >> 32; }
struct K { u a, b; }; static inline K key(const W& w, U M) { u h = 0x9E3779B97F4A7C15ull, g = 0xC2B2AE3D27D4EB4Full; for (U p : w.p) { p &= M; h = mix(h ^ u(p)) + 0x632BE59BD9B4E019ull; h = mix(h ^ u(p >> 64)) + 0x2545F4914F6CDD1Dull; g = (g ^ u(p)) * 0x9FB21C651E98DF25ull; g ^= g >> 29; g = (g ^ u(p >> 64)) * 0xA0761D6478BD642Full; g ^= g >> 31; } return {h, mix(g ^ h)}; }
static const int L = 12; static const size_t P = 1 << L; static uint8_t* tab; static size_t cap; static vector<size_t> cnt(P);
static inline bool add(size_t s, K k, u& cmp) { uint8_t* t = tab + s * cap * 5; u x = k.b & 0xFFFFFFFFFFull; x |= !x; size_t i = size_t((U(k.a << L) * cap) >> 64); while (true) { u y = 0; memcpy(&y, t + 5 * i, 5); if (!y) break; cmp++; if (y == x) return false; if (++i == cap) i = 0; } memcpy(t + 5 * i, &x, 5); if (++cnt[s] * 100 > cap * 96) { fprintf(stderr, "table full\n"); exit(1); } return true; }
static void plain(vector<int8_t>& v, vector<int8_t>& k) { vector<int8_t> a, b; size_t n = v.size(); for (size_t i = 0; i < n; i++) { int w = v[i], c = k[(i + S) % n], d = k[(i + S + 1) % n], x = v[(i + 1) % n]; a.push_back(w); b.push_back(1 + (c == w) + (d == w)); if (d != w && d != x) a.push_back(d), b.push_back(1); } v.swap(a); k.swap(b); }
static inline int image(const W& x, int r, U o[4], bool& two) {      // the first 128 runs of the image; returns how many are known
    int m = r - S - 1; U V0 = x.p[0], V1 = x.p[1], k0 = x.p[2], k1 = x.p[3], a0 = k0 >> S, a1 = k1 >> S, c0 = k0 >> (S + 1), c1 = k1 >> (S + 1), n0 = V0 >> 1, n1 = V1 >> 1;
    U na = (a0 ^ V0) | (a1 ^ V1), nb = (c0 ^ V0) | (c1 ^ V1), ins = nb & ((c0 ^ n0) | (c1 ^ n1)), lo = ~(na ^ nb), hi = ~na | ~nb; two = u(ins) & 1; const u E = 0x5555555555555555ull, O = ~E; int n = 0; for (int i = 0; i < 4; i++) o[i] = 0;
    for (int s = 0; s < m && n < 128; s += 32) { int use = min(32, m - s); u cut = use == 32 ? ~0ull : (1ull << 2 * use) - 1, q = (E | _pdep_u64(u(ins >> s), O)) & cut;
        o[0] |= U(_pext_u64(_pdep_u64(u(V0 >> s), E) | _pdep_u64(u(c0 >> s), O), q)) << n; o[1] |= U(_pext_u64(_pdep_u64(u(V1 >> s), E) | _pdep_u64(u(c1 >> s), O), q)) << n; o[2] |= U(_pext_u64(_pdep_u64(u(lo >> s), E) | O, q)) << n; o[3] |= U(_pext_u64(_pdep_u64(u(hi >> s), E), q)) << n; n += _mm_popcnt_u64(q); }
    return n;
}
int main(int c, char** a) {
    S = atoi(a[1]); int r = atoi(a[2]); size_t base = atof(a[3]); int T = atoi(a[5]); cap = atof(a[6]) / P; double batch = atof(a[7]); vector<int8_t> v, k; for (char* p = a[4]; *p; p++) if (v.size() && v.back() == *p - '0') k.back()++; else v.push_back(*p - '0'), k.push_back(1);
    while (v.size() < base) plain(v, k); size_t n = v.size(); auto t0 = omp_get_wtime(), told = t0; U M = (U(1) << r) - 1; omp_set_num_threads(T);
    tab = (uint8_t*)mmap(0, cap * P * 5 + 8, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS | MAP_NORESERVE, -1, 0); madvise(tab, cap * P * 5, MADV_HUGEPAGE);
    vector<int> Q; for (int q = 20; q < r; q += 20) Q.push_back(q); vector<vector<unordered_set<u>>> part(T, vector<unordered_set<u>>(Q.size()));
    struct Buf { vector<W> w; vector<K> h; }; vector<vector<Buf>> buf(T, vector<Buf>(P)); vector<deque<Z>> pile(P); if (r > 112) return puts("r is at most 112"), 1; size_t unclear = 0, asked = 0, peak = 0; u cmp = 0;
    auto give = [&](vector<Buf>& b, const W& w) { K h = key(w, ~U(0)); Buf& q = b[h.a >> (64 - L)]; q.w.push_back(w); q.h.push_back(h); };
    auto look = [&]() {
        #pragma omp parallel for schedule(dynamic, 8) reduction(+ : asked, cmp)
        for (size_t s = 0; s < P; s++) { auto& mine = part[omp_get_thread_num()]; for (auto& b : buf) { Buf& x = b[s]; asked += x.h.size(); for (size_t i = 0; i < x.h.size(); i++) if (add(s, x.h[i], cmp)) { pile[s].push_back(pack(x.w[i])); for (size_t j = 0; j < Q.size(); j++) { K h = key(x.w[i], (U(1) << Q[j]) - 1); if (!(h.b & 4095)) mine[j].insert(h.a); } } x.w.clear(); x.h.clear(); } } };
    #pragma omp parallel for schedule(static)
    for (size_t i = 0; i < n; i++) { W w{}; for (int j = 0; j < r; j++) { size_t q = (i + j) % n; w.p[0] |= U(v[q] & 1) << j; w.p[1] |= U(v[q] >> 1) << j; w.p[2] |= U(k[q] & 1) << j; w.p[3] |= U(k[q] >> 1) << j; } give(buf[omp_get_thread_num()], w); }
    look();
    while (true) { size_t left = 0; for (auto& x : pile) left += x.size(); if (!left) break; peak = max(peak, left); double share = min(1.0, batch / left);
        #pragma omp parallel for schedule(dynamic, 8) reduction(+ : unclear)
        for (size_t z = 0; z < P; z++) { auto& b = buf[omp_get_thread_num()]; size_t take = min<size_t>(pile[z].size(), ceil(pile[z].size() * share)); for (; take; take--) { W w = unpack(pile[z].back()); pile[z].pop_back(); U o[4]; bool two; int m = image(w, r, o, two); for (int f = 0; f <= two; f++) { if (m - f < r) { unclear++; continue; } W y; for (int i = 0; i < 4; i++) y.p[i] = (o[i] >> f) & M; give(b, y); } }  }
        look(); if (omp_get_wtime() - told > 20) { told = omp_get_wtime(); size_t tot = 0; for (size_t x : cnt) tot += x; fprintf(stderr, "  %.0fs: %zu found, %zu waiting\n", told - t0, tot, left); } }
    size_t total = 0; for (size_t x : cnt) total += x; printf("S=%d r=%d start %s: %zu stretches | unclear %zu |", S, r, a[4], total, unclear);
    for (size_t j = 0; j < Q.size(); j++) { unordered_set<u> z; for (auto& p : part) z.insert(p[j].begin(), p[j].end()); printf(" %d:%zu", Q[j], z.size() * 4096); }
    ifstream f("/proc/self/status"); string l; string hw; while (getline(f, l)) if (l.rfind("VmHWM", 0) == 0) hw = l.substr(7); printf(" | mix-ups expected %.1g | largest pile %zu, table %.0f%% full | %.1fs, memory%s\n", cmp / 1.0995e12, peak, 100.0 * total / (cap * P), omp_get_wtime() - t0, hw.c_str());
}