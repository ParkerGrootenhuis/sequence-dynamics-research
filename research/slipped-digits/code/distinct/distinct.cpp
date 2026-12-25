// Slipped look-and-say on a circle: the list of all different stretches of r <= 124 runs that ever occur, without making the words.
//
// Usage: ./distinct S r BASE START      for example ./distinct 1 60 1e5 132      (START in the symbols 0 to 3, no run longer than 3)
// Needs a processor with BMI2:  g++ -O3 -mbmi2 -mpopcnt -std=c++17 -o distinct distinct.cpp
//
// 1. Grow the word from START until it has BASE runs, and list its stretches.
// 2. Apply the rule to each stretch on the list once. A new stretch that begins with a run made by old run i is read off the old
//    stretch that begins at i, if that one is long enough to determine all of it. Otherwise the case is counted as "unclear".
// 3. Stop when nothing new appears.
// If no case is unclear, the list holds every stretch of every later word. Stretches are compared by 64-bit fingerprints.
// Also printed: how many different first q runs the list has (q = 20, 40, ...), estimated from 1 in 8 of them.
//
// Runs are kept as bits: digit and length take two bits each, one bit in each of four words. With counts c = k[i+S], d = k[i+S+1],
// old run i of digit w makes a run of w of length 1 + (c = w) + (d = w), and then a single d if d differs from w and from the next digit.
#include <bits/stdc++.h>
#include <immintrin.h>
using namespace std; typedef uint64_t u; typedef unsigned __int128 U; struct W { U p[4]; };
static int S; static inline u mix(u x) { x ^= x >> 32; x *= 0xD6E8FEB86659FD93ull; x ^= x >> 32; x *= 0xD6E8FEB86659FD93ull; return x ^ x >> 32; }
static u key(const W& w, U M) { u h = 0x9E3779B97F4A7C15ull; for (U p : w.p) { p &= M; h = mix(h ^ u(p)) + 0x632BE59BD9B4E019ull; h = mix(h ^ u(p >> 64)) + 0x2545F4914F6CDD1Dull; } return h | !h; }
struct Set { vector<u> t; size_t n = 0; Set() : t(1 << 16, 0) {} bool add(u x) { size_t m = t.size() - 1, i = (x >> 5) & m; while (t[i]) { if (t[i] == x) return false; i = (i + 1) & m; } t[i] = x; if (++n * 10 > t.size() * 8) { vector<u> o(t.size() * 2, 0); o.swap(t); n = 0; for (u y : o) if (y) add(y); } return true; } };
static void plain(vector<int8_t>& v, vector<int8_t>& k) { vector<int8_t> a, b; size_t n = v.size(); for (size_t i = 0; i < n; i++) { int w = v[i], c = k[(i + S) % n], d = k[(i + S + 1) % n], x = v[(i + 1) % n]; a.push_back(w); b.push_back(1 + (c == w) + (d == w)); if (d != w && d != x) a.push_back(d), b.push_back(1); } v.swap(a); k.swap(b); }
static inline int image(const W& x, int r, U o[4], bool& two) {      // the first 128 runs of the image; returns how many are known
    int m = r - S - 1; U V0 = x.p[0], V1 = x.p[1], k0 = x.p[2], k1 = x.p[3], a0 = k0 >> S, a1 = k1 >> S, c0 = k0 >> (S + 1), c1 = k1 >> (S + 1), n0 = V0 >> 1, n1 = V1 >> 1;
    U na = (a0 ^ V0) | (a1 ^ V1), nb = (c0 ^ V0) | (c1 ^ V1), ins = nb & ((c0 ^ n0) | (c1 ^ n1)), lo = ~(na ^ nb), hi = ~na | ~nb; two = u(ins) & 1; const u E = 0x5555555555555555ull, O = ~E; int n = 0; for (int i = 0; i < 4; i++) o[i] = 0;
    for (int s = 0; s < m && n < 128; s += 32) { int use = min(32, m - s); u cut = use == 32 ? ~0ull : (1ull << 2 * use) - 1, q = (E | _pdep_u64(u(ins >> s), O)) & cut;
        o[0] |= U(_pext_u64(_pdep_u64(u(V0 >> s), E) | _pdep_u64(u(c0 >> s), O), q)) << n; o[1] |= U(_pext_u64(_pdep_u64(u(V1 >> s), E) | _pdep_u64(u(c1 >> s), O), q)) << n; o[2] |= U(_pext_u64(_pdep_u64(u(lo >> s), E) | O, q)) << n; o[3] |= U(_pext_u64(_pdep_u64(u(hi >> s), E), q)) << n; n += _mm_popcnt_u64(q); }
    return n;
}
int main(int c, char** a) {
    S = atoi(a[1]); int r = atoi(a[2]); size_t base = atof(a[3]); vector<int8_t> v, k; for (char* p = a[4]; *p; p++) if (v.size() && v.back() == *p - '0') k.back()++; else v.push_back(*p - '0'), k.push_back(1);
    while (v.size() < base) plain(v, k); size_t n = v.size(); auto t0 = chrono::steady_clock::now();
    U M = (U(1) << r) - 1; Set s; vector<int> Q; for (int q = 20; q < r; q += 20) Q.push_back(q); vector<Set> part(Q.size()); vector<W> now, next;
    auto give = [&](const W& w, vector<W>& q) { if (s.add(key(w, M))) { q.push_back(w); for (size_t i = 0; i < Q.size(); i++) { u h = key(w, (U(1) << Q[i]) - 1); if (!(h & 7)) part[i].add(h); } } };
    for (size_t i = 0; i < n; i++) { W w{}; for (int j = 0; j < r; j++) { size_t q = (i + j) % n; w.p[0] |= U(v[q] & 1) << j; w.p[1] |= U(v[q] >> 1) << j; w.p[2] |= U(k[q] & 1) << j; w.p[3] |= U(k[q] >> 1) << j; } give(w, now); }
    size_t start = s.n, sh = 0; int gen = 0, need = 0, least = 999;
    while (now.size()) { next.clear(); for (auto& w : now) { U o[4]; bool two; int m = image(w, r, o, two); for (int f = 0; f <= two; f++) { least = min(least, m - f - r); if (m - f < r) { sh++; need = max(need, r - m + f); continue; } W z; for (int i = 0; i < 4; i++) z.p[i] = (o[i] >> f) & M; give(z, next); } } now.swap(next); gen++; if (s.n > 420000000) { puts("too many"); break; } }
    printf("S=%d r=%d start %s: %zu runs, %zu stretches | closed after %d steps: %zu | unclear %zu, by at most %d, spare at least %d |", S, r, a[4], n, start, gen, s.n, sh, need, least); for (size_t i = 0; i < Q.size(); i++) printf(" %d:%zu", Q[i], part[i].n * 8); printf(" | %.1fs\n", chrono::duration<double>(chrono::steady_clock::now() - t0).count());
}