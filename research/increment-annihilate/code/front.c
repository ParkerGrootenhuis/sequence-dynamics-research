// Front-depth profile: at each n, P_n = common label-prefix length of S_n and S_{n-PL},
// Q_n = common label-suffix length of S_n and S_{n-PR}. Middle M_n = L_n - P_n - Q_n.
// Usage: ./front N PL PR   (prints window summaries every 1e6 and histograms at end)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define CAP 2048
int main(int argc, char **argv) {
    long long N = atoll(argv[1]); int PL = atoi(argv[2]), PR = atoi(argv[3]);
    int R = PL > PR ? PL : PR;
    char (*ring)[CAP] = calloc(R + 1, CAP); int *rl = calloc(R + 1, sizeof(int));
    char s[CAP], t[CAP]; int L = 1; s[0] = 1;
    long long hP[CAP] = {0}, hQ[CAP] = {0}, hM[CAP] = {0};
    double sP = 0, sQ = 0, sM = 0, sL = 0; long long c = 0; int minP = 1 << 30, minQ = 1 << 30;
    double cLM = 0, cLL = 0, cMM = 0;
    for (long long n = 0; n < N; n++) {
        // labels: store labels (digit - n mod 10) in ring
        int slot = n % (R + 1);
        int sh = n % 10;
        for (int i = 0; i < L; i++) ring[slot][i] = (s[i] - sh + 10) % 10;
        rl[slot] = L;
        if (n >= 1000000) {
            char *a = ring[slot]; int la = L;
            char *b = ring[(n - PL) % (R + 1)]; int lb = rl[(n - PL) % (R + 1)];
            int P = 0; while (P < la && P < lb && a[P] == b[P]) P++;
            b = ring[(n - PR) % (R + 1)]; lb = rl[(n - PR) % (R + 1)];
            int Q = 0; while (Q < la && Q < lb && a[la - 1 - Q] == b[lb - 1 - Q]) Q++;
            int M = L - P - Q; if (M < 0) M = 0;
            hP[P]++; hQ[Q]++; hM[M]++;
            sP += P; sQ += Q; sM += M; sL += L; c++; if (P < minP) minP = P; if (Q < minQ) minQ = Q;
            cLM += (double)L * M; cLL += (double)L * L; cMM += (double)M * M;
            if (n % 10000000 == 0) {
                printf("n=%lld meanL=%.1f meanPrefixFront=%.1f meanSuffixFront=%.1f meanMiddle=%.1f minP=%d minQ=%d\n", n, sL / c, sP / c, sQ / c, sM / c, minP, minQ);
                fflush(stdout);
            }
        }
        int tl = 0;
        for (int i = 0, j; i < L; i = j) {
            char ch = s[i];
            for (j = i + 1; j < L && s[j] == ch; j++);
            if (j - i > 1) continue;
            if (ch == 9) { t[tl++] = 1; t[tl++] = 0; } else t[tl++] = ch + 1;
        }
        memcpy(s, t, tl); L = tl;
    }
    double mL = sL / c, mM = sM / c;
    double corr = (cLM / c - mL * mM) / sqrt((cLL / c - mL * mL) * (cMM / c - mM * mM));
    printf("corr(L, middle)=%.4f\n", corr);
    FILE *f = fopen("front_hist.txt", "w");
    for (int i = 0; i < CAP; i++) if (hP[i] || hQ[i] || hM[i]) fprintf(f, "%d %lld %lld %lld\n", i, hP[i], hQ[i], hM[i]);
    fclose(f);
}
