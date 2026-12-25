// slip_fast.cpp -- slip S on a circle, fast. Written from the rule; shares no code with slip_sim.cpp.  [Empirical]
//   slip_fast test                          run-level step against the literal symbol-level rule
//   slip_fast growth S SEED NRUNS N0        fixed slip from a random circle: prints log-sizes of the last 25 generations
//   slip_fast build S SEED NA NMAX N0       random slip up to NA runs, then slip S: match excess after 0,1,..NMAX steps
//   slip_fast apart S SEED NA N0            random slip up to NA runs, then one step of slip S and, for comparison, one of a random
//                                           slip: direct effect (1e-5) split by I = distance of the two old runs, I = 0..14; total
// S = -1 in growth mode: a fresh uniformly random slip at every step (control).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;
typedef uint8_t u8; typedef vector<u8> Row;
struct Rng { uint64_t s; uint64_t next() { uint64_t z = (s += 0x9e3779b97f4a7c15ULL); z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
             uint64_t below(uint64_t n) { return (uint64_t)(((__uint128_t)next() * n) >> 64); } };
struct Circle { Row k, v; };
static Row nk, nv, ext;
// one step with slip s (any s >= 0): returns the number of insertions
static size_t step(Circle& w, size_t s) {
    const size_t n = w.v.size(); s %= n;
    ext.resize(n + 1);                                       // counts written before the digits, one wrapped place
    copy(w.k.begin() + s, w.k.end(), ext.begin()); copy(w.k.begin(), w.k.begin() + s, ext.begin() + (n - s)); ext[n] = ext[0];
    nk.resize(2 * n + 2); nv.resize(2 * n + 2);
    const u8 first = w.v[0]; w.v.push_back(first);
    const u8 *c = ext.data(), *v = w.v.data(); u8 *a = nk.data(), *b = nv.data(); size_t m = 0;
    for (size_t i = 0; i < n; i++) {
        const u8 x = v[i], cn = c[i + 1];
        a[m] = 1 + (c[i] == x) + (cn == x); b[m] = x; a[m + 1] = 1; b[m + 1] = cn;
        m += 1 + ((cn != x) & (cn != v[i + 1]));
    }
    w.k.assign(a, a + m); w.v.assign(b, b + m);
    return m - n;
}
static Circle random_circle(Rng& r, size_t n) {
    Circle w;
    for (;;) { w.k.clear(); w.v.clear();
        for (size_t i = 0; i < n; i++) { u8 x; do x = 1 + r.below(3); while (i && x == w.v.back()); w.v.push_back(x); w.k.push_back(1 + r.below(3)); }
        if (w.v[0] != w.v.back()) return w; }
}
// excess of matches: P(k_{y} = v_{y-d}) - sum_a P(k=a)P(v=a)
static double excess(const Circle& w, size_t d) {
    const size_t n = w.v.size(); d %= n; uint64_t h[4] = {0}, g[4] = {0}, e = 0;
    const u8 *k = w.k.data(), *v = w.v.data();
    for (size_t i = 0; i < n; i++) { h[k[i]]++; g[v[i]]++; }
    for (size_t i = 0; i + d < n; i++) e += k[i + d] == v[i];
    for (size_t i = n - d; i < n; i++) e += k[i + d - n] == v[i];
    double p = 0; for (int x = 1; x <= 3; x++) p += (double)h[x] / n * ((double)g[x] / n);
    return (double)e / n - p;
}
// ---- the literal rule: symbols on a circle, runs read off, count of run i+S written before digit of run i
typedef vector<int> Word;
static void runs_of(const Word& w, Word& k, Word& v) {
    k.clear(); v.clear(); size_t n = w.size(), a = 0;
    while (a < n && w[a] == w[(a + n - 1) % n]) a++;          // start at the beginning of a run
    for (size_t i = 0; i < n; i++) { int x = w[(a + i) % n]; if (i && x == v.back()) k.back()++; else { v.push_back(x); k.push_back(1); } }
}
static int test() {
    Rng r{12345}; long bad = 0, cases = 0;
    for (int t = 0; t < 4000; t++) {
        size_t n = 2 + r.below(40); Circle w = random_circle(r, n); size_t S = r.below(100);
        Word word; for (size_t i = 0; i < n; i++) for (int j = 0; j < w.k[i]; j++) word.push_back(w.v[i]);
        for (int g = 0; g < 6; g++) {
            Word k, v; runs_of(word, k, v); size_t q = v.size(); Word next;
            for (size_t i = 0; i < q; i++) { next.push_back(k[(i + S) % q]); next.push_back(v[i]); }
            step(w, S); runs_of(next, k, v); cases++;
            bool same = k.size() == w.k.size(); if (same) { same = false;       // equal as circles: some rotation agrees
                for (size_t z = 0; z < k.size() && !same; z++) { bool ok = true; for (size_t i = 0; i < k.size() && ok; i++) ok = k[(i + z) % k.size()] == w.k[i] && v[(i + z) % k.size()] == w.v[i]; same = ok; } }
            bad += !same; word = next;
        }
    }
    printf("%ld steps on random circles, slips 0 to 99: %s\n", cases, bad ? "DIFFER" : "run-level step equals the literal rule"); return bad != 0;
}
// law of (digit of run y, digit of run y+1, count of run y+S+1) after one step, split by the number I of inserted runs among y+1..y+S
static const int CL = 64;
static void split(const Circle& old, size_t slip, size_t S, vector<double>& T) {
    Circle w = old; step(w, slip); const size_t n = w.v.size();
    Row f(n); size_t m = 0;                                     // f = 1: an inserted run
    for (size_t i = 0; i < old.v.size(); i++) {
        const u8 x = ext[i + 1], next = old.v[i + 1 < old.v.size() ? i + 1 : 0];
        f[m++] = 0; if (x != old.v[i] && x != next) f[m++] = 1;
    }
    vector<uint64_t> h((size_t)CL * 27, 0); size_t I = 0; for (size_t j = 1; j <= S; j++) I += f[j % n];
    for (size_t y = 0; y < n; y++) {
        const size_t e = y + S + 1 < n ? y + S + 1 : y + S + 1 - n, y1 = y + 1 < n ? y + 1 : 0;
        h[min(I, (size_t)CL - 1) * 27 + (w.v[y] - 1) * 9 + (w.v[y1] - 1) * 3 + w.k[e] - 1]++;
        I += f[e]; I -= f[y1];
    }
    T.resize(h.size()); for (size_t i = 0; i < h.size(); i++) T[i] = (double)h[i] / n;
}
static double insertion_excess(const double* J) {               // chance of an insertion minus its value for independent rows
    double a[9] = {0}, b[3] = {0}, m = 0, r = 0;
    for (int i = 0; i < 27; i++) { a[i / 3] += J[i]; b[i % 3] += J[i]; m += J[i]; }
    for (int i = 0; i < 27; i++) if (i % 3 != i / 9 && i % 3 != i / 3 % 3) r += J[i] - a[i / 3] * b[i % 3] / m;
    return r;
}
int main(int argc, char** argv) {
    string mode = argc > 1 ? argv[1] : "test";
    if (mode == "test") return test();
    long S = atol(argv[2]); Rng r{(uint64_t)atoll(argv[3]) * 7919 + 104729}; for (int i = 0; i < 10; i++) r.next();
    if (mode == "growth") {
        size_t N = (size_t)atof(argv[4]), N0 = (size_t)atof(argv[5]); Circle w = random_circle(r, N0); vector<double> L;
        for (;;) { L.push_back(log((double)w.v.size())); if (w.v.size() >= N) break; step(w, S >= 0 ? (size_t)S : r.below(w.v.size())); }
        printf("%ld %s", S, argv[3]); for (size_t i = L.size() - 25; i < L.size(); i++) printf(" %.12f", L[i]);
        printf(" %.4e %.4e\n", excess(w, S >= 0 ? S : r.below(w.v.size())), excess(w, S >= 0 ? S + 1 : r.below(w.v.size())));
    } else if (mode == "apart") {
        size_t NA = (size_t)atof(argv[4]), N0 = (size_t)atof(argv[5]); Circle w = random_circle(r, N0); vector<double> A, B;
        while (w.v.size() < NA) step(w, r.below(w.v.size()));
        split(w, S, S, A); split(w, r.below(w.v.size()), S, B);
        double J0[27] = {0}, J[27]; for (int i = 0; i < CL * 27; i++) J0[i % 27] += B[i];
        const double none = insertion_excess(J0); printf("%ld %s", S, argv[3]);
        for (int c = 0; c < 15; c++) { for (int i = 0; i < 27; i++) J[i] = J0[i] + A[c * 27 + i] - B[c * 27 + i]; printf(" %.3f", (insertion_excess(J) - none) * 1e5); }
        fill(J, J + 27, 0.0);
        for (int i = 0; i < CL * 27; i++) J[i % 27] += A[i];
        printf(" %.3f\n", (insertion_excess(J) - none) * 1e5);
    } else {
        size_t NA = (size_t)atof(argv[4]), N0 = (size_t)atof(argv[6]); int nmax = atoi(argv[5]); Circle w = random_circle(r, N0);
        while (w.v.size() < NA) step(w, r.below(w.v.size()));
        printf("%ld %s", S, argv[3]);
        for (int j = 0;; j++) { printf(" %zu %.5e %.5e", w.v.size(), excess(w, S), excess(w, S + 1)); if (j == nmax) break; step(w, S); }
        printf("\n");
    }
}
