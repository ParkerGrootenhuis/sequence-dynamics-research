// How many topples does each square still owe when the source is stopped?  Tests the corollary after
// Step 5 of LIMIT_PROOF.md, including inequality (3), on real piles.
//
// Usage: ./remaining_topples N1 N2 ...     rings at which to stop, increasing (data: 25 50 100 200 300 400)
// After the last ring it also stops at six pseudo-random later times. Uses one quarter of the plane, with
// the axes as mirrors. Prints PASSED if no exact statement failed.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;

static int width, reach = 0;                 // reach: largest coordinate that has toppled
static long steps = 0, failures = 0;
static vector<int> grains, count_;
static int at(int x, int y) { return y * width + x; }

static void give(vector<int>& g, int x, int y, int q) {
    g[at(x + 1, y)] += q;
    g[at(x, y + 1)] += q;
    if (x > 0) g[at(x - 1, y)] += x == 1 ? 2 * q : q;    // an axis square is fed from both sides
    if (y > 0) g[at(x, y - 1)] += y == 1 ? 2 * q : q;
}
static void step() {
    static vector<int> active;
    active.assign(1, 0);
    for (int y = 0; y <= reach + 1; y++) for (int x = 0; x <= reach + 1; x++)
        if ((x || y) && grains[at(x, y)] >= 4) active.push_back(at(x, y));
    for (int i : active) { count_[i]++; grains[i] -= 4; }
    for (int i : active) { int x = i % width, y = i / width; give(grains, x, y, 1); reach = max(reach, max(x, y)); }
    grains[0] = 0;
    steps++;
}
static void report(const char* what) {
    vector<int> g = grains, settled = count_;
    int size = reach + 3;                    // settling adds at most a few rings
    for (bool moved = true; moved;) {
        moved = false;
        for (int y = 0; y < size; y++) for (int x = 0; x < size; x++) {
            int q = g[at(x, y)] >> 2;
            if ((!x && !y) || q <= 0) continue;
            moved = true; g[at(x, y)] -= 4 * q; settled[at(x, y)] += q; give(g, x, y, q);
            size = max(size, max(x, y) + 3);
            if (size + 2 > width) { puts("grid too small"); exit(2); }
        }
    }
    long total = 0; int most = 0, mx = 0, my = 0;
    auto owed = [&](int x, int y) { return settled[at(x, y)] - count_[at(x, y)]; };
    for (int y = 0; y < size + 1; y++) for (int x = 0; x < size + 1; x++) {
        if (x || y) total += (long)g[at(x, y)] * (x ? 2 : 1) * (y ? 2 : 1);
        if (owed(x, y) < 0) failures++;
        if (owed(x, y) > most) { most = owed(x, y); mx = x; my = y; }
    }
    if (owed(0, 0)) failures++;
    for (int R = 1; R < reach; R += max(1, reach / 40)) {    // inequality (3)
        int inside = 0, rim = 0;
        for (int y = 0; y <= R + 1; y++) for (int x = 0; x <= R + 1; x++) {
            long q = (long)x * x + (long)y * y;
            if (q < (long)R * R) inside = max(inside, owed(x, y));
            else if (q < (long)(R + 1) * (R + 1)) rim = max(rim, owed(x, y));
        }
        if (inside > rim + 1.75 * (R + 1) * (R + 1)) failures++;
    }
    printf("%s: ring %d, step %ld, %ld grains: at most %d owed, at (%d,%d), distance/ring %.3f, share of grains %.5f; beside the source %d\n",
           what, reach + 1, steps, total, most, mx, my, hypot(mx, my) / (reach + 1), (double)most / total, owed(1, 0));
    fflush(stdout);
}
int main(int argc, char** argv) {
    if (argc < 2) { puts("usage: remaining_topples N1 N2 ..."); return 2; }
    width = atoi(argv[argc - 1]) + 40;
    grains.assign(width * width, 0); count_ = grains;
    for (int i = 1; i < argc; i++) { while (reach < atoi(argv[i]) - 1) step(); report("stopped at a new ring"); }
    mt19937 random(2);
    for (int i = 0; i < 6; i++) { for (int k = 1 + random() % 4000; k > 0; k--) step(); report("stopped at another time"); }
    puts(failures ? "FAILED" : "PASSED");
    return failures != 0;
}
