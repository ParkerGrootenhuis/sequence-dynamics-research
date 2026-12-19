// Evolve an arbitrary digit string under F.
// Usage: ./evolve STRING T [every]   -> prints "n L string" every `every` steps (default only final)
// STRING "-" reads from stdin. Prints "DIED n" if string becomes empty.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CAP 4000000
static char A[CAP], B[CAP];
int main(int argc, char **argv) {
    char *s = A, *t = B; int L = 0;
    if (!strcmp(argv[1], "-")) { int c; while ((c = getchar()) != EOF) if (c >= '0' && c <= '9') s[L++] = c - '0'; }
    else for (char *p = argv[1]; *p; p++) s[L++] = *p - '0';
    long long T = atoll(argv[2]), every = argc > 3 ? atoll(argv[3]) : T;
    for (long long n = 0; n <= T; n++) {
        if (n % every == 0 || n == T) { printf("%lld %d ", n, L); for (int i = 0; i < L; i++) putchar('0' + s[i]); putchar('\n'); }
        if (n == T) break;
        if (L == 0) { printf("DIED %lld\n", n); return 0; }
        int tl = 0;
        for (int i = 0, j; i < L; i = j) {
            char c = s[i];
            for (j = i + 1; j < L && s[j] == c; j++);
            if (j - i > 1) continue;
            if (c == 9) { t[tl++] = 1; t[tl++] = 0; } else t[tl++] = c + 1;
            if (tl > CAP - 4) { printf("OVERFLOW %lld\n", n); return 0; }
        }
        char *x = s; s = t; t = x; L = tl;
    }
}
