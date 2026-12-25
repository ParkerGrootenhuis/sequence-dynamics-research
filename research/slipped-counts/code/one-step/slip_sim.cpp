// slip_sim.cpp -- slipped digits on a circle or on a line from "1", kept as runs.  [Empirical]
// Written for ONE_STEP.md.
//
// Build: g++ -O3 -march=native -DSYM8 -o slip_sim_c slip_sim.cpp   (circles, 1 byte per symbol)
//        g++ -O3 -march=native -o slip_sim slip_sim.cpp              (lines from 1: counts can exceed 255)
// Usage: slip_sim MODE S SEED MAXRUNS OUT [N0]
//   MODE  circle | line
//   S     slip >= 0;  S = -1: a fresh uniformly random slip at every step (circle only; the control)
//   N0    runs of the random starting circle (default 20000)
//   writes OUT.hist   one line per generation: t, runs, insertion share
//          OUT.jointG binary uint64[243*243]: counts of aligned 5-windows (c_i..c_i+4, v_i..v_i+4)
//                     at each of the last generations G = 0, 1, 2 (0 = last), symbols 1..3 only
//   env OFFSETS=D     OUT.offs: for d in [-D, D] the 3x3 tables of (k_y, v_{y+d}), (v_y, v_{y+d}),
//                     (k_y, k_{y+d}) at the last generation (run level), circle only; SUB=m uses every m-th y
//   env NOINS=1       OUT.noins: lengths of the stretches of gaps without insertion, last generation
//   env ANCESTRY=A    OUT.anc: aligned pairs (c_x, v_x) and triples (v_x, c_x+1, v_x+1), by the class
//                     q = m - s, where m is the distance of the parents of runs x and x+s (clipped to [-A, A])
//   env LASTSHIFT=s   measure the last generation with alignment s instead of S
// Aligned pair at position i: c_i = k_{i+S} (count of the run S places ahead), v_i = digit of run i.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <random>
#include <string>
using namespace std;

#ifdef SYM8
typedef uint8_t sym;
#else
typedef uint16_t sym;   // counts can exceed 255 near the left end of a line
#endif

static void measure_joint(const vector<sym>& c, const vector<sym>& v, size_t lo, size_t hi, bool circ,
                          vector<uint64_t>& tab) {
    // windows starting at i in [lo, hi); for the circle indices wrap
    size_t n = v.size();
    tab.assign(243 * 243, 0);
    for (size_t i = lo; i < hi; i++) {
        int ic = 0, iv = 0; bool ok = true;
        for (int m = 0; m < 5; m++) {
            size_t j = i + m; if (circ && j >= n) j -= n;
            if (j >= n) { ok = false; break; }
            sym a = c[j], b = v[j];
            if (a < 1 || a > 3 || b < 1 || b > 3) { ok = false; break; }
            ic = ic * 3 + (a - 1); iv = iv * 3 + (b - 1);
        }
        if (ok) tab[ic * 243 + iv]++;
    }
}

int main(int argc, char** argv) {
    if (argc < 6) { fprintf(stderr, "usage: slipsim circle|line S SEED MAXRUNS OUT [N0]\n"); return 2; }
    string mode = argv[1];
    long long S = atoll(argv[2]);
    int seed = atoi(argv[3]);
    double maxruns = atof(argv[4]);
    string out = argv[5];
    size_t N0 = argc > 6 ? (size_t)atof(argv[6]) : 20000;
    bool circ = mode == "circle";
    if (!circ && S < 0) { fprintf(stderr, "random slip only on a circle\n"); return 2; }
    long D = getenv("OFFSETS") ? atol(getenv("OFFSETS")) : -1;
    size_t SUB = getenv("SUB") ? atol(getenv("SUB")) : 1;
    mt19937_64 rng(seed * 1000003ULL + 12345);

    vector<sym> k, v;
    if (circ) {
        for (size_t i = 0; i < N0; i++) {
            int x;
            do x = 1 + rng() % 3; while ((!v.empty() && x == v.back()) || (i == N0 - 1 && x == v[0]));
            v.push_back(x); k.push_back(1 + rng() % 3);
        }
    } else { k.push_back(1); v.push_back(1); }

    FILE* fh = fopen((out + ".hist").c_str(), "w");
    vector<sym> c, nk, nv;
    vector<uint32_t> par, npar, pre;           // parent of each run (previous generation), insertion prefix sums
    bool anc = circ && getenv("ANCESTRY");
    long AM = anc ? atol(getenv("ANCESTRY")) : 0;
    int t = 0, G = 0;
    vector<double> sizes;
    for (;;) {
        size_t n = v.size();
        sizes.push_back(n);
        // aligned counts
        size_t s = 0;
        if (circ) s = S >= 0 ? (size_t)(S % (long long)n) : rng() % n;
        c.resize(n);
        if (circ) {
            for (size_t i = 0; i < n; i++) { size_t j = i + s; if (j >= n) j -= n; c[i] = k[j]; }
        } else {
            for (size_t i = 0; i < n; i++) c[i] = (i + S < n) ? k[i + S] : 0;   // 0 = no count
        }
        bool last = n >= maxruns;
        if (last && circ && getenv("LASTSHIFT")) {
            // measure the last generation with another alignment (the generation itself was made with slip S)
            s = (size_t)(atoll(getenv("LASTSHIFT")) % (long long)n);
            for (size_t i = 0; i < n; i++) { size_t j = i + s; if (j >= n) j -= n; c[i] = k[j]; }
        }
        // measurements at the last three generations (sizes grow by about 1.27)
        if (n * 1.27 * 1.27 * 1.02 >= maxruns) {
            int g = last ? 0 : (n * 1.27 * 1.02 >= maxruns ? 1 : 2);
            vector<uint64_t> tab;
            if (circ) measure_joint(c, v, 0, n, true, tab);
            else {
                size_t pairs = n > (size_t)S ? n - S : 0, margin = pairs / 100 + 2 * S + 10;
                if (pairs > 2 * margin + 5) measure_joint(c, v, margin, pairs - margin - 5, false, tab);
                else tab.assign(243 * 243, 0);
            }
            FILE* fj = fopen((out + ".joint" + to_string(g)).c_str(), "wb");
            fwrite(tab.data(), 8, tab.size(), fj); fclose(fj);
            G++;
        }
        if (last && D >= 0 && circ) {
            // run-level tables at offsets d (k and v of the runs, not the aligned c)
            FILE* fo = fopen((out + ".offs").c_str(), "w");
            for (long d = -D; d <= D; d++) {
                uint64_t a[9] = {0}, b[9] = {0}, e[9] = {0};
                long long dd = ((d % (long long)n) + n) % n;
                for (size_t y = 0; y < n; y += SUB) {
                    size_t z = y + dd; if (z >= n) z -= n;
                    a[(k[y] - 1) * 3 + v[z] - 1]++; b[(v[y] - 1) * 3 + v[z] - 1]++; e[(k[y] - 1) * 3 + k[z] - 1]++;
                }
                fprintf(fo, "%ld", d);
                for (int q = 0; q < 9; q++) fprintf(fo, " %llu", (unsigned long long)a[q]);
                for (int q = 0; q < 9; q++) fprintf(fo, " %llu", (unsigned long long)b[q]);
                for (int q = 0; q < 9; q++) fprintf(fo, " %llu", (unsigned long long)e[q]);
                fprintf(fo, "\n");
            }
            fclose(fo);
        }
        if (last && anc && par.size() == n) {
            // class m - S, where m = par(x+S) - par(x) is the distance of the parents of runs x and x+S
            // tables: single aligned pair (c_x, v_x) [9] and triple (v_x, c_{x+1}, v_{x+1}) [27]
            long W = 2 * AM + 1;
            vector<uint64_t> t1(W * 9, 0), t3(W * 27, 0);
            size_t np = pre.size() - 1;                 // runs in the previous generation
            for (size_t x = 0; x < n; x++) {
                size_t y = x + s; if (y >= n) y -= n;          // the shift used now (random for S = -1)
                long long m = (long long)par[y] - (long long)par[x];
                if (m < 0) m += np;                     // around the circle
                long cls = (long)(m - (long long)s); if (cls < -AM) cls = -AM; if (cls > AM) cls = AM;
                size_t x1 = x + 1 < n ? x + 1 : 0;
                t1[(cls + AM) * 9 + (c[x] - 1) * 3 + (v[x] - 1)]++;
                t3[(cls + AM) * 27 + (v[x] - 1) * 9 + (c[x1] - 1) * 3 + (v[x1] - 1)]++;
            }
            FILE* fa = fopen((out + ".anc").c_str(), "w");
            for (long q = 0; q < W; q++) {
                fprintf(fa, "%ld", q - AM);
                for (int i = 0; i < 9; i++) fprintf(fa, " %llu", (unsigned long long)t1[q * 9 + i]);
                for (int i = 0; i < 27; i++) fprintf(fa, " %llu", (unsigned long long)t3[q * 27 + i]);
                fprintf(fa, "\n");
            }
            fclose(fa);
        }
        if (last && circ && getenv("NOINS")) {
            // maximal stretches of gaps without insertion, at the last generation
            vector<uint64_t> h(4001, 0);
            size_t x0 = 0;
            while (x0 < n) { size_t j = x0 + 1 < n ? x0 + 1 : 0; if (c[j] != v[x0] && c[j] != v[j]) break; x0++; }
            size_t run = 0;
            for (size_t q = 1; q <= n; q++) {
                size_t x = (x0 + q) % n, j = x + 1 < n ? x + 1 : 0;
                bool insx = (c[j] != v[x] && c[j] != v[j]);
                if (insx) { h[run < 4000 ? run : 4000]++; run = 0; } else run++;
            }
            FILE* fq = fopen((out + ".noins").c_str(), "w");
            for (size_t L = 0; L <= 4000; L++) if (h[L]) fprintf(fq, "%zu %llu\n", L, (unsigned long long)h[L]);
            fclose(fq);
        }
        // one step
        size_t ins = 0;
        if (circ) {
            for (size_t i = 0; i < n; i++) {
                size_t j = i + 1 < n ? i + 1 : 0;
                ins += (c[j] != v[i] && c[j] != v[j]);
            }
            fprintf(fh, "%d %zu %.8f\n", t, n, (double)ins / n);
            if (last) break;
            nk.resize(n + ins); nv.resize(n + ins);
            bool keep = anc && (double)(n + ins) >= maxruns;
            if (keep) { npar.resize(n + ins); pre.assign(n + 1, 0); }
            size_t m = 0;
            for (size_t i = 0; i < n; i++) {
                size_t j = i + 1 < n ? i + 1 : 0;
                sym x = v[i], cn = c[j];
                if (keep) npar[m] = i;
                nk[m] = 1 + (c[i] == x) + (cn == x); nv[m] = x; m++;
                bool in = (cn != x && cn != v[j]);
                if (keep) pre[i + 1] = pre[i] + in;
                if (in) { if (keep) npar[m] = i; nk[m] = 1; nv[m] = cn; m++; }
            }
            if (keep) par.swap(npar);
        } else {
            // stream: first min(S,n) counts alone, then pairs (k_{j+S}, v_j), then the last digits alone
            nk.clear(); nv.clear(); nk.reserve(2 * n); nv.reserve(2 * n);
            auto emit = [&](sym x) {
                if (!nv.empty() && nv.back() == x) nk.back()++;
                else { nv.push_back(x); nk.push_back(1); }
            };
            size_t first = (size_t)S < n ? (size_t)S : n;
            for (size_t i = 0; i < first; i++) emit(k[i]);
            for (size_t j = 0; j + S < n; j++) { emit(k[j + S]); emit(v[j]); }
            for (size_t j = (n > (size_t)S ? n - S : 0); j < n; j++) emit(v[j]);
            // insertion share in the interior, for the record
            for (size_t i = 0; i + 1 + S < n; i++) ins += (c[i + 1] != v[i] && c[i + 1] != v[i + 1]);
            fprintf(fh, "%d %zu %.8f\n", t, n, n > (size_t)S + 1 ? (double)ins / (n - S - 1) : 0.0);
            if (last) break;
        }
        k.swap(nk); v.swap(nv);
        t++;
    }
    fclose(fh);
    int T = sizes.size() - 1;
    double g12 = T >= 12 ? pow(sizes[T] / sizes[T - 12], 1 / 12.) : 0, g24 = T >= 24 ? pow(sizes[T] / sizes[T - 24], 1 / 24.) : 0;
    printf("%s S=%lld seed %d: %d generations, %zu runs; growth %.6f (12) %.6f (24)\n", mode.c_str(), S, seed, T,
           (size_t)sizes[T], g12, g24);
    return 0;
}
