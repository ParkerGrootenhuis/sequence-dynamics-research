// Distinct-degree factorisation of a monic polynomial F over GF(p), p an NTT-friendly prime.
// Input (stdin): p D c_0 c_1 ... c_D   (coefficients low -> high, c_D = 1)
// Output: squarefree check, then the multiset of irreducible factor degrees.
// Arithmetic mod F uses NTT multiplication with Newton-inverse (Barrett) reduction.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
typedef uint32_t u32; typedef uint64_t u64;
static u32 P, G;
static u32 pw(u32 a, u64 e) { u64 r = 1, b = a; while (e) { if (e & 1) r = r * b % P; b = b * b % P; e >>= 1; } return (u32)r; }
static u32 inv(u32 a) { return pw(a, P - 2); }
static u32 primroot(void) {
    u32 f[32]; int nf = 0; u32 m = P - 1;
    for (u32 q = 2; (u64)q * q <= m; q++) if (m % q == 0) { f[nf++] = q; while (m % q == 0) m /= q; }
    if (m > 1) f[nf++] = m;
    for (u32 g = 2;; g++) { int ok = 1; for (int i = 0; i < nf && ok; i++) if (pw(g, (P - 1) / f[i]) == 1) ok = 0; if (ok) return g; }
}
static void ntt(u32 *a, int n, int invert) {
    for (int i = 1, j = 0; i < n; i++) { int bit = n >> 1; for (; j & bit; bit >>= 1) j ^= bit; j ^= bit; if (i < j) { u32 t = a[i]; a[i] = a[j]; a[j] = t; } }
    for (int len = 2; len <= n; len <<= 1) {
        u32 w = pw(G, (P - 1) / len); if (invert) w = inv(w);
        int h = len >> 1;
        static u32 ws[1 << 17]; ws[0] = 1; for (int k = 1; k < h; k++) ws[k] = (u64)ws[k - 1] * w % P;
        for (int i = 0; i < n; i += len) for (int k = 0; k < h; k++) {
            u32 u = a[i + k], v = (u64)a[i + k + h] * ws[k] % P;
            a[i + k] = u + v >= P ? u + v - P : u + v; a[i + k + h] = u >= v ? u - v : u + P - v;
        }
    }
    if (invert) { u32 ni = inv(n); for (int i = 0; i < n; i++) a[i] = (u64)a[i] * ni % P; }
}
static u32 *T1, *T2;
// c = a*b (degrees da, db), returns degree
static int pmul(const u32 *a, int da, const u32 *b, int db, u32 *c) {
    if (da < 0 || db < 0) { c[0] = 0; return -1; }
    if ((u64)(da + 1) * (db + 1) < 4096) {
        for (int i = 0; i <= da + db; i++) c[i] = 0;
        for (int i = 0; i <= da; i++) for (int j = 0; j <= db; j++) c[i + j] = (c[i + j] + (u64)a[i] * b[j]) % P;
        return da + db;
    }
    int n = 1; while (n < da + db + 1) n <<= 1;
    memset(T1, 0, n * 4); memset(T2, 0, n * 4); memcpy(T1, a, (da + 1) * 4); memcpy(T2, b, (db + 1) * 4);
    ntt(T1, n, 0); ntt(T2, n, 0); for (int i = 0; i < n; i++) T1[i] = (u64)T1[i] * T2[i] % P; ntt(T1, n, 1);
    memcpy(c, T1, (da + db + 1) * 4); return da + db;
}
static int trim(const u32 *a, int d) { while (d >= 0 && a[d] == 0) d--; return d; }
// modulus state
static u32 *F, *Grev; static int nF;   // F monic degree nF; Grev = inverse of rev(F) mod x^nF
static u32 *W1, *W2, *W3;
static void setmod(void) {
    // Newton: inverse of rev(F) modulo x^nF
    u32 *rf = malloc((nF + 1) * 4); for (int i = 0; i <= nF; i++) rf[i] = F[nF - i];
    Grev[0] = 1; int k = 1;  // rev(F)[0] = 1 (monic)
    while (k < nF) {
        int k2 = 2 * k < nF ? 2 * k : nF;
        // g = g*(2 - rf*g) mod x^k2
        int d = pmul(rf, (k2 - 1 < nF ? k2 - 1 : nF), Grev, k - 1, W1); (void)d;
        for (int i = 0; i < k2; i++) W1[i] = (P - W1[i]) % P; W1[0] = (W1[0] + 2) % P;
        pmul(W1, k2 - 1, Grev, k - 1, W2);
        memcpy(Grev, W2, k2 * 4); k = k2;
    }
    free(rf);
}
// r = a mod F, a of degree da (< 2nF); result degree < nF, returns degree
static int reduce(u32 *a, int da) {
    if (da < nF) return trim(a, da);
    if (da > 2 * nF - 2) {   // too large for the Newton inverse: plain long division (rare)
        for (int i = da; i >= nF; i--) { u32 c = a[i]; if (!c) continue; for (int j = 0; j <= nF; j++) a[i - nF + j] = (a[i - nF + j] + (u64)(P - c) * F[j]) % P; }
        return trim(a, nF - 1);
    }
    int m = da - nF + 1;
    for (int i = 0; i < m; i++) W1[i] = a[da - i];
    pmul(W1, m - 1, Grev, m - 1, W2);            // rev(q) mod x^m
    for (int i = 0; i < m; i++) W3[i] = W2[m - 1 - i];
    pmul(W3, m - 1, F, nF, W1);                  // q*F
    for (int i = 0; i < nF; i++) a[i] = (a[i] + P - W1[i]) % P;
    return trim(a, nF - 1);
}
static u32 *MM;
static int mulmod(const u32 *a, int da, const u32 *b, int db, u32 *out) {
    int d = pmul(a, da, b, db, MM); if (d < 0) { out[0] = 0; return -1; }
    d = reduce(MM, d); memcpy(out, MM, (d + 1 > 0 ? d + 1 : 1) * 4); return d;
}
static int powp(const u32 *h, int dh, u32 *out) {   // out = h^P mod F
    static u32 *base = 0, *res = 0; if (!base) { base = malloc(4 * (1 << 17)); res = malloc(4 * (1 << 17)); }
    memcpy(base, h, (dh + 1) * 4); int db = dh; int dr = 0; res[0] = 1; u64 e = P; int first = 1;
    while (e) {
        if (e & 1) { if (first) { memcpy(res, base, (db + 1) * 4); dr = db; first = 0; } else dr = mulmod(res, dr, base, db, res); }
        e >>= 1; if (e) db = mulmod(base, db, base, db, base);
    }
    memcpy(out, res, (dr + 1 > 0 ? dr + 1 : 1) * 4); return dr;
}
// naive gcd; a (deg da) and b (deg db) are destroyed; result monic copied to out, returns degree
static int pgcd(u32 *a, int da, u32 *b, int db, u32 *out) {
    da = trim(a, da); db = trim(b, db);
    while (db >= 0) {
        u32 iv = inv(b[db]); for (int i = 0; i <= db; i++) b[i] = (u64)b[i] * iv % P;
        for (int i = da; i >= db; i--) { u32 c = a[i]; if (!c) continue; for (int j = 0; j <= db; j++) a[i - db + j] = (a[i - db + j] + (u64)(P - c) * b[j]) % P; }
        da = trim(a, db - 1);
        u32 *t = a; a = b; b = t; int td = da; da = db; db = td;
    }
    u32 iv = inv(a[da]); for (int i = 0; i <= da; i++) out[i] = (u64)a[i] * iv % P;
    return da;
}
// exact division a / g (g monic), quotient into q, returns degree
static int pdiv(const u32 *a, int da, const u32 *g, int dg, u32 *q) {
    u32 *r = malloc((da + 1) * 4); memcpy(r, a, (da + 1) * 4);
    for (int i = da; i >= dg; i--) { u32 c = r[i]; q[i - dg] = c; if (!c) continue; for (int j = 0; j <= dg; j++) r[i - dg + j] = (r[i - dg + j] + (u64)(P - c) * g[j]) % P; }
    free(r); return da - dg;
}
int main(void) {
    int D; if (scanf("%u %d", &P, &D) != 2) return 1;
    G = primroot();
    int CAP = 1 << 17;
    F = calloc(CAP, 4); Grev = calloc(CAP, 4); W1 = calloc(CAP, 4); W2 = calloc(CAP, 4); W3 = calloc(CAP, 4); MM = calloc(CAP, 4); T1 = calloc(CAP, 4); T2 = calloc(CAP, 4);
    for (int i = 0; i <= D; i++) scanf("%u", &F[i]);
    nF = D; if (F[nF] != 1) { printf("not monic\n"); return 1; }
    clock_t t0 = clock();
    // squarefree check: gcd(F, F')
    {   u32 *a = malloc(CAP * 4), *b = malloc(CAP * 4), *o = malloc(CAP * 4);
        memcpy(a, F, (D + 1) * 4); for (int i = 1; i <= D; i++) b[i - 1] = (u64)F[i] * (i % P) % P;
        int dg = pgcd(a, D, b, D - 1, o);
        printf("p=%u degree %d: gcd(F,F') has degree %d%s\n", P, D, dg, dg ? " (NOT squarefree: use another prime)" : " (squarefree)");
        fflush(stdout); if (dg) return 0; free(a); free(b); free(o); }
    setmod();
    int B = 32; u32 **hs = malloc(B * sizeof(u32 *)); int *dhs = malloc(B * sizeof(int)); for (int j = 0; j < B; j++) hs[j] = malloc(CAP * 4);
    u32 *h = calloc(CAP, 4), *acc = calloc(CAP, 4), *tmp = calloc(CAP, 4), *ga = calloc(CAP, 4), *gb = calloc(CAP, 4), *g = calloc(CAP, 4), *q = calloc(CAP, 4);
    int dh = 1; h[1] = 1; if (nF == 1) dh = reduce(h, 1);
    int ndeg = 0; static int degs[200000];
    int i = 0;
    while (2 * (i + 1) <= nF) {
        // a block of up to B Frobenius steps
        int da = 0; acc[0] = 1; int nb = 0; int start = i;
        for (; nb < B && 2 * (i + 1) <= nF; nb++) {
            dh = powp(h, dh, h); i++;
            memcpy(hs[nb], h, (dh + 1) * 4); dhs[nb] = dh;
            memcpy(tmp, h, (dh + 1) * 4); int dt = dh; if (dt < 1) { for (int z = dt + 1; z <= 1; z++) tmp[z] = 0; dt = 1; }
            tmp[1] = (tmp[1] + P - 1) % P; dt = trim(tmp, dt);
            da = mulmod(acc, da, tmp, dt, acc);
        }
        memcpy(ga, F, (nF + 1) * 4); memcpy(gb, acc, (da + 1 > 0 ? da + 1 : 1) * 4);
        int dg = (da < 0) ? nF : pgcd(ga, nF, gb, da, g);
        if (da < 0) memcpy(g, F, (nF + 1) * 4);
        if (dg > 0) {
            // split the block factor by degree
            for (int j = 0; j < nb && dg > 0; j++) {
                int deg = start + j + 1;
                // gcd(g, h_j - x mod g)
                memcpy(tmp, hs[j], (dhs[j] + 1) * 4); int dt = dhs[j]; if (dt < 1) { for (int z = dt + 1; z <= 1; z++) tmp[z] = 0; dt = 1; }
                tmp[1] = (tmp[1] + P - 1) % P; dt = trim(tmp, dt);
                // reduce tmp mod g (naive)
                for (int a = dt; a >= dg; a--) { u32 c = tmp[a]; if (!c) continue; for (int b = 0; b <= dg; b++) tmp[a - dg + b] = (tmp[a - dg + b] + (u64)(P - c) * g[b]) % P; }
                dt = trim(tmp, dg - 1);
                memcpy(ga, g, (dg + 1) * 4);
                u32 *gj = calloc(CAP, 4); int dj = (dt < 0) ? dg : pgcd(ga, dg, tmp, dt, gj); if (dt < 0) memcpy(gj, g, (dg + 1) * 4);
                if (dj > 0) {
                    if (dj % deg) { printf("error: factor degree %d not multiple of %d\n", dj, deg); return 1; }
                    for (int z = 0; z < dj / deg; z++) degs[ndeg++] = deg;
                    printf("  found %d factor(s) of degree %d\n", dj / deg, deg); fflush(stdout);
                    dg = pdiv(g, dg, gj, dj, q); memcpy(g, q, (dg + 1) * 4);
                    nF = pdiv(F, nF, gj, dj, q); memcpy(F, q, (nF + 1) * 4);
                }
                free(gj);
            }
            setmod(); dh = reduce(h, dh);
        }
        if (i % 512 < B) { printf("  progress: degree %d checked, remaining degree %d, %.0fs\n", i, nF, (double)(clock() - t0) / CLOCKS_PER_SEC); fflush(stdout); }
    }
    if (nF > 0) degs[ndeg++] = nF;
    printf("FACTOR DEGREES p=%u:", P); for (int k = 0; k < ndeg; k++) printf(" %d", degs[k]); printf("\n");
    printf("time %.0fs\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
