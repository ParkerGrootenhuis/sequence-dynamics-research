// Exhaustive classification of "crystals" = periodic orbits of F on CYCLIC strings.
// On a cycle Sigma (sum of gaps) is a multiple of 10 and never increases, and a periodic orbit has constant
// Sigma, so periodic orbits are exactly the wrap-free cyclic states.
// Starts: every cyclic digit string whose gaps are all in 1..9 and sum to SIG (all digit offsets),
// i.e. every zero-free cyclic configuration with that Sigma. Each start is iterated (with memoisation over
// canonical rotations) until it dies or enters a cycle. Usage: ./crystals SIG
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXL 64
#define HS (1u << 26)
typedef struct { uint64_t h1, h2; int id; } Ent;
static Ent *tab;
static int nOrb = 0;
typedef struct { int sigma, period, lmin, lmax, primitive, basin, shift; char rep[MAXL + 1]; int repL; } Orb;
static Orb orbs[200000];

static void canon(const char *s, int n, char *out) {   // least rotation (n small: O(n^2))
    int best = 0;
    for (int r = 1; r < n; r++) for (int i = 0; i < n; i++) { char a = s[(r + i) % n], b = s[(best + i) % n]; if (a != b) { if (a < b) best = r; break; } }
    for (int i = 0; i < n; i++) out[i] = s[(best + i) % n];
}
static void hsh(const char *s, int n, uint64_t *a, uint64_t *b) {
    uint64_t x = 1469598103934665603ULL ^ n, y = 0x9E3779B97F4A7C15ULL + n;
    for (int i = 0; i < n; i++) { x = (x ^ (uint64_t)(s[i] + 1)) * 1099511628211ULL; y = (y + s[i] + 7) * 0xff51afd7ed558ccdULL; y ^= y >> 29; }
    *a = x; *b = y | 1;
}
static Ent *lookup(uint64_t a, uint64_t b, int create) {
    uint32_t i = (uint32_t)(a >> 38) & (HS - 1);
    while (tab[i].h2) { if (tab[i].h1 == a && tab[i].h2 == b) return &tab[i]; i = (i + 1) & (HS - 1); }
    if (!create) return NULL;
    tab[i].h1 = a; tab[i].h2 = b; tab[i].id = -2; return &tab[i];
}
static int stepc(const char *s, int n, char *t) {   // cyclic F; returns new length, 0 if dies
    int st = -1; for (int i = 0; i < n; i++) if (s[i] != s[(i + n - 1) % n]) { st = i; break; }
    if (st < 0) return 0;   // all equal (n>=2) -> erased ; n==1 handled: single digit has itself as both neighbours
    char u[2 * MAXL + 4]; for (int i = 0; i < n; i++) u[i] = s[(st + i) % n];
    int tl = 0;
    for (int i = 0, j; i < n; i = j) { char c = u[i]; for (j = i + 1; j < n && u[j] == c; j++); if (j - i > 1) continue; if (c == 9) { t[tl++] = 1; t[tl++] = 0; } else t[tl++] = c + 1; if (tl > 2 * MAXL) return -1; }
    return tl;
}
static int sig(const char *s, int n) { int r = 0; for (int i = 0; i < n; i++) r += ((s[i] - s[(i + 1) % n]) % 10 + 10) % 10; return r; }

static char path[100000][MAXL + 1]; static int pathL[100000]; static Ent *pathE[100000];
static long long starts = 0, died = 0, overflow = 0;

static void run_from(const char *s0, int n0) {
    char cur[2 * MAXL + 8], nxt[2 * MAXL + 8], cn[MAXL + 1]; int n = n0; memcpy(cur, s0, n);
    int plen = 0; int result;
    for (;;) {
        if (n == 0) { result = -1; break; }
        if (n > MAXL) { result = -3; overflow++; break; }
        canon(cur, n, cn); uint64_t a, b; hsh(cn, n, &a, &b);
        Ent *e = lookup(a, b, 1);
        if (e->id >= 0 || e->id == -1 || e->id == -3) { result = e->id; break; }
        if (e->id == -4) {   // on current path: new cycle
            int k = plen - 1; while (pathE[k] != e) k--;
            Orb *o = &orbs[nOrb]; o->period = plen - k; o->lmin = 1 << 30; o->lmax = 0;
            for (int q = k; q < plen; q++) { if (pathL[q] < o->lmin) o->lmin = pathL[q]; if (pathL[q] > o->lmax) o->lmax = pathL[q]; }
            o->sigma = sig(path[k], pathL[k]);
            // representative: shortest, then lexicographically smallest state
            int bq = k; for (int q = k; q < plen; q++) if (pathL[q] < pathL[bq] || (pathL[q] == pathL[bq] && memcmp(path[q], path[bq], pathL[q]) < 0)) bq = q;
            memcpy(o->rep, path[bq], pathL[bq]); o->repL = pathL[bq]; o->rep[o->repL] = 0;
            // primitive: block not a power of a shorter block
            o->primitive = 1; int L0 = pathL[bq];
            for (int d = 1; d < L0; d++) if (L0 % d == 0) { int ok = 1; for (int i = d; i < L0 && ok; i++) if (path[bq][i] != path[bq][i - d]) ok = 0; if (ok) { o->primitive = 0; break; } }
            o->basin = 0;
            for (int q = k; q < plen; q++) pathE[q]->id = nOrb;
            result = nOrb; nOrb++; plen = k; break;
        }
        e->id = -4; pathE[plen] = e; memcpy(path[plen], cn, n); pathL[plen] = n; plen++;
        if (plen >= 100000) { fprintf(stderr, "path too long\n"); exit(1); }
        int m = stepc(cur, n, nxt);
        if (m < 0) { result = -3; overflow++; break; }
        memcpy(cur, nxt, m); n = m;
    }
    for (int q = 0; q < plen; q++) pathE[q]->id = result;
    if (result >= 0) orbs[result].basin++; else if (result == -1) died++;
}

static int G[MAXL];
static void gen(int pos, int rem, int SIG) {
    if (rem == 0) {
        int n = pos; if (n < 1) return;
        for (int off = 0; off < 10; off++) {
            char s[MAXL]; s[0] = off; for (int i = 1; i < n; i++) s[i] = ((s[i - 1] - G[i - 1]) % 10 + 10) % 10;
            if (n == 1) continue;
            starts++; run_from(s, n);
        }
        return;
    }
    for (int g = 1; g <= 9 && g <= rem; g++) { G[pos] = g; gen(pos + 1, rem - g, SIG); }
}
int main(int argc, char **argv) {
    int SIG = atoi(argv[1]);
    tab = calloc(HS, sizeof(Ent));
    if (argc > 2) {   // random sampling mode: argv[2] = number of random zero-free starts
        long long M = atoll(argv[2]); srand(argc > 3 ? atoi(argv[3]) : 12345);
        for (long long q = 0; q < M; q++) {
            int rem = SIG, n = 0; while (rem > 0) { int g = 1 + rand() % 9; if (g > rem) g = rem; G[n++] = g; rem -= g; if (n >= MAXL - 1) break; }
            if (rem) continue;
            char st[MAXL]; st[0] = rand() % 10; for (int i = 1; i < n; i++) st[i] = ((st[i - 1] - G[i - 1]) % 10 + 10) % 10;
            if (n < 2) continue; starts++; run_from(st, n);
        }
    } else gen(0, SIG, SIG);
    printf("Sigma=%d: %lld starts, %lld died, %lld overflow, %d periodic orbits found\n", SIG, starts, died, overflow, nOrb);
    for (int i = 0; i < nOrb; i++) {
        Orb *o = &orbs[i];
        printf("orbit %d: Sigma=%d period=%d length %d-%d %s basin=%d rep=", i, o->sigma, o->period, o->lmin, o->lmax, o->primitive ? "primitive" : "REPEATED", o->basin);
        for (int j = 0; j < o->repL; j++) putchar('0' + o->rep[j]); putchar('\n');
    }
}
