// The parameter-free model of LARGE_SLIPS.md, part 3: counts and digits are taken as independent of each other,
// each with the correlations it has inside a block of K neighbours.
//
// Usage: ./slip_blocks K [SEED]     (K = 1..7; SEED > 0 starts from random tables instead of uniform ones)
// Iterates the two tables until they stop changing and prints the growth per step. Written for this repository
// from the description in issue 59, and used to check the figures given there.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;
typedef vector<double> Table;                                // blocks as base-3 numbers, digits 0 1 2 for 1 2 3
static int power(int a) { int r = 1; while (a--) r *= 3; return r; }
static void unpack(int x, int n, int* d) { for (int i = n - 1; i >= 0; i--) { d[i] = x % 3; x /= 3; } }

int main(int argc, char** argv) {
    const int K = argc > 1 ? atoi(argv[1]) : 0, seed = argc > 2 ? atoi(argv[2]) : 0;
    if (K < 1 || K > 7) { puts("usage: slip_blocks K [SEED], K = 1..7"); return 2; }
    const int M = max(K, 2); mt19937 rng(seed); int c[9], v[8];
    Table counts(power(K), 0), values(power(M), 0);
    auto start = [&] { return seed ? 1. + rng() % 1000 : 1.; };
    auto normalise = [](Table& t) { double s = 0; for (double x : t) s += x; for (double& x : t) x /= s; };
    for (double& x : counts) x = start();
    for (int y = 0; y < power(M); y++) { unpack(y, M, v); bool ok = true; for (int i = 1; i < M; i++) ok &= v[i] != v[i - 1]; if (ok) values[y] = start(); }
    normalise(counts); normalise(values);
    double growth = 0, change = 1; int round = 0;
    for (; change > 1e-13 && round < 1000; round++) {
        Table prefix(power(K - 1), 0), new_counts(counts.size(), 0), new_values(values.size(), 0); growth = 0;
        for (size_t x = 0; x < counts.size(); x++) prefix[x / 3] += counts[x];
        for (int x = 0; x < power(K + 1); x++) {             // one count more than the block, by the Markov rule
            const double shared = K == 1 ? 1 : prefix[x / 3 % power(K - 1)];
            if (shared <= 0) continue;
            const double w0 = counts[x / 3] * counts[x % power(K)] / shared;
            if (w0 <= 0) continue;
            unpack(x, K + 1, c);
            for (int y = 0; y < power(M); y++) {
                const double w = w0 * values[y];
                if (w <= 0) continue;
                unpack(y, M, v);
                int length[16], value[16], n = 0; bool split = false;
                for (int i = 0; i < K; i++) {                // new runs, from the one around v[0]
                    length[n] = (c[i] == v[i]) + (c[i + 1] == v[i]); value[n++] = v[i];
                    if (i + 1 < M && c[i + 1] != v[i] && c[i + 1] != v[i + 1]) { split |= i == 0; length[n] = 0; value[n++] = c[i + 1]; }
                }
                if (K == 1 && n == 1) value[n++] = v[1];     // pairs of values are needed even for K = 1
                if (K == 1) value[n] = v[1];
                for (int from = 0; from <= int(split); from++) {
                    int a = 0, b = 0;
                    for (int i = 0; i < K; i++) a = a * 3 + length[from + i];
                    for (int i = 0; i < M; i++) b = b * 3 + value[from + i];
                    new_counts[a] += w; new_values[b] += w; growth += w;
                }
            }
        }
        change = 0;
        for (size_t i = 0; i < counts.size(); i++) { new_counts[i] /= growth; change += fabs(new_counts[i] - counts[i]); }
        for (size_t i = 0; i < values.size(); i++) { new_values[i] /= growth; change += fabs(new_values[i] - values[i]); }
        counts.swap(new_counts); values.swap(new_values);
    }
    double p[3] = {}, q[3] = {};
    for (size_t x = 0; x < values.size(); x++) p[x / power(M - 1)] += values[x];
    for (size_t x = 0; x < counts.size(); x++) q[x / power(K - 1)] += counts[x];
    printf("K=%d: growth %.11f after %d rounds; p %.6f %.6f %.6f; q %.6f %.6f %.6f; 2 - 2 sum p q = %.11f\n", K, growth, round, p[0], p[1], p[2], q[0], q[1], q[2],
           2 - 2 * (p[0] * q[0] + p[1] * q[1] + p[2] * q[2]));
    return change > 1e-13;
}
