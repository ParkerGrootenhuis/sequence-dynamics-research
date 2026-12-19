// General increment-and-annihilate family.
// Usage: ./variant B s k side N [seed]
//   B    : base (2..36); digits 0..B-1
//   s    : increment applied to surviving digits (1..B-1)
//   k    : runs of length >= k are erased; shorter runs: each digit incremented
//   side : 'L' -> overflow d+s>=B writes "1" then (d+s-B)  (carry child on the left, like 9->10)
//          'R' -> writes (d+s-B) then "1"                   (carry child on the right)
//   N    : max generations ; seed: digit string (default "1")
// Output (one line): status, cycle info (Brent, exact), max length, mean length over windows,
// log-log growth exponent of the running max between N/100 and N.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define CAP 3000000
static unsigned char A[CAP], Bf[CAP], REF[CAP];
int main(int argc, char **argv) {
    int B = atoi(argv[1]), s = atoi(argv[2]), k = atoi(argv[3]); char side = argv[4][0];
    long long N = atoll(argv[5]);
    unsigned char *x = A, *t = Bf; int L = 0;
    const char *seed = argc > 6 ? argv[6] : "1";
    for (const char *p = seed; *p; p++) x[L++] = (*p >= 'a') ? *p - 'a' + 10 : *p - '0';
    int refL = L; memcpy(REF, x, L); long long refn = 0;
    int mx = L; long long mxAt = 0; long long mx100 = -1;
    double w1 = 0, w2 = 0; long long c1 = 0, c2 = 0;
    for (long long n = 0; n < N; n++) {
        int tl = 0;
        for (int i = 0, j; i < L; i = j) {
            unsigned char c = x[i];
            for (j = i + 1; j < L && x[j] == c; j++);
            if (j - i >= k) { if (getenv("COLLAPSE")) { int v = c + s; if (v >= B) { t[tl++] = 1; t[tl++] = v - B; } else t[tl++] = v; } continue; }
            for (int q = i; q < j; q++) {
                int v = c + s;
                if (v >= B) { int C = getenv("CARRY") ? atoi(getenv("CARRY")) : 1; if (side == 'L') { t[tl++] = C; t[tl++] = v - B; } else { t[tl++] = v - B; t[tl++] = 1; } }
                else t[tl++] = v;
            }
            if (tl > CAP - 64) { printf("FAST_GROWTH n=%lld L>%d\n", n, CAP); return 0; }
        }
        unsigned char *y = x; x = t; t = y; L = tl;
        long long m = n + 1;
        if (L == 0) { printf("DIES at n=%lld max=%d\n", m, mx); return 0; }
        if (L > mx) { mx = L; mxAt = m; }
        if (m == N / 100) mx100 = mx;
        { static double ws = 0; static long long wc = 0; static int wmx = 0, wmn = 1 << 30; ws += L; wc++; if (L > wmx) wmx = L; if (L < wmn) wmn = L;
          if (m % 1000000 == 0) { printf("WIN %lld mean=%.1f min=%d max=%d recordmax=%d\n", m, ws / wc, wmn, wmx, mx); fflush(stdout); ws = 0; wc = 0; wmx = 0; wmn = 1 << 30; } }
        if (m > N / 2) { w2 += L; c2++; } else if (m > N / 4) { w1 += L; c1++; }
        if (L == refL && memcmp(x, REF, L) == 0) { printf("CYCLE period=%lld (entered by %lld) max=%d L=%d\n", m - refn, refn, mx, L); return 0; }
        if ((m & (m - 1)) == 0) { memcpy(REF, x, L); refL = L; refn = m; }
    }
    double expo = (mx100 > 0) ? log((double)mx / mx100) / log(100.0) : 0;
    printf("OPEN N=%lld max=%d at %lld mean[N/4,N/2]=%.1f mean[N/2,N]=%.1f maxGrowthExp=%.3f L=%d\n",
           N, mx, mxAt, c1 ? w1 / c1 : 0, c2 ? w2 / c2 : 0, expo, L);
}
