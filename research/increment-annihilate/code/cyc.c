// Evolve a CYCLIC digit string under F (the first and last digits are neighbours).
// On a cycle there is no boundary, so the gap total Sigma (sum of (x_i - x_{i+1}) mod 10 around the cycle)
// is a multiple of 10 and changes only by wraps (-10 each). Hence wraps stop after finitely many steps.
// Usage: ./cyc STRING Tmax  -> runs until a time-period is found (Brent, exact, up to rotation-free compare
// after canonical rotation) and prints: died / period, Sigma, length, wraps, and every state of the period.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CAP 200000
static char A[CAP], B[CAP], R[CAP], C1[CAP], C2[CAP];
static int L;
static long long sigma(const char *s, int n) { long long r = 0; for (int i = 0; i < n; i++) r += ((s[i] - s[(i + 1) % n]) % 10 + 10) % 10; return r; }
// canonical rotation: lexicographically smallest (O(n^2) fine for small n)
static void canon(const char *s, int n, char *out) {   // Booth's least rotation, O(n)
    static int f[2 * CAP]; int k = 0;
    for (int i = 0; i < 2 * n; i++) f[i] = -1;
    for (int j = 1; j < 2 * n; j++) {
        char sj = s[j % n]; int i = f[j - k - 1];
        while (i != -1 && sj != s[(k + i + 1) % n]) { if (sj < s[(k + i + 1) % n]) k = j - i - 1; i = f[i]; }
        if (i == -1 && sj != s[(k + i + 1) % n]) { if (sj < s[(k + i + 1) % n]) k = j; f[j - k] = -1; }
        else f[j - k] = i + 1;
    }
    for (int i = 0; i < n; i++) out[i] = s[(k + i) % n];
}
static int step(char *s, int n, char *t) {   // returns new length, -1 if all equal (dies)
    int st = -1; for (int i = 0; i < n; i++) if (s[i] != s[(i + n - 1) % n]) { st = i; break; }
    if (st < 0) return n == 1 ? (s[0] == 9 ? -2 : -3) : -1;
    static char u[CAP]; for (int i = 0; i < n; i++) u[i] = s[(st + i) % n];
    int tl = 0;
    for (int i = 0, j; i < n; i = j) { char c = u[i]; for (j = i + 1; j < n && u[j] == c; j++); if (j - i > 1) continue; if (c == 9) { t[tl++] = 1; t[tl++] = 0; } else t[tl++] = c + 1; }
    return tl;
}
int main(int argc, char **argv) {
    char *s = A, *t = B; L = 0; for (char *p = argv[1]; *p; p++) s[L++] = *p - '0';
    long long T = atoll(argv[2]); long long wraps = 0, lastWrap = 0;
    canon(s, L, R); int refL = L; long long refn = 0;
    for (long long n = 1; n <= T; n++) {
        long long S0 = sigma(s, L);
        int nl = step(s, L, t);
        if (nl <= 0) { printf("DIED at %lld\n", n); return 0; }
        long long S1 = sigma(t, nl);
        if (S1 < S0) { wraps += (S0 - S1) / 10; lastWrap = n; }
        char *x = s; s = t; t = x; L = nl;
        if (L > CAP / 2 - 10) { printf("GREW beyond cap at %lld\n", n); return 0; }
        canon(s, L, C1);
        if (L == refL && !memcmp(C1, R, L)) {
            long long p = n - refn;
            printf("PERIOD %lld (entered by %lld) L=%d Sigma=%lld wraps=%lld lastWrap=%lld\n", p, refn, L, S1, wraps, lastWrap);
            for (long long k = 0; k < p; k++) {   // print states over one period
                for (int i = 0; i < L; i++) putchar('0' + s[i]); putchar('\n');
                int q = step(s, L, t); char *y = s; s = t; t = y; L = q;
            }
            return 0;
        }
        if ((n & (n - 1)) == 0) { memcpy(R, C1, L); refL = L; refn = n; }
    }
    printf("NOPERIOD within %lld L=%d wraps=%lld lastWrap=%lld\n", T, L, wraps, lastWrap);
}
