// Plant a stretch of crystal A (k copies of one of its 7 time-states) inside a real state and track the
// longest crystal-matching stretch over time.
// Usage: ./domain base_state_file pos q k T every     (crystal states read from P7.txt)
// Output: "t L longest left right" every `every` steps (left/right = position of the stretch).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CAP 200000
static char A[CAP], B[CAP];
static char st[16][64]; static int ns = 0, pl[16];
static void longest(const char *s, int L, int *best, int *bl) {
    *best = 0; *bl = 0;
    for (int i = 0; i < L; i++) {
        if (L - i <= *best) break;
        for (int q = 0; q < ns; q++) for (int r = 0; r < pl[q]; r++) {
            if (s[i] != st[q][r]) continue;
            int j = 0; while (i + j < L && s[i + j] == st[q][(r + j) % pl[q]]) j++;
            if (j > *best) { *best = j; *bl = i; }
        }
    }
}
int main(int argc, char **argv) {
    FILE *f = fopen("P7.txt", "r"); while (ns < 16 && fscanf(f, "%63s", st[ns]) == 1) { pl[ns] = strlen(st[ns]); for (int i = 0; i < pl[ns]; i++) st[ns][i] -= '0'; ns++; } fclose(f);
    FILE *g = fopen(argv[1], "r"); char buf[CAP]; fscanf(g, "%s", buf); fclose(g);
    int pos = atoi(argv[2]), q = atoi(argv[3]), k = atoi(argv[4]); long long T = atoll(argv[5]), every = atoll(argv[6]);
    char *s = A, *t = B; int L = 0;
    int bl = strlen(buf); if (pos > bl) pos = bl;
    for (int i = 0; i < pos; i++) s[L++] = buf[i] - '0';
    for (int c = 0; c < k; c++) for (int i = 0; i < pl[q]; i++) s[L++] = st[q][i];
    for (int i = pos; i < bl; i++) s[L++] = buf[i] - '0';
    for (long long n = 0; n <= T; n++) {
        if (n % every == 0) { int b, p; longest(s, L, &b, &p); printf("%lld %d %d %d %d\n", n, L, b, p, p + b); }
        int tl = 0;
        for (int i = 0, j; i < L; i = j) { char c = s[i]; for (j = i + 1; j < L && s[j] == c; j++); if (j - i > 1) continue; if (c == 9) { t[tl++] = 1; t[tl++] = 0; } else t[tl++] = c + 1; }
        if (tl == 0) { printf("DIED\n"); return 0; }
        char *x = s; s = t; t = x; L = tl;
    }
}
