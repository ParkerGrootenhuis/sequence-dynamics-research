// NO_ENDLESS_WAIT.md: can the right end wait for ever? Search over half rows that repeat every two steps.  [Finite]
//     g++ -O3 -march=native -fopenmp -std=c++20 -o endless endless.cpp && ./endless S
// Place 0 is the first run that is not frozen. Row s (s = 0, 1) is the row at times of parity s; it is made from row 1-s.
// The text c_0 v_0 c_1 v_1 ... is read from left to right, c_i = length at place i+S. Lengths that are not known yet are tried.
// Conditions: the lengths at the places 0..S are the same in both rows, and a run is inserted behind place 0.
// "crossing": a node at which the run i-1 has moved S places or more. Up to there the row must repeat every two steps.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned char u8; static int S; const int Z = 192;
struct R { u8 dig[2][Z], len[2][Z], want[2][Z]; int n[2]; };   // n = places begun, the last one still open; want = length tried before, 0 = none
struct W { R r; long nodes = 0, cross = 0, open = 0; int deep = 0, slack = 1 << 20; int stop = 1 << 20; vector<R>* out = nullptr;
    bool closed(int s, int p) { int l = r.len[s][p]; if (r.want[s][p] && r.want[s][p] != l) return false; return !(p <= S && p < r.n[1 - s] - 1 && r.len[1 - s][p] != l); }
    bool put(int s, int d) { int p = r.n[s] - 1; if (r.dig[s][p] == d) { int l = ++r.len[s][p]; return l <= 3 && !(r.want[s][p] && l > r.want[s][p]) && !(p <= S && p < r.n[1 - s] - 1 && l > r.len[1 - s][p]); }
        if (!closed(s, p)) return false; r.dig[s][p + 1] = d; r.len[s][p + 1] = 1; r.n[s] = p + 2; return true; }
    // At the crossing: does one of the two texts, taken alone and at one time, already allow no value of c_i? Then period two is not needed.
    bool dies(int i) { for (int s = 0; s < 2; s++) { bool any = false; for (int z = 1; z < 4 && !any; z++) { R keep = r; r.want[s][i + S] = 0; bool ok = put(s, z); if (ok) { if (i >= r.n[1 - s]) { r = keep; return false; } ok = put(s, r.dig[1 - s][i]); } any = ok; r = keep; } if (!any) return true; } return false; }
    void go(int i) { // everything up to digit i-1 has been read
        if (i == stop) { out->push_back(r); return; } nodes++; deep = max(deep, i); int far = max(r.n[0], r.n[1]) - 1; slack = min(slack, S + i - 2 - far); if (far > S + i - 2) { cross++; if (!dies(i)) open++; return; }
        int q = i + S; if (q + 8 >= Z) { fprintf(stderr, "too long\n"); exit(3); } int n0 = r.n[0], n1 = r.n[1]; u8 l0 = r.len[0][n0 - 1], l1 = r.len[1][n1 - 1], w0 = r.want[0][q], w1 = r.want[1][q];
        for (int x = 1; x < 4; x++) for (int y = 1; y < 4; y++) { if (i == 1 && (x >= y || x == r.dig[0][0] || y == r.dig[0][0])) continue;   // x < y: the parities can be swapped
            int g[2] = {x, y}; bool ok = true; for (int s = 0; s < 2 && ok; s++) if (q < r.n[s] - 1) ok = r.len[s][q] == g[s]; else if (q == r.n[s] - 1) ok = r.len[s][q] <= g[s]; if (!ok) continue;
            r.want[0][q] = x; r.want[1][q] = y; ok = put(0, y) && put(1, x); if (ok) { if (i >= r.n[0] || i >= r.n[1]) { fprintf(stderr, "digit not known\n"); exit(4); } int d0 = r.dig[0][i], d1 = r.dig[1][i]; ok = put(0, d1) && put(1, d0); } if (ok) go(i + 1);
            r.n[0] = n0; r.n[1] = n1; r.len[0][n0 - 1] = l0; r.len[1][n1 - 1] = l1; } r.want[0][q] = w0; r.want[1][q] = w1; } };
int main(int c, char** a) { S = atoi(a[1]); vector<R> start; long nodes = 0, cross = 0, open = 0; int deep = 0, slack = 1 << 20;
    { W w; w.stop = max(2, min(S - 1, 13)); w.out = &start; for (int v = 1; v < 4; v++) for (int k = 1; k < 4; k++) { memset(&w.r, 0, sizeof(R)); for (int s = 0; s < 2; s++) { w.r.dig[s][0] = v; w.r.len[s][0] = 1 + (k == v); w.r.want[s][S] = k; w.r.n[s] = 1; } w.go(1); } nodes = w.nodes; cross = w.cross; open = w.open; slack = w.slack; deep = w.deep; }
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : nodes, cross, open) reduction(max : deep) reduction(min : slack)
    for (size_t j = 0; j < start.size(); j++) { W w; w.r = start[j]; w.go(max(2, min(S - 1, 13))); nodes += w.nodes; cross += w.cross; open += w.open; deep = max(deep, w.deep); slack = min(slack, w.slack); }
    printf("S=%d: %s; read up to place %d, %ld nodes, %ld at the crossing, %ld of them open, least distance from it %d\n", S, open ? "NOT DECIDED" : "an endless wait is IMPOSSIBLE", deep, nodes, cross, open, slack); return open != 0; }