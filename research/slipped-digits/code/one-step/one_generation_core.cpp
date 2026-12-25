// one_generation_core.cpp -- path sum for one_generation.py (which compiles and calls it).
// Sums over all stretches of old places 0..x with I insertions; the counts start in word alpha0, linked to the digits
// at the far end through R[link][beta][alpha0], link = number of runs between the two in Q*.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <map>
#include <thread>
using namespace std;
typedef vector<double> V;
static int nc, nv, Smax, Imax, Lv, ns;
static V pv, TCp, TVp, ins, R; static vector<int> TCi, TVi, c1, v0;   // successors: 3 per count word, 2 per digit word
static void rd(void* p, size_t s, size_t n, FILE* f) { if (fread(p, s, n, f) != n) { puts("short read"); exit(1); } }
static void move(const V& X, V& Z, V& Y) {
    fill(Y.begin(), Y.end(), 0.0); fill(Z.begin(), Z.end(), 0.0);
    for (int a = 0; a < nc; a++) for (int j = 0; j < 3; j++) { double p = TCp[a * 3 + j]; if (p == 0) continue; double* y = &Y[TCi[a * 3 + j] * nv]; const double* x = &X[a * nv]; for (int b = 0; b < nv; b++) y[b] += p * x[b]; }
    for (int b = 0; b < nv; b++) for (int j = 0; j < 2; j++) { double p = TVp[b * 2 + j]; if (p == 0) continue; int d = TVi[b * 2 + j]; const double* y = &Y[b]; double* z = &Z[d]; for (int a = 0; a < nc; a++) z[a * nv] += p * y[a * nv]; }
}
struct Key { int len, code; bool operator<(const Key& o) const { return len != o.len ? len < o.len : code < o.code; } };
typedef map<Key, map<int, V>> Layer;
static void work(int lo, int hi, V& TD, V& TI) {
    int nl = 1; for (int i = 0; i < Lv; i++) nl *= 3;
    V Y(ns), Z(ns);
    auto addmove = [&](Layer& L, Key k, int I, const V& X) { bool any = false; for (double t : X) if (t != 0) { any = true; break; } if (!any) return; move(X, Z, Y); V& t = L[k][I]; if (t.empty()) t = Z; else for (int s = 0; s < ns; s++) t[s] += Z[s]; };
    for (int a0 = lo; a0 < hi; a0++) for (int off = 0; off < 2; off++) {
        V F(ns, 0.0); for (int b = 0; b < nv; b++) F[a0 * nv + b] = pv[b] * (off ? ins[a0 * nv + b] : 1.0);
        Layer cur; cur[{0, 0}][0] = F;
        int x = 0;
        for (; x < Lv; x++) {                                      // the first places write the digit label
            Layer nw;
            for (auto& kv : cur) for (auto& iv : kv.second) {
                vector<pair<Key, V>> parts;
                if (kv.first.len < Lv && !(off && x == 0)) for (int d = 0; d < 3; d++) { V p(iv.second); bool any = false; for (int s = 0; s < ns; s++) { if (v0[s % nv] != d) p[s] = 0; any |= p[s] != 0; } if (any) parts.push_back({{kv.first.len + 1, kv.first.code * 3 + d}, p}); }
                else parts.push_back({kv.first, iv.second});
                for (auto& pr : parts) {
                    V st(pr.second), go(pr.second); for (int s = 0; s < ns; s++) { st[s] *= 1 - ins[s]; go[s] *= ins[s]; }
                    addmove(nw, pr.first, iv.first, st);
                    if (pr.first.len < Lv) for (int d = 0; d < 3; d++) { V g(go); for (int s = 0; s < ns; s++) if (c1[s / nv] != d) g[s] = 0; addmove(nw, {pr.first.len + 1, pr.first.code * 3 + d}, iv.first + 1, g); }
                    else addmove(nw, pr.first, iv.first + 1, go);
                }
            }
            cur.swap(nw);
        }
        for (auto& kv : cur) {                                     // labels are complete from here on
            if (kv.first.len != Lv) { puts("label incomplete"); exit(1); }
            int lab = kv.first.code; vector<V> A(Imax + 2, V(ns, 0.0)), B(Imax + 2, V(ns, 0.0));
            for (auto& iv : kv.second) A[iv.first] = iv.second;
            for (int y = x; y <= Smax + 1; y++) {
                int top = min(y, Imax);
                for (int I = 0; I <= top; I++) {
                    int S = y + I - off, l = I - off;
                    if (S >= Lv && S <= Smax && l >= 0) { double* t = &TD[((size_t)S * nl + lab) * ns]; const double* r = &R[((size_t)l * nc + a0) * nv]; for (int a = 0; a < nc; a++) for (int b = 0; b < nv; b++) t[a * nv + b] += A[I][a * nv + b] * r[b]; }
                    S++; l++;
                    if (S >= Lv && S <= Smax && l >= 0) { double* t = &TI[((size_t)S * nl + lab) * ns]; const double* r = &R[((size_t)l * nc + a0) * nv]; for (int a = 0; a < nc; a++) for (int b = 0; b < nv; b++) t[a * nv + b] += A[I][a * nv + b] * r[b]; }
                }
                if (y == Smax + 1) break;
                V M(ns);
                for (int I = 0; I <= min(y + 1, Imax); I++) {
                    for (int s = 0; s < ns; s++) M[s] = A[I][s] * (1 - ins[s]) + (I ? A[I - 1][s] * ins[s] : 0.0);
                    move(M, B[I], Y);
                }
                A.swap(B);
            }
        }
    }
}
// mode "link": J[I][b][a] for I < m, by listing all old words. IN: m, nc, nv, g, words, shares, successors (as below).
static int linkmode(const char* in, const char* outname) {
    FILE* f = fopen(in, "rb"); int h[3]; rd(h, 4, 3, f); int m = h[0]; nc = h[1]; nv = h[2]; double g; rd(&g, 8, 1, f);
    vector<int> cw(nc * m), vw(nv * m); rd(cw.data(), 4, cw.size(), f); rd(vw.data(), 4, vw.size(), f);
    V pc(nc); rd(pc.data(), 8, nc, f); pv.resize(nv); rd(pv.data(), 8, nv, f);
    TCi.resize(nc * 3); rd(TCi.data(), 4, nc * 3, f); TCp.resize(nc * 3); rd(TCp.data(), 8, nc * 3, f);
    TVi.resize(nv * 2); rd(TVi.data(), 4, nv * 2, f); TVp.resize(nv * 2); rd(TVp.data(), 8, nv * 2, f); fclose(f);
    int code = 1; for (int i = 0; i < m; i++) code *= 3;
    vector<int> ci(code, -1), vi(code, -1);
    for (int i = 0; i < nc; i++) { int x = 0; for (int j = 0; j < m; j++) x = x * 3 + cw[i * m + j]; ci[x] = i; }
    for (int i = 0; i < nv; i++) { int x = 0; for (int j = 0; j < m; j++) x = x * 3 + vw[i * m + j]; vi[x] = i; }
    struct Words { vector<signed char> w; V p; vector<int> end; int n; };
    auto grow = [&](const vector<int>& w0, const V& p0, int N, const vector<int>& Ti, const V& Tp, int k, int n) {
        Words W; W.n = n; vector<signed char> cur(n); 
        struct Rec { static void go(Words& W, vector<signed char>& cur, int len, int s, double p, const vector<int>& w0, int m, const vector<int>& Ti, const V& Tp, int k, int n) {
            if (len == n) { W.w.insert(W.w.end(), cur.begin(), cur.end()); W.p.push_back(p); return; }
            for (int j = 0; j < k; j++) if (Tp[s * k + j] > 0) { int t = Ti[s * k + j]; cur[len] = w0[t * m + m - 1]; go(W, cur, len + 1, t, p * Tp[s * k + j], w0, m, Ti, Tp, k, n); } } };
        for (int i = 0; i < N; i++) { for (int j = 0; j < m; j++) cur[j] = w0[i * m + j]; Rec::go(W, cur, m, i, p0[i], w0, m, Ti, Tp, k, n); }
        return W; };
    f = fopen(outname, "wb");
    for (int I = 0; I < m; I++) {
        const int n = m + I; Words A = grow(cw, pc, nc, TCi, TCp, 3, n + 1), B = grow(vw, pv, nv, TVi, TVp, 2, n);
        V J[2] = {V((size_t)nc * nv, 0.0), V((size_t)nc * nv, 0.0)};
        auto part = [&](size_t lo, size_t hi, V& out) {
            for (size_t x = lo; x < hi; x++) { const signed char* c = &A.w[x * (n + 1)];
                for (size_t y = 0; y < B.p.size(); y++) { const signed char* v = &B.w[y * n];
                    for (int inserted = 0; inserted < 2; inserted++) {
                        int r = 0, i = 0, a = 0, b = 0; auto put = [&](int k, int d) { if (r < m) b = b * 3 + d; if (r >= I) a = a * 3 + k; r++; };
                        if (inserted) { if (c[1] == v[0] || c[1] == v[1]) continue; put(0, c[1]); i = 1; }
                        while (r < n) { put((c[i] == v[i]) + (c[i + 1] == v[i]), v[i]); if (r == n) break; if (c[i + 1] != v[i] && c[i + 1] != v[i + 1]) put(0, c[i + 1]); i++; }
                        if (ci[a] >= 0 && vi[b] >= 0) out[(size_t)vi[b] * nc + ci[a]] += A.p[x] * B.p[y] / g; } } } };
        thread t1(part, 0, A.p.size() / 2, ref(J[0])), t2(part, A.p.size() / 2, A.p.size(), ref(J[1])); t1.join(); t2.join();
        for (size_t i = 0; i < J[0].size(); i++) J[0][i] += J[1][i];
        fwrite(J[0].data(), 8, J[0].size(), f);
    }
    fclose(f); return 0;
}
int main(int argc, char** argv) {
    if (argc == 4 && !strcmp(argv[1], "link")) return linkmode(argv[2], argv[3]);
    FILE* f = fopen(argv[1], "rb"); int h[5]; rd(h, 4, 5, f); nc = h[0]; nv = h[1]; Smax = h[2]; Imax = h[3]; Lv = h[4]; ns = nc * nv;
    pv.resize(nv); rd(pv.data(), 8, nv, f); TCi.resize(nc * 3); rd(TCi.data(), 4, nc * 3, f); TCp.resize(nc * 3); rd(TCp.data(), 8, nc * 3, f);
    TVi.resize(nv * 2); rd(TVi.data(), 4, nv * 2, f); TVp.resize(nv * 2); rd(TVp.data(), 8, nv * 2, f);
    ins.resize(ns); rd(ins.data(), 8, ns, f); c1.resize(nc); rd(c1.data(), 4, nc, f); v0.resize(nv); rd(v0.data(), 4, nv, f);
    R.resize((size_t)(Imax + 2) * nc * nv); rd(R.data(), 8, R.size(), f); fclose(f);
    int nl = 1; for (int i = 0; i < Lv; i++) nl *= 3;
    size_t N = (size_t)(Smax + 1) * nl * ns; V D[2] = {V(N, 0.0), V(N, 0.0)}, E[2] = {V(N, 0.0), V(N, 0.0)};
    thread t1(work, 0, nc / 2, ref(D[0]), ref(E[0])), t2(work, nc / 2, nc, ref(D[1]), ref(E[1])); t1.join(); t2.join();
    for (size_t i = 0; i < N; i++) { D[0][i] += D[1][i]; E[0][i] += E[1][i]; }
    f = fopen(argv[2], "wb"); fwrite(D[0].data(), 8, N, f); fwrite(E[0].data(), 8, N, f); fclose(f);
}
