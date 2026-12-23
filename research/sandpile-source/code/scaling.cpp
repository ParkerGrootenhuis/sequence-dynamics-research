// Topple counts of whole piles, to compare different sizes at the same scale.  [Empirical]
// Usage: ./scaling N n1 n2 ...      (writes uK.bin for K = n and 1.1 n: (K+1) x (K+1) 32-bit counts, x, y >=
// 0)
// ./scaling 440 25 50 100 200 400 takes about a minute. Written for this repository.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned char B;
int main(int c, char** v) {
    int N = atoi(v[1]);
    int W = N + 8;
    vector<B> g(W * W, 0), t(W * W, 0);
    vector<long> u(W * W, 0);
    auto at = [&](vector<B>& a, int y, int x) { return &a[(y + 1) * W + x + 1]; };
    int r = 0;
    long step = 0;
    set<int> S;
    for (int i = 2; i < c; i++) {
        S.insert(atoi(v[i]));
        S.insert(atoi(v[i]) * 11 / 10);
    }
    while (r < N) {
        step++;
        *at(g, 0, 0) = 4;
        bool gr = false;
        for (int y = 0; y <= r; y++) {
            B *a = at(g, y, 0), *b = at(t, y, 0);
            for (int x = 0; x <= r; x++) b[x] = a[x] >= 4;
            b[-1] = b[1];
            gr |= b[r];
        }
        for (int x = 0; x <= r; x++) *at(t, -1, x) = *at(t, 1, x);
        for (int y = 0; y <= r; y++) {
            B* b = at(t, y, 0);
            long* q = &u[y * W];
            for (int x = 0; x <= r; x++) q[x] += b[x];
        }
        if (gr) r++;
        for (int y = 0; y <= r; y++) {
            B *a = at(g, y, 0), *b = at(t, y, 0), *p = at(t, y - 1, 0), *d = at(t, y + 1, 0);
            for (int x = 0; x <= r; x++) a[x] = a[x] - 4 * b[x] + p[x] + d[x] + b[x - 1] + b[x + 1];
        }
        if (gr && S.count(r)) {
            char nm[40];
            sprintf(nm, "u%d.bin", r);
            FILE* f = fopen(nm, "wb");
            for (int y = 0; y <= r; y++) {
                vector<int> o(r + 1);
                for (int x = 0; x <= r; x++) o[x] = u[y * W + x];
                fwrite(o.data(), 4, r + 1, f);
            }
            fclose(f);
            printf("%d %ld\n", r, step);
            fflush(stdout);
        }
    }
}
