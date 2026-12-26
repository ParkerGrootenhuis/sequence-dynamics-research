// Slipped look-and-say on a circle: the longest stretch of runs that makes at most S + 1 extra runs in one step, in very long words.
// See ../../CLOSED_WALKS.md, "How long are the slow stretches?"  [Empirical]
//
// Usage: ./slow S START THREADS MARK...      for example ./slow 5 1232 16 1e10 1e11 1e12
// Needs BMI2:  g++ -O3 -march=native -fopenmp -std=c++17 -o slow slow.cpp
// Prints the length found after MARK runs, then how often the longest ones occurred. The word is made in pieces that are thrown away,
// with runs kept as bits, as in ../distinct/long_words.cpp.
#include <bits/stdc++.h>
#include <immintrin.h>
#include <omp.h>
using namespace std; typedef uint64_t u; typedef vector<u> P;
struct Row { P p[4]; size_t n = 0; };                          // v0 v1 k0 k1
static int S; static const size_t PAD = 24, CTX = 1024;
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
int main(int argc, char** argv) {
    S = atoi(argv[1]); int TH = atoi(argv[3]); vector<double> marks; for (int i = 4; i < argc; i++) marks.push_back(atof(argv[i])); vector<int8_t> v, k; for (char* p = argv[2]; *p; p++) if (v.size() && v.back() == *p - '0') k.back()++; else v.push_back(*p - '0'), k.push_back(1);
    double lam = 0; int tries = 0; while (v.size() < 2000000) { size_t a = v.size(); plain(v, k); lam = double(v.size()) / a; if (++tries > 400) { printf("S=%d start %s does not grow\n", S, argv[2]); return 0; } }
    mt19937_64 g(3); int after = 0; double tot = v.size(); while (tot < marks.back() * 1.3) tot *= lam, after++; size_t m = max<size_t>(16, 3e6 / pow(lam, after)), chunks = (v.size() + m - 1) / m, next = 0; vector<size_t> ord(chunks); iota(ord.begin(), ord.end(), 0); shuffle(ord.begin(), ord.end(), g);
    const int need = S + 2, HM = 1000; vector<vector<u>> hist(TH, vector<u>(HM + 1)); u total = 0; auto t0 = omp_get_wtime(); printf("S=%d start %s:", S, argv[2]);
    for (double mark : marks) {
        while (total < mark && next < chunks) { size_t hi = min(chunks, next + max<size_t>(TH, size_t((mark - total) / (m * pow(lam, after)) + 1)));
            #pragma omp parallel num_threads(TH) reduction(+ : total)
            { static thread_local Row a, b; auto& hh = hist[omp_get_thread_num()];
              #pragma omp for schedule(dynamic, 1)
              for (size_t c = next; c < hi; c++) { size_t s = ord[c] * m, e = min(m, v.size() - s); put(a, v, k, s, e + CTX); for (int t = 0; t < after; t++) { e = step(a, b, e); swap(a, b); a.n = min(a.n, e + CTX); }
                const u *v0 = a.p[0].data(), *v1 = a.p[1].data(), *k0 = a.p[2].data(), *k1 = a.p[3].data(); size_t lim = a.n - S - 2; size_t ring[64]; size_t cnt = 0;
                for (size_t w = 0; w * 64 < lim; w++) { u V0 = v0[w], V1 = v1[w], c0 = at(k0, w, S + 1), c1 = at(k1, w, S + 1), n0 = at(v0, w, 1), n1 = at(v1, w, 1), ins = ((c0 ^ V0) | (c1 ^ V1)) & ((c0 ^ n0) | (c1 ^ n1));
                    for (; ins; ins &= ins - 1) { size_t p = w * 64 + _tzcnt_u64(ins); if (p >= lim) break; if (cnt >= size_t(need)) { size_t q = ring[(cnt - need) & 63]; if (q < e) hh[min<size_t>(HM, p - q - 1)]++; } ring[cnt++ & 63] = p; } }
                total += e; } }
            next = hi; }
        int top = 0; for (auto& h : hist) for (int i = 0; i <= HM; i++) if (h[i]) top = max(top, i); printf("  %.0e: %d", double(total), top); fflush(stdout); if (next >= chunks) break; }
    vector<u> h(HM + 1); for (auto& x : hist) for (int i = 0; i <= HM; i++) h[i] += x[i]; int top = HM; while (top && !h[top]) top--; printf("  | longest ones:"); for (int i = max(0, top - 7); i <= top; i++) printf(" %d:%llu", i, (unsigned long long)h[i]); printf("  | %.0fs\n", omp_get_wtime() - t0);
}