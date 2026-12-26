// Random circles of slip S: what becomes of the odd places? (PULSES.md)  [Empirical]
//     g++ -O3 -march=native -fopenmp -std=c++20 -o odd_circles odd_circles.cpp
//     ./odd_circles S n CIRCLES STEPS FULL SEED LOG2SIZE      FULL: so many circles are compared with the whole circle; table of 2^LOG2SIZE entries of 8 bytes
// Normal: in the smallest closed set of stretches of n runs that contains those of one long word of 132 (3 million runs or more).
// A stretch of n <= 31-S runs is two 64-bit numbers, digits and lengths, 2 bits each. The table keeps 64-bit fingerprints of them.
// The block of a run depends on runs to its right only. So it is enough to follow the odd places with 300 runs on each side.
#include <bits/stdc++.h>
#include <immintrin.h>
#include <omp.h>
using namespace std; typedef uint64_t u; typedef vector<uint8_t> B;
static int S, n; static const u LO = 0x5555555555555555ull;
static const uint8_t RUN[9] = {5, 6, 7, 9, 10, 11, 13, 14, 15};
static void step(const B& r, B& o) { o.clear(); size_t m = r.size(); for (size_t i = 0; i < m; i++) { int V = r[i] >> 2, C = r[(i + S) % m] & 3, D = r[(i + S + 1) % m] & 3; o.push_back(V << 2 | (1 + (C == V) + (D == V))); if (D != V && D != r[(i + 1) % m] >> 2) o.push_back(D << 2 | 1); } }
static void image(const B& w, B& o) { o.clear(); for (size_t i = 0; i + S + 1 < w.size(); i++) { int V = w[i] >> 2, C = w[i + S] & 3, D = w[i + S + 1] & 3; o.push_back(V << 2 | (1 + (C == V) + (D == V))); if (D != V && D != w[i + 1] >> 2) o.push_back(D << 2 | 1); } }
static inline u mix(u x) { x ^= x >> 32; x *= 0xd6e8feb86659fd93ull; x ^= x >> 32; x *= 0xd6e8feb86659fd93ull; return x ^ x >> 32; }
struct Table { atomic<u>* a = nullptr; u mask = 0; void init(int lg) { a = (atomic<u>*)aligned_alloc(1 << 21, sizeof(u) << lg); mask = (1ull << lg) - 1;
#pragma omp parallel for
        for (u i = 0; i <= mask; i++) a[i].store(0, memory_order_relaxed); }
    bool has(u k) const { for (u i = mix(k) & mask;; i = (i + 1) & mask) { u v = a[i].load(memory_order_relaxed); if (v == k) return true; if (!v) return false; } }
    bool add(u k) { for (u i = mix(k) & mask;; i = (i + 1) & mask) { u v = a[i].load(memory_order_relaxed); if (v == k) return false; if (!v) { if (a[i].compare_exchange_strong(v, k)) return true; if (v == k) return false; } } } } T;
static inline u eq(u a, u b) { u x = a ^ b; return ~(x | x >> 1) & LO; }          // 1 in each lane where they agree
static u nmask;                                                                  // n lanes of 2 bits
static inline u key(u d, u c) { u h = mix(d & nmask) * 0x9e3779b97f4a7c15ull + (c & nmask); h = mix(h); return h ? h : 1; }
struct Word { u d, c; };
// the stretches of n runs that begin in the block of the first run; d, c hold n+S+1 runs
template <class F> static inline void img(u d, u c, F f) { u C = c >> 2 * S, D = c >> 2 * (S + 1); u k = LO + eq(C, d) + eq(D, d); u born = ~(eq(D, d) | eq(D, d >> 2)) & LO;
    const u E = 0x3333333333333333ull; auto half = [&](u dd, u kk, u DD, u bb, u& ds, u& ks) { u places = E | _pdep_u64(bb * 3, ~E); ds = _pext_u64(_pdep_u64(dd, E) | _pdep_u64(DD, ~E), places); ks = _pext_u64(_pdep_u64(kk, E) | (LO & ~E), places); return 16 + (int)_mm_popcnt_u64(bb); };
    const u H = 0xffffffffull; u ds, ks; int have = half(d & H, k & H, D & H, born & H, ds, ks); u ds2 = 0, ks2 = 0; if (have < n + 1) { half(d >> 32, k >> 32, D >> 32, born >> 32, ds2, ks2); ds |= ds2 << 2 * have; ks |= ks2 << 2 * have; }
    f(ds & nmask, ks & nmask); if (born & 1) f(ds >> 2 & nmask, ks >> 2 & nmask); }
static size_t closure(vector<Word>& fresh) { size_t total = fresh.size(); int round = 0; while (!fresh.empty()) { vector<vector<Word>> out(omp_get_max_threads());
#pragma omp parallel
        { auto& my = out[omp_get_thread_num()]; int W = n + S + 1;
#pragma omp for schedule(dynamic, 4096)
            for (size_t q = 0; q < fresh.size(); q++) { u d0 = fresh[q].d, c0 = fresh[q].c;
                // x at place p of the n+S+1 runs: add p runs on the left, then the rest on the right
                auto right = [&](auto&& self, u d, u c, int len) -> void { if (len == W) { img(d, c, [&](u yd, u yc) { if (T.add(key(yd, yc))) my.push_back({yd, yc}); }); return; } int last = d >> 2 * (len - 1) & 3; int sh = 2 * (len + 1 - n); for (u a = 1; a < 4; a++) if ((int)a != last) for (u b = 1; b < 4; b++) { u dd = d | a << 2 * len, cc = c | b << 2 * len; if (T.has(key(dd >> sh, cc >> sh))) self(self, dd, cc, len + 1); } };
                auto left = [&](auto&& self, u d, u c, int len, int p) -> void { right(right, d, c, len); if (p == S + 1) return; int first = d & 3; for (u a = 1; a < 4; a++) if ((int)a != first) for (u b = 1; b < 4; b++) { u dd = d << 2 | a, cc = c << 2 | b; if (T.has(key(dd, cc))) self(self, dd, cc, len + 1, p + 1); } };
                left(left, d0, c0, n, 0); } }
        fresh.clear(); for (auto& v : out) { fresh.insert(fresh.end(), v.begin(), v.end()); vector<Word>().swap(v); } total += fresh.size(); round++; fprintf(stderr, "round %d: %zu new, %zu in all\n", round, fresh.size(), total); if (total > T.mask / 4 * 3) { puts("table too small"); exit(1); } } return total; }
static const int W = 300;
struct Look { long d; u h; };
static vector<u> keys(const B& p) { vector<u> k; u d = 0, c = 0; for (size_t i = 0; i < p.size(); i++) { d = (d >> 2 | (u)(p[i] >> 2) << 2 * (n - 1)) & nmask; c = (c >> 2 | (u)(p[i] & 3) << 2 * (n - 1)) & nmask; if (i + 1 >= (size_t)n) k.push_back(key(d, c)); } return k; }
static Look pieces(vector<B>& ps, bool& lost, vector<u>* words = nullptr) { int M = S + 1; Look L{0, 0}; vector<B> out; for (B& p : ps) { vector<int> o; auto k = keys(p); for (size_t i = 0; i < k.size(); i++) if (!T.has(k[i])) o.push_back(i), L.h += mix(k[i] ^ 0x9e3779b97f4a7c15ull), words ? words->push_back(k[i]) : void(); L.d += o.size(); for (size_t a = 0; a < o.size();) { size_t b = a; while (b + 1 < o.size() && o[b + 1] - o[b] <= 2 * W + 20) b++; int f = max(0, o[a] - W), e = min<int>(p.size(), o[b] + W); if (e - o[b] < n + 2 * M || o[a] - f < 2 * M) lost = true; out.push_back(B(p.begin() + f, p.begin() + e)); a = b + 1; } } ps.swap(out); return L; }
static string show(const B& p) { string s; for (auto r : p) s += string(r & 3, char(48 + (r >> 2))) + " "; return s; }
int main(int ac, char** a) { S = atoi(a[1]); n = atoi(a[2]); int circles = atoi(a[3]), steps = atoi(a[4]), full = atoi(a[5]); nmask = (1ull << 2 * n) - 1; if (n > 31 || n + S + 1 > 32) return 2; T.init(atoi(a[7])); double t0 = omp_get_wtime();
    B w{5, 13, 9}, y; while (w.size() < 3000000) step(w, y), w.swap(y); for (int i = 0; i < n; i++) w.push_back(w[i]); vector<Word> fresh; { u d = 0, c = 0; for (size_t i = 0; i < w.size(); i++) { d = (d >> 2 | (u)(w[i] >> 2) << 2 * (n - 1)) & nmask; c = (c >> 2 | (u)(w[i] & 3) << 2 * (n - 1)) & nmask; if (i + 1 >= (size_t)n && T.add(key(d, c))) fresh.push_back({d, c}); } } size_t seen = fresh.size(), total = closure(fresh); printf("S=%d n=%d: %zu stretches in one long word, %zu normal\n", S, n, seen, total); fprintf(stderr, "%.1f s\n", omp_get_wtime() - t0); t0 = omp_get_wtime();
    if (!circles) return 0; struct Res { int kind = 0, per = 0, shape = 0, settled = 0; long worst = 0; bool agree = false; string pat; vector<pair<string, string>> kinds; }; vector<B> starts; mt19937 rng(20261226 + atoi(a[6])); while ((int)starts.size() < circles) { int m = 2 + rng() % 60; B r; for (int i = 0; i < m; i++) { int p; do p = RUN[rng() % 9]; while (i && p >> 2 == r.back() >> 2); r.push_back(p); } if (r[0] >> 2 == r.back() >> 2) continue; step(r, y); if (y == r) continue; starts.push_back(r); }
    vector<Res> R(circles);
#pragma omp parallel for schedule(dynamic, 1)
    for (int q = 0; q < circles; q++) { Res& e = R[q]; B r = starts[q], y; long cut = -1; for (size_t goal = 20000; goal <= 2000000 && cut < 0; goal *= 10) { while (r.size() < goal) step(r, y), r.swap(y); size_t N = r.size(), run = 0; B z = r; for (int i = 0; i < n - 1; i++) z.push_back(r[i]); auto k = keys(z); vector<char> od(N); for (size_t i = 0; i < N; i++) od[i] = !T.has(k[i]); for (size_t i = 0; i < 2 * N && cut < 0; i++) { run = od[i % N] ? 0 : run + 1; if (run > 700) cut = (i + N - 350) % N; } } if (cut < 0) { e.kind = 3; continue; }
        B z(r.begin() + cut, r.end()); z.insert(z.end(), r.begin(), r.begin() + cut); vector<B> ps{z}; bool lost = false; vector<Look> D{pieces(ps, lost)}; for (int t = 0; t < steps && D.back().d && !lost; t++) { for (B& p : ps) { image(p, y); p.swap(y); } D.push_back(pieces(ps, lost)); }
        if (q < full) { e.agree = true; for (size_t t = 1; t < D.size() && r.size() < 400000; t++) { step(r, y); r.swap(y); z = r; for (int i = 0; i < n - 1; i++) z.push_back(r[i]); long d = 0; for (u k : keys(z)) d += !T.has(k); e.agree = e.agree && d == D[t].d; } }
        for (auto& x : D) e.worst = max(e.worst, x.d); int len = D.size(); if (lost) { e.kind = 3; continue; } if (!D.back().d) { e.kind = 0; e.settled = len; continue; } int per = 0; for (int p = 1; p <= 400 && !per; p++) { bool ok = true; for (int t = len - 600; t < len && ok; t++) ok = t >= p && D[t].h == D[t - p].h; if (ok) per = p; } if (!per) { e.kind = 2; e.pat = to_string(D[len - 1].d) + " odd"; continue; }
        e.kind = 1; e.per = per; int s = len - 1; while (s >= per && D[s].h == D[s - per].h) s--; e.settled = s; vector<long> v, best; for (int i = len - per; i < len; i++) v.push_back(D[i].d); best = v; for (int i = 0; i < per; i++) { rotate(v.begin(), v.begin() + 1, v.end()); best = min(best, v); } for (long x : best) e.pat += to_string(x) + " ";
        // every piece alone: its period, its numbers of odd places, and the row from the first odd place on
        for (auto& p0 : ps) { vector<B> one{p0}; vector<Look> E{pieces(one, lost)}; vector<string> rows; for (int t = 0; t < 1000; t++) { B& p = one[0]; if (t < 400) { auto k = keys(p); size_t f = 0; while (T.has(k[f])) f++; rows.push_back(show(B(p.begin() + f, p.begin() + f + 16))); } image(p, y); p.swap(y); E.push_back(pieces(one, lost)); if (one.size() != 1) break; } int per1 = 0; if (one.size() == 1) for (int p = 1; p <= 400 && !per1; p++) { bool ok = true; for (size_t t = p; t < E.size() && ok; t++) ok = E[t].h == E[t - p].h; if (ok) per1 = p; }
            if (!per1) { e.kinds.push_back({"NOT A PULSE", ""}); continue; } vector<pair<long, string>> c, m; for (int t = 0; t < per1; t++) c.push_back({E[t].d, rows[t]}); m = c; for (int t = 0; t < per1; t++) { rotate(c.begin(), c.begin() + 1, c.end()); m = min(m, c); } string a = "period " + to_string(per1) + ", odd places", b; for (auto& [d, r] : m) a += " " + to_string(d), b += "      " + r + "\n"; e.kinds.push_back({a, b}); } }
    int cnt[4] = {}, settled = 0, agree = 0; long worst = 0; map<pair<string, string>, int> kinds; map<int, int> many; for (auto& e : R) { cnt[e.kind]++; settled = max(settled, e.settled); agree += e.agree; worst = max(worst, e.worst); if (e.kind == 1) { many[e.kinds.size()]++; for (auto& k : e.kinds) kinds[k]++; } if (e.kind == 2) printf("NEITHER: %s\n", e.pat.c_str()); }
    printf("S=%d n=%d, %d circles, %d steps: none left %d, repeating %d, neither %d, lost %d; settled after at most %d; at most %ld odd places; agrees with the full circle %d of %d\n", S, n, circles, steps, cnt[0], cnt[1], cnt[2], cnt[3], settled, worst, agree, min(full, circles)); fprintf(stderr, "%.1f s\n", omp_get_wtime() - t0); for (auto& [m, k] : many) printf("  %d separate places left: %d circles\n", m, k); for (auto& [k, c] : kinds) printf("  kind seen %d times: %s\n%s", c, k.first.c_str(), k.second.c_str()); return cnt[2] || cnt[3] || agree < min(full, circles); }
