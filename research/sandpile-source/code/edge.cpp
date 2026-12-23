// The flat side of the endless-source sandpile: exact topple counts behind the edge, and the outline.
//
// Usage: ./edge N [DEPTHS.tsv [OUTLINE.tsv]]
// Let row j be the squares at distance n-j from the source along the positive x axis when the sand
// first reaches distance n, and y the position along the row. Checks, for every n up to N:
//   * row 1 has toppled at y = 0 only, once;
//   * the depth: how many rows j = 1, 2, ... have toppled exactly 3j(j-1)/2 + 1 times at y = 0;
//   * from n = 124 on, that the counts are 3j(j-1)/2 + (1 if |y| < j else 0) for all j, |y| <= 10.
// DEPTHS lists n and the depth. OUTLINE lists, for each y, the farthest x that sand has reached at N.
// N = 800 takes about 5 minutes. Written for this repository.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "usage: edge N [DEPTHS.tsv [OUTLINE.tsv]]\n"); return 2; }
    const int N = atoi(argv[1]), W = N + 8, H = 11;
    vector<uint8_t> grains(size_t(W) * W, 0), topples(size_t(W) * W, 0), reached(size_t(W) * W, 0);
    vector<int> count(size_t(W) * H, 0);                                      // topple counts for y < H
    auto at = [&](vector<uint8_t>& v, int y, int x) { return &v[size_t(y + 1) * W + x + 1]; };
    FILE* out = argc > 2 ? fopen(argv[2], "w") : nullptr;
    if (out) fprintf(out, "n\tdepth\n");
    int ring = 0, off_axis = 0, window_bad = 0, windows = 0, least = N;
    while (ring < N) {
        *at(grains, 0, 0) = 4;
        bool grow = false;
        for (int y = 0; y <= ring; y++) {
            uint8_t *g = at(grains, y, 0), *t = at(topples, y, 0);
            for (int x = 0; x <= ring; x++) t[x] = g[x] >= 4;
            t[-1] = t[1]; grow |= t[ring];
        }
        for (int x = 0; x <= ring; x++) *at(topples, -1, x) = *at(topples, 1, x);
        for (int y = 0; y < H && y <= ring; y++) for (int x = 0; x <= ring; x++) count[size_t(y) * W + x] += *at(topples, y, x);
        if (grow) {
            int crossing = 0;
            for (int y = 0; y <= ring; y++) crossing += *at(topples, y, ring);
            if (crossing != 1 || !*at(topples, 0, ring)) off_axis++;
            int n = ++ring, depth = 0;
            auto u = [&](int j, int y) { return count[size_t(y) * W + n - j]; };
            while (depth + 1 < n && u(depth + 1, 0) == 3 * depth * (depth + 1) / 2 + 1) depth++;
            if (out) fprintf(out, "%d\t%d\n", n, depth);
            if (n >= 124) {
                windows++; least = min(least, depth); bool ok = true;
                for (int j = 1; j <= 10; j++) for (int y = 0; y <= 10; y++) ok &= u(j, y) == 3 * j * (j - 1) / 2 + (y < j);
                window_bad += !ok;
            }
        }
        for (int y = 0; y <= ring; y++) {
            uint8_t *g = at(grains, y, 0), *t = at(topples, y, 0), *up = at(topples, y - 1, 0), *down = at(topples, y + 1, 0), *r = at(reached, y, 0);
            for (int x = 0; x <= ring; x++) { g[x] = g[x] - 4 * t[x] + up[x] + down[x] + t[x - 1] + t[x + 1]; r[x] |= g[x]; }
        }
    }
    printf("rings up to %d: %d crossed first anywhere but the axis alone\n", N, off_axis);
    printf("n = 124 to %d: %d windows of 10 rows by 21 squares checked, %d differ from the formula; least depth %d\n", N, windows, window_bad, windows ? least : 0);
    puts(off_axis || window_bad ? "FAILED" : "PASSED");
    if (out) fclose(out);
    if (argc > 3) {
        out = fopen(argv[3], "w"); fprintf(out, "y\tfarthest_x\n");
        for (int y = 0; y <= N; y++) { int far = -1; for (int x = 0; x <= N; x++) if (*at(reached, y, x)) far = x; if (far >= 0) fprintf(out, "%d\t%d\n", y, far); }
        fclose(out);
    }
    return off_axis || window_bad;
}
