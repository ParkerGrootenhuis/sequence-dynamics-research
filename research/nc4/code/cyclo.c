// Strip trivial factors from a Berlekamp-Massey recurrence polynomial mod p.
// Input: one line of bm output: "p D c0 c1 ... cD" (connection polynomial, c0 = 1).
// P(x) = x^D + c1 x^(D-1) + ... + cD.  Reports: power of x dividing P, and
// deg gcd(P, x^L - 1) for L = lcm(1..40) (all roots of unity of order <= 40).
// Usage: ./cyclo < line
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
static u64 P;
static u64 pw(u64 a, u64 e) { u64 r = 1; a %= P; while (e) { if (e & 1) r = (u128)r * a % P; a = (u128)a * a % P; e >>= 1; } return r; }
static u64 inv(u64 a) { return pw(a, P - 2); }
// polynomials as arrays low->high, with degree
static int trim(u64 *a, int d) { while (d > 0 && a[d] == 0) d--; return d; }
// r = a mod m (m monic of degree dm); a has degree da; result degree < dm
static int pmod(u64 *a, int da, const u64 *m, int dm) {
    for (int i = da; i >= dm; i--) { u64 c = a[i]; if (!c) continue; for (int j = 0; j <= dm; j++) a[i - dm + j] = (a[i - dm + j] + P - (u128)c * m[j] % P) % P; }
    return trim(a, dm - 1 < 0 ? 0 : dm - 1);
}
static int mulmod(const u64 *a, int da, const u64 *b, int db, const u64 *m, int dm, u64 *out, u128 *acc) {
    int d = da + db; for (int i = 0; i <= d; i++) acc[i] = 0;
    for (int i = 0; i <= da; i++) { if (!a[i]) continue; for (int j = 0; j <= db; j++) { acc[i + j] += (u128)a[i] * b[j]; } if ((i & 15) == 15) for (int k = 0; k <= d; k++) acc[k] %= P; }
    for (int i = 0; i <= d; i++) out[i] = (u64)(acc[i] % P);
    return pmod(out, d, m, dm);
}
static int pgcd(u64 *a, int da, u64 *b, int db) {   // returns degree of gcd, result left in a
    while (!(db == 0 && b[0] == 0)) {
        // make b monic, reduce a mod b
        u64 iv = inv(b[db]); for (int i = 0; i <= db; i++) b[i] = (u128)b[i] * iv % P;
        da = pmod(a, da, b, db);
        u64 *t = a; a = b; b = t; int td = da; da = db; db = td;
        (void)t;
        // swap contents physically is avoided; track pointers via static copies
        static int dummy; dummy++;
        if (db == 0 && b[0] == 0) break;
    }
    return da;
}
int main(void) {
    long long D; if (scanf("%llu %lld", &P, &D) != 2) return 1;
    u64 *c = calloc(D + 1, 8); for (long long i = 0; i <= D; i++) scanf("%llu", &c[i]);
    // P(x) coefficients low->high: coef of x^k is c[D-k]
    u64 *m = calloc(D + 2, 8); for (long long k = 0; k <= D; k++) m[k] = c[D - k];
    int xp = 0; while (xp < D && m[xp] == 0) xp++;
    int dm = (int)D - xp; memmove(m, m + xp, (dm + 1) * 8);   // P / x^xp, monic degree dm
    // x^L mod m, L = lcm(1..40)
    u64 L = 1; for (u64 i = 2; i <= 40; i++) { u64 a = L, b = i; while (b) { u64 t = a % b; a = b; b = t; } L = L / a * i; }
    u64 *res = calloc(2 * dm + 2, 8), *base = calloc(2 * dm + 2, 8), *tmp = calloc(2 * dm + 2, 8); u128 *acc = calloc(2 * dm + 2, sizeof(u128));
    int dr = 0; res[0] = 1; int db = 1; base[1] = 1; if (dm == 1) db = pmod(base, 1, m, dm);
    u64 e = L;
    while (e) {
        if (e & 1) { dr = mulmod(res, dr, base, db, m, dm, tmp, acc); memcpy(res, tmp, (dr + 1) * 8); }
        e >>= 1;
        if (e) { db = mulmod(base, db, base, db, m, dm, tmp, acc); memcpy(base, tmp, (db + 1) * 8); }
    }
    // r = x^L - 1 mod m
    res[0] = (res[0] + P - 1) % P; dr = trim(res, dr);
    u64 *A = calloc(dm + 2, 8), *Bq = calloc(dm + 2, 8); memcpy(A, m, (dm + 1) * 8); memcpy(Bq, res, (dr + 1) * 8);
    // Euclid with explicit swapping
    int da = dm, dbb = dr;
    while (!(dbb == 0 && Bq[0] == 0)) {
        u64 iv = inv(Bq[dbb]); for (int i = 0; i <= dbb; i++) Bq[i] = (u128)Bq[i] * iv % P;
        da = pmod(A, da, Bq, dbb);
        u64 *t = A; A = Bq; Bq = t; int td = da; da = dbb; dbb = td;
        if (dbb == 0 && Bq[0] == 0) break;
    }
    printf("p=%llu recurrence degree %lld: x^%d divides; gcd with roots of unity (order<=40) has degree %d; remaining degree %d\n",
           (unsigned long long)P, D, xp, da, dm - da);
    return 0;
}
