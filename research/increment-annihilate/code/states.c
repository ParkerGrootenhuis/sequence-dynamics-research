// Print full states S_n for n = n0, n0+step, ..., <= n1 (digits, or labels with -l)
// Label of a digit d at time n is (d - n) mod 10 ; labels are invariant per particle.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CAP 1000000
static char A[CAP], B[CAP];
int main(int argc, char **argv) {
    long long n0 = atoll(argv[1]), step = atoll(argv[2]), n1 = atoll(argv[3]);
    int lab = argc > 4 && !strcmp(argv[4], "-l");
    char *s = A, *t = B; int L = 1; s[0] = 1;
    for (long long n = 0; n <= n1; n++) {
        if (n >= n0 && (n - n0) % step == 0) {
            printf("%lld %d ", n, L);
            for (int i = 0; i < L; i++) putchar('0' + (lab ? (int)(((s[i] - n) % 10 + 10) % 10) : s[i]));
            putchar('\n');
        }
        int tl = 0;
        for (int i = 0, j; i < L; i = j) {
            char c = s[i];
            for (j = i + 1; j < L && s[j] == c; j++);
            if (j - i > 1) continue;
            if (c == 9) { t[tl++] = 1; t[tl++] = 0; } else t[tl++] = c + 1;
        }
        char *x = s; s = t; t = x; L = tl;
    }
}
