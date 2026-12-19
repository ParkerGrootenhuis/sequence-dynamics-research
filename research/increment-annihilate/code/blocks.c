// Collect all distinct length-l windows of "^S_n$" for n = 0..N (whole word if shorter).
// Symbols: digits '0'..'9', '^', '$'. Prints one block per line.
// Usage: ./blocks l N
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define CAP 100000
#define HS (1u << 24)
static char A[CAP], B[CAP], W[CAP];
static uint64_t *tab; static unsigned char *used; static long long cnt = 0;
static void add(uint64_t key) {
    uint64_t h = key * 0x9E3779B97F4A7C15ULL; unsigned i = (unsigned)(h >> 40) & (HS - 1);
    while (used[i]) { if (tab[i] == key) return; i = (i + 1) & (HS - 1); }
    used[i] = 1; tab[i] = key; cnt++;
}
int main(int argc, char **argv) {
    int l = atoi(argv[1]); long long N = atoll(argv[2]);
    tab = malloc(sizeof(uint64_t) * HS); used = calloc(HS, 1);
    char *s = A, *t = B; int L = 1; s[0] = 1;
    for (long long n = 0; n <= N; n++) {
        int m = 0; W[m++] = 10; for (int i = 0; i < L; i++) W[m++] = s[i]; W[m++] = 11;
        if (m < l) { uint64_t k = 1; for (int i = 0; i < m; i++) k = k * 13 + W[i] + 1; add(k); }
        else for (int i = 0; i + l <= m; i++) { uint64_t k = 1; for (int j = 0; j < l; j++) k = k * 13 + W[i + j] + 1; add(k); }
        int tl = 0;
        for (int i = 0, j; i < L; i = j) {
            char c = s[i];
            for (j = i + 1; j < L && s[j] == c; j++);
            if (j - i > 1) continue;
            if (c == 9) { t[tl++] = 1; t[tl++] = 0; } else t[tl++] = c + 1;
        }
        char *x = s; s = t; t = x; L = tl;
    }
    for (unsigned i = 0; i < HS; i++) if (used[i]) {
        uint64_t k = tab[i]; char buf[64]; int b = 0;
        while (k > 1) { int d = (int)(k % 13) - 1; buf[b++] = d < 10 ? '0' + d : (d == 10 ? '^' : '$'); k /= 13; }
        for (int j = b - 1; j >= 0; j--) putchar(buf[j]); putchar('\n');
    }
    fprintf(stderr, "distinct blocks: %lld\n", cnt);
}
