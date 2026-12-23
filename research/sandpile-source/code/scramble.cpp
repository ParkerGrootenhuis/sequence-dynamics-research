// Does the edge notice the middle?  [Empirical]
// Usage: ./scramble N      (N = 220 takes about 2 minutes; compile with -fopenmp)
// Fills a central box with 0 to 3 random grains per square before starting, and compares the times at which
// each ring is reached with those of the undisturbed pile. The exact identity predicts the shift: a
// quarter of the sum of (extra grains x potential kernel). Written for this repository.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef unsigned char B;
static double kern(int x, int y) {
    static vector<vector<double>> k;
    if (k.empty()) {  // exact near, asymptotic far
        k.assign(12, vector<double>(12));
    }
    double r2 = x * x + y * y;
    if (!r2) return 0;
    double r = sqrt(r2), th = atan2(y, x);
    return 2 / M_PI * log(r) + (2 * 0.5772156649 + log(8.)) / M_PI - cos(4 * th) / (6 * M_PI * r2);
}
struct Sim {
    int R, W, ring = 0;
    long step = 0;
    vector<B> s, t;
    map<int, long> a;
    Sim(int R) : R(R), W(2 * R + 9), s(W * W, 0), t(W * W, 0) {}
    int id(int x, int y) { return (y + R + 2) * W + x + R + 2; }
    void go() {
        step++;
        int b = ring + 1;
        s[id(0, 0)] = 4;
        for (int y = -b; y <= b; y++) {
            B *p = &s[id(-b, y)], *q = &t[id(-b, y)];
            for (int x = 0; x <= 2 * b; x++) q[x] = p[x] >= 4;
        }
        int g = 0;
        for (int k = -ring; k <= ring; k++)
            g |= t[id(ring, k)] | t[id(-ring, k)] | t[id(k, ring)] | t[id(k, -ring)];
        if (g) {
            ring++;
            a[ring] = step;
        }
        b = ring;
        for (int y = -b; y <= b; y++) {
            B *p = &s[id(-b, y)], *q = &t[id(-b, y)];
            for (int x = 0; x <= 2 * b; x++)
                p[x] = p[x] - 4 * q[x] + q[x - 1] + q[x + 1] + q[x - W] + q[x + W];
        }
    }
};
int main(int c, char** v) {
    int R = atoi(v[1]);
    vector<int> box{0, 10, 30, 60, 30};
    vector<Sim*> S(5);
    vector<double> pred(5, 0);
#pragma omp parallel for schedule(dynamic, 1)
    for (int i = 0; i < 5; i++) {
        S[i] = new Sim(R);
        mt19937 g(5 + i);
        if (box[i])
            for (int y = -box[i]; y <= box[i]; y++)
                for (int x = -box[i]; x <= box[i]; x++)
                    if (x || y) {
                        int q = g() % 4;
                        S[i]->s[S[i]->id(x, y)] = q;
                        pred[i] += q * kern(x, y) / 4;
                    }
        S[i]->ring = box[i];
        while (S[i]->ring < R) S[i]->go();
    }
    for (int i = 1; i < 5; i++) {
        printf("middle %dx%d scrambled: identity predicts shift %.1f; measured", 2 * box[i] + 1,
               2 * box[i] + 1, pred[i]);
        vector<double> d;
        for (int n = R / 2; n < R; n++) d.push_back(S[0]->a[n] - S[i]->a[n]);
        for (int n : {box[i] + 10, R / 2, 3 * R / 4, R - 1}) printf(" n=%d: %ld", n, S[0]->a[n] - S[i]->a[n]);
        double m = 0, s = 0;
        for (double x : d) m += x;
        m /= d.size();
        for (double x : d) s += (x - m) * (x - m);
        double gd = 0, gs = 0;
        vector<double> G;
        for (int n = R / 2; n < R - 1; n++) G.push_back(S[0]->a[n + 1] - S[0]->a[n]);
        double sj = 0;
        for (size_t k = 1; k + 1 < G.size(); k++) {
            double z = G[k] - (G[k - 1] + G[k + 1]) / 2;
            sj += z * z;
        }
        printf(
            "\n   shift over n=%d..%d: mean %.1f, spread %.1f steps; gaps between rings there about %.0f, "
            "irregular by about %.0f\n",
            R / 2, R - 1, m, sqrt(s / d.size()), G[G.size() / 2], sqrt(sj / G.size() / 1.5));
    }
}
