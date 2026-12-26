// MELTING.md: how many neutral steps (loss exactly S) can follow each other? Exact for each S from 2 to 15 (S = 15 needs 3 GB).  [Finite]
//     g++ -O3 -std=c++17 -o neutral neutral.cpp && ./neutral S
// Start: run b+1 keeps its length although a run is inserted behind it, and the length at b+2 is not 1.
// The row is built from right to left. State: lengths of the last S+1 runs (2 bits each, newest lowest) and the newest digit.
// Every S runs, at place q: digit(q) = length(q+S) in {2,3}, and digit(q-1) = the other one of 2 and 3.
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u; int main(int c, char** a) { int S = atoi(a[1]); if (S < 2 || S > 15) return 2; u M = (u(1) << 2 * (S + 1)) - 1; auto pack = [&](u k, int d) { return k << 2 | (u)d; };
    vector<u> now; { function<void(u, int)> f = [&](u k, int n) { if (n == S + 1) { for (int d = 1; d < 4; d++) { int K0 = k >> 2 & 3, K = k >> 2 * S & 3; if (K0 != 1 && int(k & 3) == 1 + (K == d)) now.push_back(pack(k, d)); } return; } for (u x = 1; x < 4; x++) f(k << 2 | x, n + 1); }; f(0, 0); }
    int n = 0; vector<size_t> sz; auto put = [&](vector<u>& v) { sort(v.begin(), v.end()); v.erase(unique(v.begin(), v.end()), v.end()); };
    auto prev = [&](u s, int place, auto f) { u k = s >> 2; int nx = s & 3, C = k >> 2 * (S - 1) & 3, D = k >> 2 * S & 3; for (int d = 1; d < 4; d++) if (d != nx && (D == d || D == nx)) { if (place == 0 && (d != C || C < 2)) continue; if (place == 1 && d + nx != 5) continue; f(pack((k << 2 | (1 + (C == d) + (D == d))) & M, d)); } };
    // place 0 = q, place 1 = q-1, then free, S runs in a round. If N rounds are possible, N+1 neutral steps are: the first has no condition.
    for (int p = 2; p < S; p++) { vector<u> nx; for (u s : now) prev(s, 2, [&](u t) { nx.push_back(t); }); put(nx); now.swap(nx); }
    while (true) { vector<u> old = now; for (int p = 0; p < S; p++) { vector<u> nx; for (u s : now) prev(s, p, [&](u t) { nx.push_back(t); }); put(nx); now.swap(nx); } n++; sz.push_back(now.size()); if (now.empty() || now == old || n > 300) break; }
    if (!now.empty()) { printf("S=%d: neutral steps can go on for ever\n", S); return 1; } printf("S=%d: at most %d neutral steps in a row; possible states after each round:", S, n); for (size_t v : sz) printf(" %zu", v); puts(""); }
