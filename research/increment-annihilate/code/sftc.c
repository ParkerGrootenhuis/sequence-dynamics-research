// Block-language closure under F (exact, unconditional), C version of sft_iter.py.
// Lang(A) = finite strings S such that every length-l window of "^S$" is in A
//           (or "^S$" itself is in A when shorter than l).
// F has radius 1 with variable-length output, so all output windows of F(Lang(A)) are enumerated
// exactly by a search over (last l-1 input symbols, last l-1 output symbols, output length capped).
// Each pass adds every new output window to A; at a fixed point F(Lang(A)) is inside Lang(A).
// Then: if no window of A begins "^dd" (leftmost digit in a run), the leftmost digit of every string
// in Lang(A) survives, and since S_1 is in Lang(A), the seed orbit never dies.
// Usage: ./sftc blocks_file l
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define CARET 10
#define DOLLAR 11
typedef uint64_t u64;
// ---- generic hash set of u64 keys (0 = empty; keys are always >= 1) ----
typedef struct { u64 *t; u64 mask, n; } Set;
static void sinit(Set *s, int bits) { s->t = calloc((size_t)1 << bits, 8); s->mask = ((u64)1 << bits) - 1; s->n = 0; }
static u64 mix(u64 x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
static int shas(Set *s, u64 k) { u64 i = mix(k) & s->mask; while (s->t[i]) { if (s->t[i] == k) return 1; i = (i + 1) & s->mask; } return 0; }
static int sadd(Set *s, u64 k) { u64 i = mix(k) & s->mask; while (s->t[i]) { if (s->t[i] == k) return 0; i = (i + 1) & s->mask; } s->t[i] = k; s->n++; if (s->n * 10 > (s->mask + 1) * 7) { fprintf(stderr, "set full\n"); exit(1); } return 1; }
// ---- words: up to 15 symbols, encoded base 13 with leading 1 ----
static u64 enc(const int *w, int n) { u64 k = 1; for (int i = 0; i < n; i++) k = k * 13 + (u64)(w[i] + 1); return k; }
static int dec(u64 k, int *w) { int b[20], n = 0; while (k > 1) { b[n++] = (int)(k % 13) - 1; k /= 13; } for (int i = 0; i < n; i++) w[i] = b[n - 1 - i]; return n; }
// product state: input tail (<= l-1 symbols), output tail (<= l-1 symbols), output length capped at l
typedef struct { u64 in, out; int olen; } St;
static St *Q; static size_t qcap;
// hash set of states (pair of u64 + olen folded)
typedef struct { u64 *a, *b; u64 mask, n; } PSet;
static void pinit(PSet *s, int bits) { s->a = calloc((size_t)1 << bits, 8); s->b = calloc((size_t)1 << bits, 8); s->mask = ((u64)1 << bits) - 1; s->n = 0; }
static int padd(PSet *s, u64 x, u64 y) { u64 i = mix(x * 31 + mix(y)) & s->mask; while (s->a[i]) { if (s->a[i] == x && s->b[i] == y) return 0; i = (i + 1) & s->mask; } s->a[i] = x; s->b[i] = y; s->n++; if (s->n * 10 > (s->mask + 1) * 7) { fprintf(stderr, "state set full\n"); exit(1); } return 1; }

static int L;
static Set Afull, Ashort, Pref, Bad;
static int outof(int left, int x, int right, int *o) {   // output of digit x given neighbours; returns count
    if (x == left || x == right) return 0;
    if (x == 9) { o[0] = 1; o[1] = 0; return 2; }
    o[0] = x + 1; return 1;
}
static void build_pref(void) {
    sinit(&Pref, 26);
    for (int pass = 0; pass < 2; pass++) {
        Set *S = pass ? &Ashort : &Afull;
        for (u64 i = 0; i <= S->mask; i++) if (S->t[i]) { int w[20]; int n = dec(S->t[i], w); for (int k = 1; k <= n; k++) sadd(&Pref, enc(w, k)); }
    }
}
static long long check(int bits) {
    PSet seen; pinit(&seen, bits);
    size_t qh = 0, qt = 0;
    int w0[1] = {CARET};
    u64 s_in = enc(w0, 1), s_out = enc(w0, 1);
    padd(&seen, s_in, s_out * 16 + 1);
    Q[qt++] = (St){s_in, s_out, 1};
    long long newbad = 0;
    while (qh < qt) {
        St st = Q[qh++];
        int in[20], out[20]; int ni = dec(st.in, in), no = dec(st.out, out);
        for (int y = 0; y <= 11; y++) {
            if (y == CARET) continue;
            int nin[20]; memcpy(nin, in, ni * sizeof(int)); nin[ni] = y; int nn = ni + 1;
            u64 key = enc(nin, nn);
            int nexti[20], nnext;
            if (nn == L) { if (!shas(&Afull, key)) continue; memcpy(nexti, nin + 1, (L - 1) * sizeof(int)); nnext = L - 1; }
            else { if (!shas(&Pref, key)) continue; if (y == DOLLAR && !shas(&Ashort, key)) continue; memcpy(nexti, nin, nn * sizeof(int)); nnext = nn; }
            int x = in[ni - 1];
            int em[4], ne = 0;
            if (x != CARET) { int left = ni >= 2 ? in[ni - 2] : -1; ne = outof(left, x, y, em); }
            if (y == DOLLAR) em[ne++] = DOLLAR;
            int o[24]; memcpy(o, out, no * sizeof(int)); int on = no, olen = st.olen;
            for (int e = 0; e < ne; e++) {
                o[on++] = em[e]; olen++;
                if (on == L) { u64 k = enc(o, L); if (!shas(&Afull, k)) { if (sadd(&Bad, k)) newbad++; } memmove(o, o + 1, (L - 1) * sizeof(int)); on = L - 1; }
            }
            if (y == DOLLAR) { if (olen < L) { u64 k = enc(o, on); if (!shas(&Ashort, k)) { if (sadd(&Bad, k)) newbad++; } } continue; }
            if (olen > L) olen = L;
            u64 a = enc(nexti, nnext), b = enc(o, on) * 16 + (u64)olen;
            if (padd(&seen, a, b)) { if (qt >= qcap) { fprintf(stderr, "queue full\n"); exit(1); } Q[qt++] = (St){a, enc(o, on), olen}; }
        }
    }
    fprintf(stderr, "    product states explored: %zu\n", qt);
    free(seen.a); free(seen.b);
    return newbad;
}
int main(int argc, char **argv) {
    L = atoi(argv[2]);
    int bits = argc > 3 ? atoi(argv[3]) : 26;
    sinit(&Afull, 26); sinit(&Ashort, 20);
    FILE *f = fopen(argv[1], "r"); char line[64];
    while (fgets(line, sizeof line, f)) {
        int w[20], n = 0;
        for (char *p = line; *p && *p != '\n'; p++) w[n++] = (*p == '^') ? CARET : (*p == '$') ? DOLLAR : *p - '0';
        if (n == L) sadd(&Afull, enc(w, n)); else if (n > 0) sadd(&Ashort, enc(w, n));
    }
    fclose(f);
    qcap = (size_t)1 << bits; Q = malloc(qcap * sizeof(St));
    for (int it = 1; it < 50; it++) {
        build_pref();
        sinit(&Bad, 24);
        long long nb = check(bits);
        // count windows starting ^ d d among A and Bad
        long long dd = 0;
        Set *SS[2] = {&Afull, &Bad};
        for (int z = 0; z < 2; z++) for (u64 i = 0; i <= SS[z]->mask; i++) if (SS[z]->t[i]) { int w[20]; int n = dec(SS[z]->t[i], w); if (n >= 3 && w[0] == CARET && w[1] == w[2] && w[1] < 10) dd++; }
        printf("iter %d: |A| = %llu full + %llu short, new windows %lld, windows starting ^dd: %lld\n", it, (unsigned long long)Afull.n, (unsigned long long)Ashort.n, nb, dd);
        fflush(stdout);
        if (dd) { printf("FAIL: the closed language would allow the leftmost digit to be in a run.\n"); return 0; }
        if (nb == 0) { printf("CLOSED: F(Lang(A)) is contained in Lang(A), and no window starts ^dd.\n"); return 0; }
        for (u64 i = 0; i <= Bad.mask; i++) if (Bad.t[i]) { int w[20]; int n = dec(Bad.t[i], w); if (n == L) sadd(&Afull, Bad.t[i]); else sadd(&Ashort, Bad.t[i]); }
        free(Bad.t); free(Pref.t);
    }
}
