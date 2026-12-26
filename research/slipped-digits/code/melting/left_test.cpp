// MELTING.md, the left end: random tests that try to break the theorem. Slip S, digits 1..Q.  [Empirical]
//     g++ -O3 -fopenmp -std=c++20 -o left_test left_test.cpp && ./left_test S Q TRIES
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef pair<int,int> R; typedef vector<R> Row;   // digit, length
static int S, Q;
static bool frozen(const Row& w, int i) { int V = w[i].first, C = w[i + S].second, D = w[i + S + 1].second; return w[i].second == 1 + (C == V) + (D == V) && (D == V || D == w[i + 1].first); }
static Row step(const Row& w, vector<int>& from) { Row o; from.clear(); for (int i = 0; i + S + 1 < (int)w.size(); i++) { int V = w[i].first, C = w[i + S].second, D = w[i + S + 1].second; from.push_back(o.size()); o.push_back({V, 1 + (C == V) + (D == V)}); if (D != V && D != w[i + 1].first) o.push_back({D, 1}); } return o; }
int main(int c, char** a) { S = atoi(a[1]); Q = atoi(a[2]); long tries = atol(a[3]); int T = 24; long hist[40] = {}, bad = 0, steps = 0, full = 0; int over = -99;
#pragma omp parallel reduction(+ : hist[:40], bad, steps, full) reduction(max : over)
    { mt19937_64 g; auto r = [&](int n) { return int(g() % n); };
#pragma omp for schedule(dynamic, 1000)
      for (long q = 0; q < tries; q++) { g.seed(q * 1000 + S * 10 + Q); // a frozen row from right to left: the last S+1 runs are free, then every run is chosen so that it is frozen
        int len = (S + 1) * (T + 4), left = 2 * S + 6 + r(12); Row z; for (int i = 0; i < S + 2; i++) { int d; do d = 1 + r(Q); while (i && d == z.back().first); z.push_back({d, 1 + r(3)}); } bool ok = true;
        while ((int)z.size() < len + left) { int n = z.size(), C = z[n - S].second, D = z[n - S - 1].second, nx = z[n - 1].first; if ((int)z.size() >= len) { // to the left of the piece: anything, mostly almost frozen
                int d; do d = 1 + r(Q); while (d == nx); if (r(3) && D != nx) d = D; int k = 1 + (C == d) + (D == d); if (!r(4) || (int)z.size() == len) k = 1 + r(3); z.push_back({d, k}); continue; }
            int d = D; if (D == nx) do d = 1 + r(Q); while (d == nx); z.push_back({d, 1 + (C == d) + (D == d)}); }
        reverse(z.begin(), z.end()); Row w = z; int A = -1; for (int i = 0; i < left + 2 && A < 0; i++) { bool f = true; for (int j = i; j < left + S + 4 && f; j++) f = frozen(w, j); if (f) A = i; } if (A < 1) continue; // A = left end, there must be a run before it
        int total = 0, last = 0; for (int t = 0; t < T; t++) { vector<int> from; Row y = step(w, from); int at = from[A], b = at; for (int j = at; j < at + S + 2; j++) if (!frozen(y, j)) ok = false; while (b > 0 && frozen(y, b - 1)) b--; if (b == 0) break; int gain = at - b; steps++; hist[min(gain, 39)]++; full += gain == S + 1; if (gain > S + 1 || (last == S + 1 && gain) || !ok) bad++; last = gain; total += gain; over = max(over, total - S * (t + 1)); w = y; A = b; if ((int)w.size() < A + 3 * S + 8) break; } } }
    printf("S=%d digits 1-%d: %ld steps, violations %ld, steps with gain S+1: %ld, largest total minus S*T: %d; gains", S, Q, steps, bad, full, over); for (int i = 0; i < 40; i++) if (hist[i]) printf(" %d:%ld", i, hist[i]); puts(""); return bad != 0; }