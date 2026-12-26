// NO_ENDLESS_WAIT.md: the search by cuts for an endless wait.  [Finite]
//     g++ -O3 -march=native -fopenmp -std=c++20 -o cuts cuts.cpp && ./cuts S
// Only the lengths of the groups 1..S are chosen; they are the same in both phases. All the rest is forced.
// Digits in phase A: 0 = v_0, 1 and 2 = the other two; phase B is the mirror image (1 and 2 exchanged) at the places 0..S.
// Slots 0, 1, 2, 3, ... hold c_1 v_1 c_2 v_2 ...   A case fails when a group of length 3 starts at a digit slot (odd).
// "crossing": the length that is needed next is not known yet. Then the slip is not decided.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned char u8; typedef long long ll;
static int S, num[3], nxt[256][3]; static const u8 mir[3] = {0, 2, 1}; const int Z = 1024;
struct Prefix { u8 v[80], c[140]; int n, slot, m, alive; };   // n groups, m counts; alive = set of (parity of the start of group S+1, parities now in A and B)
// alive: the counts read so far are the lengths of the groups S+1, S+2, ...; drop a parity as soon as a 3 starts at a digit slot
static void table() { for (int al = 0; al < 256; al++) for (int x = 0; x < 3; x++) { int a = num[x], b = num[mir[x]], out = 0;
    for (int q = 0; q < 8; q++) if (al >> q & 1) { int pa = q >> 1 & 1, pb = q & 1; if ((a == 3 && pa) || (b == 3 && pb)) continue; out |= 1 << ((q & 4) | ((pa + a) & 1) << 1 | ((pb + b) & 1)); }
    nxt[al][x] = out; } }
static bool crosses(const Prefix& x) { static thread_local u8 v[2][Z], c[2][Z]; int M = x.slot; bool any = false;
    for (int q = 0; q < 8; q++) any |= (x.alive >> q & 1) && (q >> 2) == (M & 1);
    if (!any) return false;
    for (int j = 0; j <= S; j++) { v[0][j] = x.v[j]; v[1][j] = mir[x.v[j]]; }
    for (int j = 1; j <= x.m; j++) { c[0][j] = x.c[j]; c[1][j] = mir[x.c[j]]; }
    // group S+i of text X has the length c_i of the other phase, and its symbol is the digit at place S+i there
    int m[2] = {x.m, x.m}, d[2] = {S, S}, g[2] = {1, 1}, slot[2] = {M, M}, h[2] = {1, 1}, ahead[2] = {M, M};
    while (true) { bool moved = false; for (int X = 0; X < 2; X++) { int Y = 1 - X;
            for (; h[X] <= m[Y]; h[X]++) { int l = num[c[Y][h[X]]]; if (l == 3 && (ahead[X] & 1)) return false; ahead[X] += l; }
            for (; g[X] < h[X]; g[X]++) { int l = num[c[Y][g[X]]], a = slot[X], i = a / 2; if (i + 1 > d[X]) break; u8 y = v[X][i + 1];
                if (!(a & 1)) { if (l == 1) y = 3 - v[X][i] - y; c[X][++m[X]] = y; if (l == 3) c[X][++m[X]] = y; } else if (l == 2) c[X][++m[X]] = y;
                v[Y][++d[Y]] = y; slot[X] += l; moved = true; if (max(m[X], d[Y]) > Z - 8) { fprintf(stderr, "too long\n"); exit(3); } } }
        if (!moved) return true; } }
struct Count { ll ways = 0, open = 0; };
static void go(const Prefix& x, int stop, vector<Prefix>* out, Count& r) { if (x.n == stop) { if (out) out->push_back(x); else { r.ways++; r.open += crosses(x); } return; }
    int i = x.slot / 2; bool count = !(x.slot & 1);
    for (int l = 1; l < 4; l++) { if (l == 3 && !count) continue; Prefix y = x; u8 q = x.v[i + 1]; if (count && l == 1) q = 3 - x.v[i] - q; int add = count ? (l == 3 ? 2 : 1) : l - 1;
        while (add--) { y.c[++y.m] = q; y.alive = nxt[y.alive][q]; } if (!y.alive) continue; y.v[++y.n] = mir[q]; y.slot += l; go(y, stop, out, r); } }
int main(int argc, char** argv) { S = argc > 1 ? atoi(argv[1]) : 0; if (S < 1 || S > 76) return 2; ll ways[4], open = 0;
    for (int first = 1; first < 4; first++) { int k = 0; num[0] = first; for (int d = 1; d < 4; d++) if (d != first) num[++k] = d; table();
        Prefix x; memset(&x, 0, sizeof x); x.v[1] = 2; x.c[1] = 1; x.n = x.slot = x.m = 1; x.alive = nxt[1 << 0 | 1 << 7][1]; vector<Prefix> start; Count none; go(x, min(S, 12), &start, none); ll w = 0, o = 0;
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : w, o)
        for (size_t j = 0; j < start.size(); j++) { Count r; go(start[j], S, nullptr, r); w += r.ways; o += r.open; }
        ways[first] = w; open += o; }
    printf("S=%d: %s; ways to cut for v_0 = 1, 2, 3: %lld, %lld, %lld; crossings %lld\n", S, open ? "NOT DECIDED" : "no endless wait", ways[1], ways[2], ways[3], open); return open != 0; }