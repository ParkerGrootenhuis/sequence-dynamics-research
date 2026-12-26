// MELTING.md: how many steps can the right end wait without losing a run? Exact.  [Finite]
//     g++ -O3 -std=c++20 -o wait wait.cpp && ./wait S MAXNODES
// Row 0 starts with the first run that is not frozen (place 0) and is built to the right, one run at a time. All later rows follow.
// A step loses nothing if the lengths at places 0..S stay as they are and a run is inserted behind place 0.
#include <bits/stdc++.h>
using namespace std; typedef vector<uint8_t> B; static int S, goal; static long nodes, cap; static B found;
static int check(const B& w) { // -1 broken before the goal, 1 goal reached, 0 open
    B r = w, o; int L0 = w[0] & 3; for (int t = 0;; t++) { // places 1..S+1 of row t must be as row 0 in 0..S
        for (int m = 0; m <= S && m < (int)r.size(); m++) if (m < (int)w.size() && (r[m] & 3) != (w[m] & 3)) return -1; if (t == goal) { return (int)r.size() > S ? 1 : 0; } if ((int)r.size() < S + 2) return 0;
        int V = r[0] >> 2, C = r[S] & 3, D = r[S + 1] & 3; if (1 + (C == V) + (D == V) != L0 || D == V || D == r[1] >> 2) return -1;
        o.clear(); for (int i = 0; i + S + 1 < (int)r.size(); i++) { int V = r[i] >> 2, C = r[i + S] & 3, D = r[i + S + 1] & 3; o.push_back(V << 2 | (1 + (C == V) + (D == V))); if (D != V && D != r[i + 1] >> 2) o.push_back(D << 2 | 1); } r.swap(o); if (r.empty()) return 0; } }
static int dfs(B& w) { if (++nodes > cap) return 2; int c = check(w); if (c < 0) return 0; if (c > 0) { found = w; return 1; } int last = w.back() >> 2; for (int d = 1; d < 4; d++) if (d != last) for (int k = 1; k < 4; k++) { w.push_back(d << 2 | k); int r = dfs(w); w.pop_back(); if (r) return r; } return 0; }
int main(int c, char** a) { S = atoi(a[1]); cap = atol(a[2]); for (goal = 1; goal < 40; goal++) { nodes = 0; int res = 0; for (int d = 1; d < 4 && !res; d++) for (int k = 1; k < 4 && !res; k++) { B w{uint8_t(d << 2 | k)}; res = dfs(w); } if (res == 1) { string s; for (auto x : found) s += string(x & 3, char(48 + (x >> 2))) + " "; printf("S=%d: a wait of %d steps is possible (%ld nodes, %zu runs)%s\n", S, goal, nodes, found.size(), goal > 3 ? (": " + s.substr(0, 200)).c_str() : ""); } else { printf("S=%d: a wait of %d steps is %s (%ld nodes)\n", S, goal, res ? "UNDECIDED" : "IMPOSSIBLE", nodes); return res == 2; } fflush(stdout); } }