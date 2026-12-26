// The endless-source sandpile, one bit per square and plane, so 64 or 512 squares at a time.  [Empirical]
//     g++ -O3 -march=native -std=c++20 -pthread -o rings rings.cpp;  ./rings N THREADS OUT [fine]
// N = 2000 takes 3 minutes with 8 threads and AVX-512 (VBMI2); without it a plain loop is used. Writes for every ring n
//   OUT.rings.tsv    step a(n), grains outside the source, their kernel sum (4 a(n) by the exact identity), the depth to which the axis counts
//                    follow the edge formula, whether the formula holds for 10 rows and |y| <= 10, and the gateway as in gateway.cpp: most
//                    common position since the last ring, share of the time there, mean position, share of the time with a gateway
//   OUT.regions.bin  the kernel sum split over the 43 x 7 windows of regions.cpp, as doubles
//   with "fine", from ring 100: OUT.f<n>, the same over windows of 0.01 n (110 x 110 floats, folded at the diagonal), and pictures OUT.p<n>
// One quarter of the board is kept: a0, a1 are the grains mod 4, T says 4 or more, so T is also what topples next.
#ifdef __x86_64__
#include <immintrin.h>
#else
#define _mm_pause()
#endif
#include <atomic>
#include <bits/stdc++.h>
#include <future>
#include <pthread.h>
using namespace std; typedef uint64_t u;
static FILE* make(const string& name, const char* mode) { FILE* f = fopen(name.c_str(), mode); if (!f) { fprintf(stderr, "cannot write %s (does the folder exist?)\n", name.c_str()); _Exit(1); } return f; }
#if defined(__AVX512VBMI2__) && defined(__AVX512F__)
#define WIDE
typedef __m512i V;
#endif
 static int Nn, W, H; static u *A0, *A1, *T[2];   // W: 64-bit words in a row; rows -1 .. H-2
static u* row(u* p, int y) { return p + size_t(y + 1) * W + 8; }
struct Barrier { atomic<int> left; atomic<int> phase{0}; int n; Barrier(int n) : left(n), n(n) {} void wait() { int p = phase.load(memory_order_relaxed); if (left.fetch_sub(1, memory_order_acq_rel) == 1) { left.store(n, memory_order_relaxed); phase.store(p + 1, memory_order_release); } else while (phase.load(memory_order_acquire) == p) _mm_pause(); } };
static void rows(const u* t, u* z, int from, int to, int nv) { for (int y = from; y < to; y++) { const u *c = row((u*)t, y), *up = c - W, *dn = c + W; if (!y) up = dn; u *a0 = row(A0, y), *a1 = row(A1, y), *o = row(z, y); const_cast<u*>(c)[-1] = c[0] << 62;        // square -1 is square 1
#ifdef WIDE
        for (int i = 0; i < nv * 8; i += 8) { V m = _mm512_loadu_si512(c + i), l = _mm512_shldi_epi64(m, _mm512_loadu_si512(c + i - 1), 1), r = _mm512_shrdi_epi64(m, _mm512_loadu_si512(c + i + 1), 1), U = _mm512_loadu_si512(up + i), D = _mm512_loadu_si512(dn + i), x = _mm512_loadu_si512(a0 + i), y1 = _mm512_loadu_si512(a1 + i);
            V s = _mm512_ternarylogic_epi64(U, D, l, 0x96), c1 = _mm512_ternarylogic_epi64(U, D, l, 0xE8), n0 = _mm512_ternarylogic_epi64(s, r, x, 0x96), c2 = _mm512_ternarylogic_epi64(s, r, x, 0xE8); _mm512_storeu_si512(a0 + i, n0); _mm512_storeu_si512(a1 + i, _mm512_ternarylogic_epi64(c1, c2, y1, 0x96)); _mm512_storeu_si512(o + i, _mm512_ternarylogic_epi64(c1, c2, y1, 0xE8)); }
#else
        for (int i = 0; i < nv * 8; i++) { u l = c[i] << 1 | c[i - 1] >> 63, r = c[i] >> 1 | c[i + 1] << 63, U = up[i], D = dn[i], s = U ^ D ^ l, c1 = (U & D) | (l & (U | D)), n0 = s ^ r ^ a0[i], c2 = (s & r) | (a0[i] & (s | r)), y1 = a1[i]; a0[i] = n0; a1[i] = c1 ^ c2 ^ y1; o[i] = (c1 & c2) | (y1 & (c1 | c2)); }
#endif
    } }
static const int NR = 43, NA = 7; static vector<float> K, RR, TH;
struct Snap { int r; long step; vector<u> a0, a1, t; };
static const int FG = 110; static bool FINE = false; static string OUTN;
static array<double, NR * NA + 2> measure(const Snap& q) { vector<float> fg(FINE ? FG * FG : 0, 0); array<double, NR * NA + 2> S{}; double N = 0, M = 0; int r = q.r; for (int y = 0; y <= r; y++) { const u *a = row((u*)q.a0.data(), y), *b = row((u*)q.a1.data(), y), *t = row((u*)q.t.data(), y); for (int x = 0; x <= r; x++) { int s = (a[x >> 6] >> (x & 63) & 1) + 2 * (b[x >> 6] >> (x & 63) & 1) + 4 * (t[x >> 6] >> (x & 63) & 1); if (!s || (!x && !y)) continue; size_t i = size_t(y) * (Nn + 1) + x; double g = (x ? 2 : 1) * (y ? 2 : 1) * s, w = g * (double)K[i]; N += g; M += w; if (FINE) { double px = max(x, y) / double(r) * 100, py = min(x, y) / double(r) * 100; int X = px, Y = py; double e = px - X, f = py - Y; e = e * e * (3 - 2 * e), f = f * f * (3 - 2 * f); fg[X * FG + Y] += w * (1 - e) * (1 - f); fg[(X + 1) * FG + Y] += w * e * (1 - f); fg[X * FG + Y + 1] += w * (1 - e) * f; fg[(X + 1) * FG + Y + 1] += w * e * f; } double p = RR[i] / r / .025, h = TH[i] / 7.5; int A = p, B = h; double e = p - A, f = h - B; e = e * e * (3 - 2 * e); f = f * f * (3 - 2 * f); if (A + 1 < NR) { int B2 = min(B + 1, NA - 1); B = min(B, NA - 1); S[A * NA + B] += w * (1 - e) * (1 - f); S[(A + 1) * NA + B] += w * e * (1 - f); S[A * NA + B2] += w * (1 - e) * f; S[(A + 1) * NA + B2] += w * e * f; } } } S[NR * NA] = N; S[NR * NA + 1] = M; if (FINE && r >= 100) { FILE* f = make(OUTN + ".f" + to_string(r), "wb"); fwrite(fg.data(), 4, fg.size(), f); fclose(f); if (r % 20 == 0 || r > Nn - 12) { f = make(OUTN + ".p" + to_string(r), "wb"); vector<uint8_t> l(r + 1); for (int y = 0; y <= r; y++) { const u *a = row((u*)q.a0.data(), y), *b = row((u*)q.a1.data(), y), *t = row((u*)q.t.data(), y); for (int x = 0; x <= r; x++) l[x] = (a[x >> 6] >> (x & 63) & 1) + 2 * (b[x >> 6] >> (x & 63) & 1) + 4 * (t[x >> 6] >> (x & 63) & 1); fwrite(l.data(), 1, r + 1, f); } fclose(f); } } return S; }
int main(int c, char** v) { Nn = atoi(v[1]); int P = atoi(v[2]); string out = v[3]; FINE = c > 4; OUTN = out; int vec = (Nn + 2 + 511) / 512 + 1; W = vec * 8 + 16; H = Nn + 6; size_t sz = size_t(H) * W; auto mk = [&] { u* p = (u*)aligned_alloc(4096, (sz * 8 + 4095) / 4096 * 4096); memset(p, 0, sz * 8); return p; }; A0 = mk(); A1 = mk(); T[0] = mk(); T[1] = mk();
    size_t cells = size_t(Nn + 1) * (Nn + 1); K.resize(cells); RR.resize(cells); TH.resize(cells); for (int y = 0; y <= Nn; y++) for (int x = 0; x <= Nn; x++) { double q = double(x) * x + double(y) * y; if (!q) continue; double th = atan2(y, x), d = th * 180 / M_PI; size_t i = size_t(y) * (Nn + 1) + x; K[i] = 2 / M_PI * log(sqrt(q)) + (2 * 0.5772156649 + log(8.)) / M_PI - cos(4 * th) / (6 * M_PI * q); RR[i] = sqrt(q); TH[i] = d > 45 ? 90 - d : d; }
    FILE *fr = make(out + ".rings.tsv", "w"), *fb = make(out + ".regions.bin", "wb"); fprintf(fr, "n\tstep\tgrains\tkernel_sum\tdepth\tedge_ok\tgate_mode\tgate_share\tgate_mean\tgate_found\n");
    const int Q = 11, PL = 28; vector<u> cnt(size_t(Q) * PL * W, 0); struct Job { int n; long step; int depth; bool ok; int gm; double gs, ga, gf; future<array<double, NR * NA + 2>> f; }; deque<Job> jobs; auto t0 = chrono::steady_clock::now(); auto sec = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    auto drain = [&](size_t keep) { while (jobs.size() > keep) { Job& j = jobs.front(); auto S = j.f.get(); fprintf(fr, "%d\t%ld\t%.0f\t%.3f\t%d\t%d\t%d\t%.3f\t%.3f\t%.3f\n", j.n, j.step, S[NR * NA], S[NR * NA + 1], j.depth, j.ok, j.gm, j.gs, j.ga, j.gf); fwrite(S.data(), 8, NR * NA, fb); jobs.pop_front(); } fflush(fr); fflush(fb); };
    int r = 0; long step = 0; bool stop = false, grew = false; int cur = 0; Barrier bar(P); vector<long> hist(Nn + 2, 0); long none = 0; vector<int> cut(P + 1, 0); int nv = 1;
    auto before = [&] {       // one thread: the source, the radius, the counters
        step++; u* t = T[cur]; row(t, 0)[0] |= 1; row(A0, 0)[0] &= ~1ull; row(A1, 0)[0] &= ~1ull; const u* e = row(t, r); grew = false; for (int i = 0; i <= r >> 6; i++) grew |= e[i] != 0; if (grew) { r++; nv = r / 512 + 1; for (int i = 0; i <= P; i++) cut[i] = long(r + 1) * i / P; }
        for (int y = 0; y < Q && y <= r; y++) { const u* x = row(t, y); for (int i = 0; i < nv * 8; i++) { u k = x[i], *p = &cnt[size_t(y) * PL * W + i]; for (; k; p += W) { u a = *p; *p = a ^ k; k &= a; } } } };
    auto after = [&] { cur ^= 1; const u* t = T[cur];      // one thread: the gateway, and what is written down at a new ring
        if (r >= 60) { int hi = int(.82 * r), lo = int(.62 * r), best = -1; const u *a = row(A0, 0), *b = row(A1, 0), *q = row((u*)t, 0), *a2 = row(A0, 1), *b2 = row(A1, 1), *q2 = row((u*)t, 1); int w0 = max(0, (lo >> 6) - 1), w1 = hi >> 6; u z[64]; for (int i = w0; i <= w1; i++) z[i] = ~(~a[i] & b[i] & ~q[i] & a2[i] & b2[i] & ~q2[i]);      // 1: not (a 2 with a 3 beside it)
            for (int i = w1; i >= lo >> 6 && best < 0; i--) { u p = i > w0 ? z[i - 1] : ~0ull, one = z[i], two = 0; for (int k = 1; k < 8; k++) { u s = z[i] << k | p >> (64 - k); two |= one & s; one |= s; } u good = ~two; if (i == w1 && (hi & 63) != 63) good &= (1ull << ((hi & 63) + 1)) - 1; if (i == lo >> 6) good &= (lo & 63) == 63 ? 0 : ~0ull << ((lo & 63) + 1); if (good) best = i * 64 + 63 - __builtin_clzll(good); }
            if (best >= 0) { auto two = [&](int x) { return !(a[x >> 6] >> (x & 63) & 1) && (b[x >> 6] >> (x & 63) & 1) && !(q[x >> 6] >> (x & 63) & 1); }; while (!two(best)) best--; hist[best]++; } else none++; }
        if (grew) { int n = r; auto count = [&](int y, int x) { long z = 0; for (int b = 0; b < PL; b++) z |= long(cnt[(size_t(y) * PL + b) * W + (x >> 6)] >> (x & 63) & 1) << b; return z; }; int d = 0; while (d + 1 < n && count(0, n - d - 1) == 3L * (d + 1) * d / 2 + 1) d++; bool ok = n > 11; for (int j = 1; j <= 10 && ok; j++) for (int y = 0; y <= 10; y++) ok &= count(y, n - j) == 3 * j * (j - 1) / 2 + (y < j);
            long tot = none, bc = 0; int m = -1; double sum = 0; for (int x = 0; x <= n; x++) if (hist[x]) { tot += hist[x]; sum += double(x) * hist[x]; if (hist[x] > bc) bc = hist[x], m = x; hist[x] = 0; } long f = tot - none; none = 0; auto s = make_shared<Snap>(Snap{n, step, vector<u>(A0, A0 + sz), vector<u>(A1, A1 + sz), vector<u>(t, t + sz)}); if (jobs.size() >= 8) drain(7); jobs.push_back({n, step, d, ok, m, tot ? double(bc) / tot : 0, f ? sum / f : -1, tot ? double(f) / tot : 0, async(launch::async, [s] { return measure(*s); })}); if (n % 100 == 0) { printf("ring %d, step %ld, %.1f s\n", n, step, sec()); fflush(stdout); } stop = n >= Nn; } };
    for (int i = 0; i <= P; i++) cut[i] = i ? 1 : 0;
    vector<thread> th; for (int k = 0; k < P; k++) { th.emplace_back([&, k] { while (true) { if (!k) before(); bar.wait(); rows(T[cur], T[cur ^ 1], cut[k], cut[k + 1], nv); bar.wait(); if (!k) after(); bar.wait(); if (stop) return; } }); cpu_set_t s; CPU_ZERO(&s); CPU_SET(2 * k, &s); pthread_setaffinity_np(th.back().native_handle(), sizeof s, &s); }
    for (auto& x : th) x.join(); drain(0); printf("done: ring %d, step %ld, %.1f s\n", r, step, sec()); }