// MELTING.md: the search of wait.cpp for one length of the wait, spread over all processor cores.  [Finite]
//     g++ -O3 -fopenmp -std=c++20 -o wait_parallel wait_parallel.cpp && ./wait_parallel 6 9
#include <bits/stdc++.h>
using namespace std; typedef vector<uint8_t> B; static int S, goal; static thread_local long nodes; static long cap; static thread_local B found;
static int check(const B& w) { // -1 broken before the goal, 1 goal reached, 0 open
    B r = w, o; int L0 = w[0] & 3; for (int t = 0;; t++) { // places 1..S+1 of row t must be as row 0 in 0..S
        for (int m = 0; m <= S && m < (int)r.size(); m++) if (m < (int)w.size() && (r[m] & 3) != (w[m] & 3)) return -1; if (t == goal) { return (int)r.size() > S ? 1 : 0; } if ((int)r.size() < S + 2) return 0;
        int V = r[0] >> 2, C = r[S] & 3, D = r[S + 1] & 3; if (1 + (C == V) + (D == V) != L0 || D == V || D == r[1] >> 2) return -1;
        o.clear(); for (int i = 0; i + S + 1 < (int)r.size(); i++) { int V = r[i] >> 2, C = r[i + S] & 3, D = r[i + S + 1] & 3; o.push_back(V << 2 | (1 + (C == V) + (D == V))); if (D != V && D != r[i + 1] >> 2) o.push_back(D << 2 | 1); } r.swap(o); if (r.empty()) return 0; } }
static int dfs(B& w) { if (++nodes > cap) return 2; int c = check(w); if (c < 0) return 0; if (c > 0) { found = w; return 1; } int last = w.back() >> 2; for (int d = 1; d < 4; d++) if (d != last) for (int k = 1; k < 4; k++) { w.push_back(d << 2 | k); int r = dfs(w); w.pop_back(); if (r) return r; } return 0; }
int main(int c, char** a) { S = atoi(a[1]); goal = atoi(a[2]); int P = 5; cap = 1L << 60; vector<B> now{B{}}; long total = 0; bool hit = false;
    for (int l = 0; l < P; l++) { vector<B> nx; for (auto& w : now) for (int d = 1; d < 4; d++) if (w.empty() || d != w.back() >> 2) for (int k = 1; k < 4; k++) { B y = w; y.push_back(d << 2 | k); if (l == P - 1) { nx.push_back(y); continue; } total++; if (check(y) >= 0) nx.push_back(y); } now = nx; }
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : total) reduction(|| : hit)
    for (size_t i = 0; i < now.size(); i++) { nodes = 0; B w = now[i]; hit = dfs(w) == 1 || hit; total += nodes; }
    printf("S=%d wait of %d: %s, %ld nodes\n", S, goal, hit ? "possible" : "IMPOSSIBLE", total); }
