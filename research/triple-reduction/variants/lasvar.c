// Look-and-say rule family: for each run length k = 1..4 choose what a run of k copies of d becomes:
//   S = say (decimal k then d)   D = digit only (d)   C = count only (decimal k)   E = erase (nothing)
// Runs of length >= 5 are always said. Rule string like "SSDS" = lengths 1,2,3,4 (the triple-reduction rule).
// Usage: ./lasvar RULE N [seed] -> classification line.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define CAP 6000000
static char A[CAP + 64], B[CAP + 64], REF[CAP + 64];
int main(int argc, char **argv) {
    const char *rule = argv[1]; long long N = atoll(argv[2]); const char *seed = argc > 3 ? argv[3] : "1";
    char *s = A, *t = B; int L = strlen(seed); memcpy(s, seed, L);
    int refL = L; memcpy(REF, s, L); long long refn = 0;
    static int Ls[200001]; int nl = 0; Ls[nl++] = L;
    int maxd = 0; long long n;
    for (n = 0; n < N; n++) {
        int tl = 0;
        for (int i = 0, j; i < L; i = j) {
            char c = s[i]; for (j = i + 1; j < L && s[j] == c; j++);
            int k = j - i; char m = k <= 4 ? rule[k - 1] : 'S';
            char num[16]; int nn = sprintf(num, "%d", k);
            if (m == 'S') { memcpy(t + tl, num, nn); tl += nn; t[tl++] = c; }
            else if (m == 'D') t[tl++] = c;
            else if (m == 'C') { memcpy(t + tl, num, nn); tl += nn; }
            if (tl > CAP) break;
        }
        char *x = s; s = t; t = x; L = tl;
        if (L > CAP) { printf("%s EXPONENTIAL-ish: length > %d at step %lld; ratio of last steps %.4f\n", rule, CAP, n + 1, nl > 2 ? (double)Ls[nl - 1] / Ls[nl - 2] : 0); return 0; }
        if (L == 0) { printf("%s DIES at step %lld\n", rule, n + 1); return 0; }
        if (nl < 200000) Ls[nl++] = L;
        for (int i = 0; i < L; i++) if (s[i] - '0' > maxd) maxd = s[i] - '0';
        long long m = n + 1;
        if (L == refL && !memcmp(s, REF, L)) { printf("%s CYCLE period %lld (entered by %lld), length %d\n", rule, m - refn, refn, L); return 0; }
        if ((m & (m - 1)) == 0) { memcpy(REF, s, L); refL = L; refn = m; }
    }
    // growth exponent from log-log slope over the second half, and growth ratio
    int a = nl / 2, b = nl - 1;
    double slope = (Ls[a] > 0 && a > 0) ? log((double)Ls[b] / Ls[a]) / log((double)b / a) : 0;
    double ratio = pow((double)Ls[b] / Ls[a], 1.0 / (b - a));
    printf("%s OPEN after %lld steps: length %d, slope(log L vs log n) %.3f, per-step ratio %.5f, max digit %d\n", rule, N, L, slope, ratio, maxd);
}
