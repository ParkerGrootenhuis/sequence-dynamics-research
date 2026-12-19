// Verify the gap-charge identity  Sigma_{n+1} = Sigma_n + beta_n - 10 m_n - rho_n,  m_n >= 0,
// where Sigma(S) = sum_i ((x_i - x_{i+1}) mod 10), beta_n = 1 iff the first surviving particle
// of S_n is a singleton 9, rho_n = gaps dropped at the two ends (erased runs at the boundary).
// Usage: ./charge N
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CAP 100000
static char A[CAP], B[CAP], keep[CAP];
static long long sigma(const char *s, int L) { long long r = 0; for (int i = 0; i + 1 < L; i++) r += ((s[i] - s[i + 1]) % 10 + 10) % 10; return r; }
int main(int argc, char **argv) {
    long long N = atoll(argv[1]);
    char *s = A, *t = B; int L = 1; s[0] = 1;
    long long sumBeta = 0, sumM = 0, sumRho = 0, mhist[8] = {0}, bad = 0;
    double sumRatio = 0; long long cnt = 0; static double binW[64], binN[64], binF[64];
    for (long long n = 0; n < N; n++) {
        long long S0 = sigma(s, L);
        int tl = 0;
        for (int i = 0, j; i < L; i = j) {
            char c = s[i];
            for (j = i + 1; j < L && s[j] == c; j++);
            int sing = (j - i == 1);
            for (int q = i; q < j; q++) keep[q] = sing;
            if (!sing) continue;
            if (c == 9) { t[tl++] = 1; t[tl++] = 0; } else t[tl++] = c + 1;
        }
        int first = -1, last = -1;
        for (int i = 0; i < L; i++) if (keep[i]) { if (first < 0) first = i; last = i; }
        long long rho = 0; int beta = 0;
        if (first < 0) rho = S0; else {
            for (int i = 0; i < first; i++) rho += ((s[i] - s[i + 1]) % 10 + 10) % 10;
            for (int i = last; i + 1 < L; i++) rho += ((s[i] - s[i + 1]) % 10 + 10) % 10;
            beta = (s[first] == 9);
        }
        long long S1 = sigma(t, tl);
        long long diff = S0 + beta - rho - S1;
        if (diff < 0 || diff % 10) { bad++; if (bad < 5) printf("identity fails n=%lld diff=%lld\n", n, diff); }
        long long m = diff / 10; mhist[m < 7 ? m : 7]++;
        sumBeta += beta; sumM += m; sumRho += rho; if (n > 1000000) { int b = L / 25; if (b > 63) b = 63; binW[b] += m; binN[b] += 1; }
        if (n > 1000) { sumRatio += (double)S0 / (L > 1 ? L - 1 : 1); cnt++; }
        char *x = s; s = t; t = x; L = tl;
    }
    printf("N=%lld failures=%lld  total beta=%lld (rate %.5f)  total m=%lld (rate %.6f)  total rho=%lld\n", N, bad, sumBeta, (double)sumBeta / N, sumM, (double)sumM / N, sumRho);
    printf("final Sigma=%lld L=%d ; check Sigma_N = 0 + beta - 10m - rho: %lld\n", sigma(s, L), L, sumBeta - 10 * sumM - sumRho);
    printf("mean gap Sigma/(L-1) = %.4f\n", sumRatio / cnt);
    for (int b = 6; b < 24; b++) if (binN[b] > 10000) printf("L in [%d,%d): steps %.0f  wraps/step %.5f  wraps/step/L %.3g\n", b*25, b*25+25, binN[b], binW[b]/binN[b], binW[b]/binN[b]/(b*25+12.5));
    printf("m histogram:"); for (int i = 0; i < 8; i++) printf(" %d:%lld", i, mhist[i]); printf("\n");
}
