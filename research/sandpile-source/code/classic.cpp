// The endless-source pile next to the classic one.  [Empirical]
// Usage: ./classic N      (N = 300 takes about 20 seconds, N = 600 a few minutes)
// Runs the endless source to ring N, then drops the same number of grains on one square and lets them
// settle, and compares the two. Writes the classic pile to clN.pgm. Written for this repository.
// source pile at ring n (keep grains), then: classic pile from the same number of grains dropped at one
// square; compare
#include <bits/stdc++.h>
using namespace std;
typedef unsigned char B;
int main(int c, char** v) {
    int n = atoi(v[1]);
    int W = n + 60;
    vector<B> g(W * W, 0), t(W * W, 0);
    auto at = [&](vector<B>& a, int y, int x) { return &a[(y + 1) * W + x + 1]; };
    int r = 0;
    long step = 0;
    vector<long> us(W * W, 0);
    while (r < n) {
        step++;
        *at(g, 0, 0) = 4;
        bool gr = false;
        for (int y = 0; y <= r; y++) {
            B *a = at(g, y, 0), *b = at(t, y, 0);
            for (int x = 0; x <= r; x++) {
                b[x] = a[x] >= 4;
            }
            b[-1] = b[1];
            gr |= b[r];
        }
        for (int x = 0; x <= r; x++) *at(t, -1, x) = *at(t, 1, x);
        if (gr) r++;
        for (int y = 0; y <= r; y++) {
            B *a = at(g, y, 0), *b = at(t, y, 0), *p = at(t, y - 1, 0), *d = at(t, y + 1, 0);
            long* q = &us[y * W];
            for (int x = 0; x <= r; x++) {
                q[x] += b[x];
                a[x] = a[x] - 4 * b[x] + p[x] + d[x] + b[x - 1] + b[x + 1];
            }
        }
    }
    long N = 0, act = 0, oc = 0;
    for (int y = 0; y <= r; y++)
        for (int x = 0; x <= r; x++)
            if (x || y) {
                int w = (x ? 2 : 1) * (y ? 2 : 1), s = *at(g, y, x);
                N += w * s;
                act += w * (s >= 4);
                oc += w * (us[y * W + x] > 0);
            }
    // classic: h(0)=N, topple floor(h/4) at once, octant-free quarter, Gauss-Seidel style sweeps started from
    // the source's counts (legal since they never exceed the final ones)
    int H = n + 50;
    vector<long> h((H + 2) * (H + 2), 0), u((H + 2) * (H + 2), 0);
    auto I = [&](int y, int x) { return (y + 1) * (H + 2) + x + 1; };
    vector<pair<int, int>> st;
    h[I(0, 0)] = N;
    bool any = true;
    long sweeps = 0;
    auto top = [&](int y, int x) {
        long& q = h[I(y, x)];
        if (q < 4) return false;
        long k = q / 4;
        q -= 4 * k;
        u[I(y, x)] += k; /*quarter: neighbours mirrored*/
        h[I(y, x + 1)] += (x == 0 && 0) ? k : k;
        h[I(y + 1, x)] += k;
        if (x > 0) h[I(y, x - 1)] += (x == 1 ? 2 * k : k);
        if (y > 0) h[I(y - 1, x)] += (y == 1 ? 2 * k : k);
        return true;
    };
    // mirrored: a square on the axis x=0 receives from both x=1 and x=-1, hence 2k
    int e = 2;
    while (any) {
        any = false;
        sweeps++;
        int e2 = 0;
        for (int y = 0; y <= min(e, H); y++)
            for (int x = 0; x <= min(e, H); x++)
                if (top(y, x)) {
                    any = true;
                    e2 = max(e2, max(x, y));
                }
        for (int y = min(e, H); y >= 0; y--)
            for (int x = min(e, H); x >= 0; x--)
                if (top(y, x)) {
                    any = true;
                    e2 = max(e2, max(x, y));
                }
        e = max(e, e2 + 2);
    }
    int R2 = 0;
    for (int y = 0; y <= H; y++)
        for (int x = 0; x <= H; x++)
            if (h[I(y, x)] && (x || y)) R2 = max(R2, max(x, y));
    long same = 0, tot = 0, ss = 0, st2 = 0;
    double du = 0, su = 0;
    long mxd = 0;
    for (int y = 0; y <= n; y++)
        for (int x = 0; x <= n; x++)
            if (x || y) {
                int a = *at(g, y, x);
                long b = h[I(y, x)];
                if (us[y * W + x] || u[I(y, x)]) {
                    tot++;
                    same += a == b;
                    if (hypot(x, y) > .6 * n) {
                        st2++;
                        ss += a == b;
                    }
                    long d = u[I(y, x)] - us[y * W + x];
                    mxd = max(mxd, labs(d));
                }
            }
    printf(
        "ring %d: %ld grains, step %ld, active now %.1f%%; classic pile with that many grains reaches %d; "
        "topples at centre: source %ld classic %ld; squares equal %.1f%% (outer part %.1f%%); biggest count "
        "difference off-centre %ld\n",
        n, N, step, 100. * act / oc, R2, step, u[I(0, 0)], 100. * same / tot, 100. * ss / st2, mxd);
    char nm[30];
    sprintf(nm, "cl%d.pgm", n);
    FILE* f = fopen(nm, "wb");
    fprintf(f, "P5 %d %d 7\n", 2 * n + 1, 2 * n + 1);
    for (int y = -n; y <= n; y++)
        for (int x = -n; x <= n; x++) {
            fputc(min(7L, h[I(abs(y), abs(x))]), f);
        }
    fclose(f);
}
