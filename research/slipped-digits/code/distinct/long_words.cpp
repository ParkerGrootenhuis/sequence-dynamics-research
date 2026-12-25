// Slipped look-and-say on a circle from 102: how many different stretches of R1 and of R2 runs occur in very long words.  [Empirical]
//
// Usage: ./long_words check                       compares the bit version with a plain program
//        ./long_words S J R1 R2 THREADS MARK...   counts after MARK runs, for example 4 12 28 40 16 1e10 1e11
// Needs AVX-512 with VBMI2 (such as Zen 4):  g++ -O3 -march=native -fopenmp -std=c++17 -o long_words long_words.cpp
//
// The word is made in pieces that are thrown away. Runs are kept as bits, two for the digit and two for the length. Only stretches of
// one class in 2^J are counted, and the number is multiplied by 2^J. The class depends on the stretch alone (J parities of its bits),
// so a stretch that is kept is kept wherever it occurs.
#include <bits/stdc++.h>
#include <immintrin.h>
#include <omp.h>
using namespace std; typedef uint64_t u; typedef vector<u> P;
struct Row { P p[4]; size_t n = 0; };                          // v0 v1 k0 k1
static int S; static const size_t PAD = 24, CTX = 256;
static inline u at(const u* a, size_t w, int s) { return s ? a[w] >> s | a[w + 1] << (64 - s) : a[w]; }
static size_t step(const Row& x, Row& y, size_t e) {           // returns the image of position e
    size_t n = x.n - S - 1, W = (n + 63) / 64, out = 0, img = 0; const u *v0 = x.p[0].data(), *v1 = x.p[1].data(), *k0 = x.p[2].data(), *k1 = x.p[3].data();
    for (auto& q : y.p) if (q.size() < 2 * W + PAD) q.resize(2 * W + PAD + 1024);
    u *o0 = y.p[0].data(), *o1 = y.p[1].data(), *o2 = y.p[2].data(), *o3 = y.p[3].data(), b0 = 0, b1 = 0, b2 = 0, b3 = 0; int pos = 0; size_t z = 0; const u E = 0x5555555555555555ull, O = ~E;
    for (size_t w = 0; w < W; w++) {
        u V0 = v0[w], V1 = v1[w], a0 = at(k0, w, S), a1 = at(k1, w, S), c0 = at(k0, w, S + 1), c1 = at(k1, w, S + 1), n0 = at(v0, w, 1), n1 = at(v1, w, 1);
        u a = ~((a0 ^ V0) | (a1 ^ V1)), b = ~((c0 ^ V0) | (c1 ^ V1)), ins = ((c0 ^ V0) | (c1 ^ V1)) & ((c0 ^ n0) | (c1 ^ n1)), lo = ~(a ^ b), hi = a | b;
        if (e >> 6 == w) img = out + (e & 63) + _mm_popcnt_u64(ins & ((1ull << (e & 63)) - 1));
        int left = min<size_t>(64, n - w * 64);
        for (int h = 0; h < 2; h++) {
            if (h * 32 >= left) break; int use = min(32, left - h * 32); u cut = use == 32 ? ~0ull : (1ull << 2 * use) - 1;
            u m = (E | _pdep_u64(ins >> 32 * h, O)) & cut; int c = _mm_popcnt_u64(m); out += c;
            u r0 = _pext_u64(_pdep_u64(V0 >> 32 * h, E) | _pdep_u64(c0 >> 32 * h, O), m), r1 = _pext_u64(_pdep_u64(V1 >> 32 * h, E) | _pdep_u64(c1 >> 32 * h, O), m), r2 = _pext_u64(_pdep_u64(lo >> 32 * h, E) | O, m), r3 = _pext_u64(_pdep_u64(hi >> 32 * h, E), m);
            b0 |= r0 << pos; b1 |= r1 << pos; b2 |= r2 << pos; b3 |= r3 << pos;
            if (pos + c >= 64) { o0[z] = b0; o1[z] = b1; o2[z] = b2; o3[z] = b3; z++; int s = 64 - pos; if (s == 64) b0 = b1 = b2 = b3 = 0; else b0 = r0 >> s, b1 = r1 >> s, b2 = r2 >> s, b3 = r3 >> s; pos += c - 64; } else pos += c;
        }
    }
    o0[z] = b0; o1[z] = b1; o2[z] = b2; o3[z] = b3; for (size_t i = 1; i < PAD; i++) o0[z + i] = o1[z + i] = o2[z + i] = o3[z + i] = 0;
    y.n = out; return img;
}
static void put(Row& r, const vector<int8_t>& v, const vector<int8_t>& k, size_t a, size_t n) { r.n = n; for (auto& q : r.p) q.assign(n / 64 + PAD, 0); for (size_t i = 0; i < n; i++) { size_t j = (a + i) % v.size(); u f[4] = {u(v[j] & 1), u(v[j] >> 1), u(k[j] & 1), u(k[j] >> 1)}; for (int t = 0; t < 4; t++) r.p[t][i >> 6] |= f[t] << (i & 63); } }
static void plain(vector<int8_t>& v, vector<int8_t>& k) {      // one step on the circle
    vector<int8_t> a, b; size_t n = v.size(); a.reserve(2 * n); b.reserve(2 * n);
    for (size_t i = 0; i < n; i++) { int w = v[i], c = k[(i + S) % n], d = k[(i + S + 1) % n], x = v[(i + 1) % n]; a.push_back(w); b.push_back(1 + (c == w) + (d == w)); if (d != w && d != x) a.push_back(d), b.push_back(1); }
    v.swap(a); k.swap(b);
}
struct Set { vector<u> t; size_t n = 0; Set() : t(1 << 12, 0) {} bool add(u x) { x |= !x; size_t m = t.size() - 1, i = x & m; while (t[i]) { if (t[i] == x) return false; i = (i + 1) & m; } t[i] = x; if (++n * 2 > t.size()) { vector<u> o(t.size() * 2, 0); o.swap(t); n = 0; for (u y : o) if (y) add(y); } return true; } };
static int J; static const int T = 12; struct Fn { int p[20][T], o[20][T]; int r; } fn[2];
static inline u mix(u x) { x ^= x >> 32; x *= 0xD6E8FEB86659FD93ull; x ^= x >> 32; x *= 0xD6E8FEB86659FD93ull; return x ^ x >> 32; }
static void scan(const Row& x, size_t e, const Fn& f, Set& set, u& hits) {
    u M = (1ull << f.r) - 1; __m512i one = _mm512_set1_epi64(1); (void)one;
    for (size_t w = 0; w * 64 < e; w += 8) {
        __m512i keep = _mm512_set1_epi64(-1);
        for (int j = 0; j < J; j++) { __m512i s = _mm512_setzero_si512(); for (int t = 0; t < T; t++) { const u* q = x.p[f.p[j][t]].data() + w; s = _mm512_xor_si512(s, _mm512_shrdv_epi64(_mm512_loadu_si512(q), _mm512_loadu_si512(q + 1), _mm512_set1_epi64(f.o[j][t]))); } keep = _mm512_andnot_si512(s, keep); if ((j & 3) == 3 && !_mm512_test_epi64_mask(keep, keep)) break; }
        alignas(64) u g[8]; _mm512_store_si512(g, keep);
        for (int i = 0; i < 8; i++) for (u b = g[i]; b; b &= b - 1) { size_t q = (w + i) * 64 + _tzcnt_u64(b); if (q >= e) break; u h = 0x9E3779B97F4A7C15ull; for (auto& p : x.p) h = mix(h ^ (at(p.data(), q >> 6, q & 63) & M)) + 0x632BE59BD9B4E019ull; hits++; set.add(mix(h)); }
    }
}
int main(int argc, char** argv) {
    if (string(argv[1]) == "check") {
        for (S = 0; S < 7; S++) { vector<int8_t> v{1, 0, 2, 1, 3}, k{1, 1, 2, 1, 1}; if (S == 0) k = {1, 1, 1, 1, 1}; while (v.size() < 60000) {
            Row a, b, c; size_t n = v.size(); put(a, v, k, 0, n + CTX); size_t e = step(a, b, n); plain(v, k); if (e != v.size()) { printf("BAD length S=%d\n", S); return 1; } put(c, v, k, 0, e); for (int t = 0; t < 4; t++) for (size_t i = 0; i < e; i++) if ((b.p[t][i >> 6] ^ c.p[t][i >> 6]) >> (i & 63) & 1) { printf("BAD S=%d\n", S); return 1; } } }
        puts("bit steps agree with the plain rule for S = 0..6"); return 0; }
    S = atoi(argv[1]); J = atoi(argv[2]); fn[0].r = atoi(argv[3]); fn[1].r = atoi(argv[4]); int TH = atoi(argv[5]); vector<double> marks; for (int i = 6; i < argc; i++) marks.push_back(atof(argv[i]));
    mt19937_64 g(11); for (auto& f : fn) for (int j = 0; j < 20; j++) for (int t = 0; t < T; t++) f.p[j][t] = g() % 4, f.o[j][t] = t < 1 ? 0 : t < 2 ? f.r - 1 : g() % f.r;
    vector<int8_t> v{1, 0, 2}, k{1, 1, 1}; double lam = 0; const size_t BASE = marks.back() < 3e8 ? 200000 : 20000000; while (v.size() < BASE) { size_t a = v.size(); plain(v, k); lam = double(v.size()) / a; }
    int after = 0; double tot = v.size(); while (tot < marks.back() * 1.02) tot *= lam, after++;
    size_t m = max<size_t>(16, 3e6 / pow(lam, after)), chunks = (v.size() + m - 1) / m, next = 0; vector<array<Set, 2>> sets(TH); u total = 0; vector<u> hits(TH); auto t0 = chrono::steady_clock::now(); double gen = 0, cnt = 0;
    printf("S=%d base %zu runs, growth %.5f, %d more steps, pieces of %zu runs, 1 stretch in %d kept\n", S, v.size(), lam, after, m, 1 << J); fflush(stdout);
    for (double mark : marks) {
        while (total < mark && next < chunks) {
            size_t batch = max<size_t>(TH, min<double>(chunks - next, (mark - total) / (m * pow(lam, after)) + 1)), hi = min(chunks, next + batch);
            #pragma omp parallel num_threads(TH) reduction(+ : total, gen, cnt)
            { static thread_local Row a, b; int id = omp_get_thread_num();
              #pragma omp for schedule(dynamic, 1)
              for (size_t c = next; c < hi; c++) { double q0 = omp_get_wtime(); size_t s = c * m, e = min(m, v.size() - s); put(a, v, k, s, e + CTX); for (int t = 0; t < after; t++) { e = step(a, b, e); swap(a, b); a.n = min(a.n, e + CTX); } double q1 = omp_get_wtime(); for (int f = 0; f < 2; f++) scan(a, e, fn[f], sets[id][f], hits[id]); total += e; gen += q1 - q0; cnt += omp_get_wtime() - q1; } }
            next = hi; }
        double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count(); size_t d[2]; for (int f = 0; f < 2; f++) { Set all; for (auto& s : sets) for (u x : s[f].t) if (x) all.add(x); d[f] = all.n << J; }
        printf("runs %.4g  %d:%zu %d:%zu  new per run %.0f  | %.1f s, %.2f billion runs/s, making %.0f%% of the work\n", double(total), fn[0].r, d[0], fn[1].r, d[1], (double(d[1]) - double(d[0])) / (fn[1].r - fn[0].r), el, total / el / 1e9, 100 * gen / (gen + cnt)); fflush(stdout);
        if (next >= chunks) break; }
}