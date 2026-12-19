// Exhaustive test of spatially periodic initial strings.
// For each cyclic word w of period p (no equal adjacent digits cyclically, canonical up to rotation),
// build S = w repeated to length Lin, evolve T steps, report max length, final length,
// and fraction of time with L > Lin.  Usage: ./batch pmax Lin T
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CAP 4000000
static char A[CAP], B[CAP];
int main(int argc, char **argv) {
    int pmax = atoi(argv[1]), Lin = atoi(argv[2]); long long T = atoll(argv[3]);
    int w[16];
    for (int p = 1; p <= pmax; p++) {
        long long tot = 1; for (int i = 0; i < p; i++) tot *= 10;
        for (long long code = 0; code < tot; code++) {
            long long c = code; for (int i = 0; i < p; i++) { w[i] = c % 10; c /= 10; }
            int ok = 1;
            for (int i = 0; i < p && ok; i++) if (p > 1 && w[i] == w[(i + 1) % p]) ok = 0;
            if (!ok) continue;
            // canonical: lexicographically smallest rotation, and primitive
            for (int r = 1; r < p && ok; r++) {
                int cmp = 0;
                for (int i = 0; i < p && !cmp; i++) cmp = w[(i + r) % p] - w[i];
                if (cmp < 0) ok = 0; if (cmp == 0) ok = 0; // not minimal or not primitive
            }
            if (!ok) continue;
            char *s = A, *t = B; int L = Lin;
            for (int i = 0; i < L; i++) s[i] = w[i % p];
            int mx = L; long long above = 0; long long died = -1;
            for (long long n = 0; n < T; n++) {
                int tl = 0;
                for (int i = 0, j; i < L; i = j) {
                    char ch = s[i];
                    for (j = i + 1; j < L && s[j] == ch; j++);
                    if (j - i > 1) continue;
                    if (ch == 9) { t[tl++] = 1; t[tl++] = 0; } else t[tl++] = ch + 1;
                }
                char *x = s; s = t; t = x; L = tl;
                if (L > mx) mx = L; if (L > Lin) above++;
                if (L == 0) { died = n + 1; break; }
                if (L > CAP - 100) { printf("OVERFLOW p=%d\n", p); break; }
            }
            printf("p=%d w=", p); for (int i = 0; i < p; i++) putchar('0' + w[i]);
            printf(" max=%d final=%d above=%lld died=%lld\n", mx, L, above, died);
        }
    }
}
