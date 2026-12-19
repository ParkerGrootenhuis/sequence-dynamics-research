// Exact simulator for the increment-and-annihilate map F, seed "1".
// Usage: ./sim N [Ldump.bin] [check_identities_until]
// Prints records, window stats, annihilation run-length histogram,
// and performs exact Brent cycle detection (ref string at powers of two).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define CAP 1000000
static char A[CAP], Bf[CAP], REF[CAP];

int main(int argc, char **argv) {
    long long N = argc > 1 ? atoll(argv[1]) : 50000000LL;
    FILE *dump = (argc > 2 && strcmp(argv[2], "-")) ? fopen(argv[2], "wb") : NULL;
    long long chk = argc > 3 ? atoll(argv[3]) : 10000000LL;
    char *s = A, *t = Bf;
    int L = 1; s[0] = 1;            // digits stored as 0..9
    int refL = 1; memcpy(REF, s, 1); long long refn = 0;
    int maxL = 1; long long maxAt = 0;
    long long runhist[64] = {0}, runDigit[10] = {0};
    long long births = 0, anni = 0, ups = 0, downs = 0;
    double wsum = 0; int wmin = 1 << 30, wmax = 0; long long wcnt = 0;
    long long Lhist[2048] = {0};
    if (dump) { uint16_t v = L; fwrite(&v, 2, 1, dump); }
    for (long long n = 0; n < N; n++) {
        int Bn = 0, An = 0, tl = 0; long long sumk_d10 = 0;
        long long D = 0;
        int check = n < chk;
        if (check) for (int i = 0; i < L; i++) D += s[i];
        for (int i = 0, j; i < L; i = j) {
            char c = s[i];
            for (j = i + 1; j < L && s[j] == c; j++);
            int k = j - i;
            if (k > 1) { An += k; runhist[k < 63 ? k : 63]++; runDigit[(int)c]++; sumk_d10 += (long long)k * (c + 10); continue; }
            if (c == 9) { t[tl++] = 1; t[tl++] = 0; Bn++; }
            else t[tl++] = c + 1;
        }
        if (tl - L != Bn - An) { fprintf(stderr, "length identity fails n=%lld\n", n); return 1; }
        if (check) {
            long long D2 = 0; for (int i = 0; i < tl; i++) D2 += t[i];
            long long W = D + 9LL * L, W2 = D2 + 9LL * tl;
            if (W2 - W != (long long)L - sumk_d10) { fprintf(stderr, "W identity fails n=%lld\n", n); return 1; }
        }
        births += Bn; anni += An; ups += tl > L; downs += tl < L;
        char *tmp = s; s = t; t = tmp; L = tl;
        long long m = n + 1;
        if (L >= CAP - 10) { fprintf(stderr, "overflow\n"); return 1; }
        if (dump) { uint16_t v = L; fwrite(&v, 2, 1, dump); }
        Lhist[L < 2047 ? L : 2047]++;
        if (L > maxL) { maxL = L; maxAt = m; printf("RECORD %lld %d\n", m, L); }
        if (L == refL && memcmp(s, REF, L) == 0) {
            printf("CYCLE: state at %lld equals state at %lld, period %lld\n", m, refn, m - refn);
            fflush(stdout); return 0;
        }
        if ((m & (m - 1)) == 0) { memcpy(REF, s, L); refL = L; refn = m; }
        wsum += L; wcnt++; if (L < wmin) wmin = L; if (L > wmax) wmax = L;
        if (m % 1000000 == 0) {
            char pre[41], suf[41]; int p = L < 40 ? L : 40;
            for (int i = 0; i < p; i++) { pre[i] = '0' + s[i]; suf[i] = '0' + s[L - p + i]; }
            pre[p] = suf[p] = 0;
            printf("WIN %lld L=%d mean=%.1f min=%d max=%d pre=%s suf=%s\n", m, L, wsum / wcnt, wmin, wmax, pre, suf);
            wsum = 0; wcnt = 0; wmin = 1 << 30; wmax = 0; fflush(stdout);
        }
    }
    printf("DONE N=%lld L=%d max=%d at %lld births=%lld annihilated=%lld ups=%lld downs=%lld\n", N, L, maxL, maxAt, births, anni, ups, downs);
    printf("RUNHIST"); for (int k = 2; k < 64; k++) if (runhist[k]) printf(" %d:%lld", k, runhist[k]); printf("\n");
    printf("RUNDIGIT"); for (int d = 0; d < 10; d++) printf(" %d:%lld", d, runDigit[d]); printf("\n");
    FILE *h = fopen("Lhist.txt", "w"); for (int i = 0; i < 2048; i++) if (Lhist[i]) fprintf(h, "%d %lld\n", i, Lhist[i]); fclose(h);
    if (dump) fclose(dump);
    return 0;
}
