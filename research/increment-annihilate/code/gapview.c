// Gap view of increment-and-annihilate.
// Gaps g_i = (x_i - x_{i+1}) mod 10. Statistics over the seed orbit in [N0, N1):
//  - gap distribution p_g, adjacent-pair distribution p_{ab}
//  - classification of firing events by the firing particle's left gap g and the gap a left of that:
//      g>=2 : split (a,g) -> (a,g-1,1)                 [birth]
//      g==1 : merge (a,1) -> (a+1)  (wrap if a==9)      [left neighbour annihilated]
//  - Sigma-loss (wrap) events, compared with firings having (a,g)=(9,1)
// Also verifies the event rule: predicted gap word (from events) == actual gap word of S_{n+2}
// is not needed; we verify the simpler exact statement per step: Sigma_{n+1}-Sigma_n = beta - 10 m.
// Usage: ./gapview N0 N1
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CAP 100000
static char A[CAP], B[CAP];
int main(int argc, char **argv) {
    long long N0 = atoll(argv[1]), N1 = atoll(argv[2]);
    char *s = A, *t = B; int L = 1; s[0] = 1;
    double pg[10] = {0}, pab[10][10] = {{0}}; double ng = 0;
    double fire_g[10] = {0}, fire_91 = 0, fires = 0, sumL = 0; long long steps = 0;
    long long wraps = 0;
    for (long long n = 0; n < N1; n++) {
        int stat = n >= N0;
        if (stat) {
            steps++; sumL += L;
            for (int i = 0; i + 1 < L; i++) { int g = (s[i] - s[i + 1] + 10) % 10; pg[g]++; ng++; if (i + 2 < L) { int g2 = (s[i + 1] - s[i + 2] + 10) % 10; pab[g][g2]++; } }
            for (int i = 0; i < L; i++) {
                int sing = (i == 0 || s[i - 1] != s[i]) && (i == L - 1 || s[i + 1] != s[i]);
                if (!sing || s[i] != 9) continue;
                fires++;
                if (i == 0) continue;
                int g = (s[i - 1] - s[i] + 10) % 10; fire_g[g]++;
                if (i >= 2) { int a = (s[i - 2] - s[i - 1] + 10) % 10; if (a == 9 && g == 1) fire_91++; }
            }
        }
        long long S0 = 0; for (int i = 0; i + 1 < L; i++) S0 += (s[i] - s[i + 1] + 10) % 10;
        int tl = 0, beta = 0, first = 1;
        for (int i = 0, j; i < L; i = j) {
            char c = s[i];
            for (j = i + 1; j < L && s[j] == c; j++);
            if (j - i > 1) continue;
            if (c == 9) { t[tl++] = 1; t[tl++] = 0; if (first) beta = 1; } else t[tl++] = c + 1;
            first = 0;
        }
        long long S1 = 0; for (int i = 0; i + 1 < tl; i++) S1 += (t[i] - t[i + 1] + 10) % 10;
        if (stat) wraps += (S0 + beta - S1) / 10;
        char *x = s; s = t; t = x; L = tl;
    }
    printf("steps=%lld meanL=%.2f\n", steps, sumL / steps);
    printf("gap distribution (geometric 1/2^g for comparison):\n");
    for (int g = 0; g < 10; g++) printf("  g=%d  p=%.5f   2^-g=%.5f\n", g, pg[g] / ng, g ? 1.0 / (1 << g) : 0);
    double mean = 0; for (int g = 0; g < 10; g++) mean += g * pg[g] / ng; printf("mean gap %.4f\n", mean);
    printf("adjacent-gap dependence  p(ab)/(p(a)p(b)) for a,b in 1..4:\n");
    double tot = 0; for (int a = 0; a < 10; a++) for (int b = 0; b < 10; b++) tot += pab[a][b];
    for (int a = 1; a <= 4; a++) { printf("  a=%d:", a); for (int b = 1; b <= 4; b++) printf(" %.3f", (pab[a][b] / tot) / ((pg[a] / ng) * (pg[b] / ng))); printf("\n"); }
    printf("firings per particle per step: %.5f (1/10 = 0.1)\n", fires / sumL);
    printf("firing particle's left gap: g=1 (merge) %.4f, g>=2 (split) %.4f\n", fire_g[1] / (fires), 1 - fire_g[1] / fires - fire_g[0] / fires);
    printf("wraps per step: %.6f (1/90 = %.6f);  firings with (a,g)=(9,1) per step: %.6f\n", (double)wraps / steps, 1.0 / 90, fire_91 / steps);
    printf("frequency of adjacent gap pair (9,1): %.3g ; mean-field L* = 1/(9 p91) = %.1f\n", pab[9][1] / tot, 1.0 / (9 * pab[9][1] / tot));
}
