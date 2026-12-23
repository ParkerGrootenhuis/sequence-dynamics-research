// Which part of the pile makes a ring early or late?  [Empirical]
// Usage: ./regions N > regions.txt      (N = 560 takes about a minute)
// At each ring n from 80 on, prints n, a(n), and the sum 4 a(n) = sum of grains x kernel split over 43 x 7
// smooth windows: distance/n = 0, 0.025, ..., 1.05 and angle from the axis = 0, 7.5, ..., 45 degrees
// (folded). Read by rhythm.py. Written for this repository. at each ring event, split 4a(n)=sum s*a over
// smooth windows in (r/n, angle); print them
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
    const int NR = 43, NA = 7;
    const double dr = .025, da = 7.5;
    vector<float> K(W * W, 0), RR(W * W, 0), TH(W * W, 0);
    for (int y = 0; y <= N; y++)
        for (int x = 0; x <= N; x++) {
            double q = x * x + y * y;
            if (q == 0) continue;
            double th = atan2(y, x);
            K[y * W + x] =
                2 / M_PI * log(sqrt(q)) + (2 * 0.5772156649 + log(8.)) / M_PI - cos(4 * th) / (6 * M_PI * q);
            RR[y * W + x] = sqrt(q);
            double d = th * 180 / M_PI;
            TH[y * W + x] = d > 45 ? 90 - d : d;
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
        if (gr) r++;
        for (int y = 0; y <= r; y++) {
            B *a = at(g, y, 0), *b = at(t, y, 0), *u = at(t, y - 1, 0), *d = at(t, y + 1, 0);
            for (int x = 0; x <= r; x++) a[x] = a[x] - 4 * b[x] + u[x] + d[x] + b[x - 1] + b[x + 1];
        }
        if (gr && r >= 80) {
            vector<double> S(NR * NA, 0);
            for (int y = 0; y <= r; y++)
                for (int x = 0; x <= r; x++) {
                    int s = *at(g, y, x);
                    if (!s || (!x && !y)) continue;
                    int i = y * W + x;
                    double w = (x ? 2 : 1) * (y ? 2 : 1) * s * (double)K[i];
                    double p = RR[i] / r / dr, q = TH[i] / da;
                    int a = p, b = q;
                    double e = p - a, f = q - b;
                    e = e * e * (3 - 2 * e);
                    f = f * f * (3 - 2 * f);
                    if (a + 1 < NR) {
                        int b2 = min(b + 1, NA - 1);
                        b = min(b, NA - 1);
                        S[a * NA + b] += w * (1 - e) * (1 - f);
                        S[(a + 1) * NA + b] += w * e * (1 - f);
                        S[a * NA + b2] += w * (1 - e) * f;
                        S[(a + 1) * NA + b2] += w * e * f;
                    }
                }
            printf("%d %ld", r, step);
            for (double z : S) printf(" %.3f", z);
            puts("");
        }
    }
}
