// Track the gateway: the outer end of the line of 2s on the axis.  [Empirical]
// Usage: ./gateway N > gateway.txt      (N = 700 takes about 3 minutes)
// For each ring from 61 on: ring, step, most common position since the last ring, share of that time spent
// there, mean position, share of the time a gateway was found. Read by rhythm.py. Written for this
// repository. track the outer end of the line of 2s on the axis (the gateway): print every change and its
// value at each ring
#include <bits/stdc++.h>
using namespace std;
typedef unsigned char B;
int main(int c, char** v) {
    int N = atoi(v[1]);
    int W = N + 8;
    vector<B> g(W * W, 0), t(W * W, 0);
    auto at = [&](vector<B>& a, int y, int x) { return &a[(y + 1) * W + x + 1]; };
    int r = 0;
    long step = 0;
    map<int, long> hist;
    long ringstart = 0;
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
        if (gr) r++;
        for (int y = 0; y <= r; y++) {
            B *a = at(g, y, 0), *b = at(t, y, 0), *u = at(t, y - 1, 0), *d = at(t, y + 1, 0);
            for (int x = 0; x <= r; x++) a[x] = a[x] - 4 * b[x] + u[x] + d[x] + b[x - 1] + b[x + 1];
        }
        if (r >= 60) {
            B *a = at(g, 0, 0), *b1 = at(g, 1, 0);
            int best = -1;
            for (int x = int(.82 * r); x > int(.62 * r); x--) {
                int k = 0;
                for (int i = 0; i < 8; i++) k += a[x - i] == 2 && b1[x - i] == 3;
                if (k >= 7) {
                    best = x;
                    while (a[best] != 2) best--;
                    break;
                }
            }
            hist[best]++;
        }
        if (gr && r > 60) {
            int m = -1;
            long bc = 0, tot = 0;
            for (auto& q : hist) {
                tot += q.second;
                if (q.first >= 0 && q.second > bc) {
                    bc = q.second;
                    m = q.first;
                }
            }
            double mean = 0, cn = 0;
            for (auto& q : hist)
                if (q.first >= 0) {
                    mean += double(q.first) * q.second;
                    cn += q.second;
                }
            printf("%d %ld %d %.3f %.3f %.3f\n", r, step, m, double(bc) / tot, cn ? mean / cn : -1, cn / tot);
            hist.clear();
        }
    }
}
