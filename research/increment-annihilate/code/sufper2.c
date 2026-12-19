// Minimal period (word period) of the time series of the last-k label suffix,
// over window [T0, T0+W), for several k. Also same for prefix (first k labels).
// Usage: ./sufper T0 W k1 k2 ...    (negative k => prefix of length |k|)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define CAP 1000000
static long long STRIDE = 1;
static char A[CAP], B[CAP];
static uint64_t hsh(const char *s, int L, int k, long long n, int pre) {
    if (L < k) return 0x9e3779b97f4a7c15ULL ^ (uint64_t)L;
    uint64_t h = 1469598103934665603ULL; int st = pre ? 0 : L - k;
    int sh = (int)(n % 10);
    for (int i = st; i < st + k; i++) { int lab = (s[i] - sh + 10) % 10; h = (h ^ (uint64_t)(lab + 1)) * 1099511628211ULL; }
    return h;
}
int main(int argc, char **argv) {
    long long T0 = atoll(argv[1]), W = atoll(argv[2]); STRIDE = atoll(getenv("STRIDE"));
    int nk = argc - 3; int ks[16];
    for (int i = 0; i < nk; i++) ks[i] = atoi(argv[3 + i]);
    uint64_t **H = malloc(nk * sizeof(void *));
    for (int i = 0; i < nk; i++) H[i] = malloc(W * sizeof(uint64_t));
    char *s = A, *t = B; int L = 1; s[0] = 1;
    for (long long n = 0; n < T0 + W * STRIDE; n++) {
        if (n >= T0 && (n - T0) % STRIDE == 0) for (int i = 0; i < nk; i++) H[i][(n - T0) / STRIDE] = hsh(s, L, abs(ks[i]), n, ks[i] < 0);
        int tl = 0;
        for (int i = 0, j; i < L; i = j) {
            char c = s[i];
            for (j = i + 1; j < L && s[j] == c; j++);
            if (j - i > 1) continue;
            if (c == 9) { t[tl++] = 1; t[tl++] = 0; } else t[tl++] = c + 1;
        }
        char *x = s; s = t; t = x; L = tl;
    }
    int *pi = malloc(W * sizeof(int));
    for (int q = 0; q < nk; q++) {
        uint64_t *h = H[q]; pi[0] = 0;
        for (long long i = 1; i < W; i++) {
            int j = pi[i - 1];
            while (j > 0 && h[i] != h[j]) j = pi[j - 1];
            if (h[i] == h[j]) j++;
            pi[i] = j;
        }
        long long p = W - pi[W - 1];
        printf("k=%d window=[%lld,%lld) minimal period=%lld%s\n", ks[q], T0, T0 + W, p, p * 2 > W ? " (NOT periodic within window)" : "");
    }
}
