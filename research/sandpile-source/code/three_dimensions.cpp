// The endless source on Z^3: tests ALL_DIMENSIONS.md for d = 3.
//
// Usage: ./three_dimensions N1 N2 ...    distances at which to stop, increasing (data: 5 10 15 20 30 40 50 60 70)
// Uses one octant with mirrors. At each stop it settles a copy of the pile and compares. Checks exactly:
// heights at most 11; the settled pile is never behind; every ball of toppled sites and its neighbours hold
// at least 3 grains per toppled site; and the maximum-principle inequality of the corollary.
// Prints PASSED if none failed. Time grows like N^6: seconds for 30, two minutes for 70.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <vector>
using namespace std;
typedef unsigned char Byte;
typedef long long Int;

static int size_, width;                                   // cells -1 .. size_ in each direction
static size_t at(int x, int y, int z) { return (size_t(z + 1) * width + y + 1) * width + x + 1; }
static Int copies(int x, int y, int z) { return (x ? 2 : 1) * (y ? 2 : 1) * (z ? 2 : 1); }

int main(int argc, char** argv) {
    if (argc < 2) { puts("usage: three_dimensions N1 N2 ..."); return 2; }
    size_ = atoi(argv[argc - 1]) + 9; width = size_ + 2;
    const size_t cells = size_t(width) * width * width, row = width, layer = row * width;
    vector<Byte> grains(cells, 0), top(cells, 0), recent(cells, 0);
    vector<int> count(cells, 0);
    Int step = 0, failures = 0; int reach = 0, unsaved = 0;
    mt19937 random(1);
    auto save = [&] { for (size_t i = 0; i < cells; i++) { count[i] += recent[i]; recent[i] = 0; } unsaved = 0; };

    for (int k = 1; k < argc;) {
        const int L = reach + 1;
        for (int z = 0; z <= L; z++) for (int y = 0; y <= L; y++) {
            const Byte* g = &grains[at(0, y, z)]; Byte *t = &top[at(0, y, z)], *c = &recent[at(0, y, z)];
            for (int x = 0; x <= L; x++) { t[x] = g[x] >= 6; c[x] += t[x]; }
        }
        if (!top[at(0, 0, 0)]) { top[at(0, 0, 0)] = 1; recent[at(0, 0, 0)]++; }
        for (int z = 0; z <= L; z++) for (int y = 0; y <= L; y++) top[at(-1, y, z)] = top[at(1, y, z)];
        for (int z = 0; z <= L; z++) memcpy(&top[at(0, -1, z)], &top[at(0, 1, z)], L + 1);
        for (int y = 0; y <= L; y++) memcpy(&top[at(0, y, -1)], &top[at(0, y, 1)], L + 1);
        bool grows = false;
        for (int z = 0; z <= L && !grows; z++) for (int y = 0; y <= L; y++) if (top[at(reach, y, z)]) { grows = true; break; }
        for (int z = 0; z <= L + 1; z++) for (int y = 0; y <= L + 1; y++) {
            Byte* g = &grains[at(0, y, z)]; const Byte* t = &top[at(0, y, z)];
            const Byte *a = t - row, *b = t + row, *c = t - layer, *d = t + layer;
            for (int x = 0; x <= L + 1; x++) g[x] += t[x - 1] + t[x + 1] + a[x] + b[x] + c[x] + d[x] - 6 * t[x];
        }
        grains[at(0, 0, 0)] = 0; step++;
        if (++unsaved == 250) save();
        if (!grows) continue;
        if (++reach != atoi(argv[k])) continue;            // reach: largest distance that holds sand
        k++; save();

        vector<int> g(grains.begin(), grains.end()), settled = count;
        int R = reach + 3; Int running = 0;
        for (int z = 0; z <= R; z++) for (int y = 0; y <= R; y++) for (int x = 0; x <= R; x++) {
            running += copies(x, y, z) * g[at(x, y, z)]; failures += g[at(x, y, z)] > 11;
        }
        for (bool moved = true; moved;) {
            moved = false;
            for (int z = 0; z < R; z++) for (int y = 0; y < R; y++) for (int x = 0; x < R; x++) {
                int q = g[at(x, y, z)] / 6;
                if (!q || (!x && !y && !z)) continue;
                moved = true; g[at(x, y, z)] -= 6 * q; settled[at(x, y, z)] += q;
                R = min(size_ - 1, max(R, max(x, max(y, z)) + 3));
                g[at(x + 1, y, z)] += q; g[at(x, y + 1, z)] += q; g[at(x, y, z + 1)] += q;
                if (x) g[at(x - 1, y, z)] += x == 1 ? 2 * q : q;
                if (y) g[at(x, y - 1, z)] += y == 1 ? 2 * q : q;
                if (z) g[at(x, y, z - 1)] += z == 1 ? 2 * q : q;
            }
        }
        Int mass = 0; int owed = 0, ox = 0, oy = 0, oz = 0, far = 0;
        auto debt = [&](int x, int y, int z) { return settled[at(x, y, z)] - count[at(x, y, z)]; };
        for (int z = 0; z <= R; z++) for (int y = 0; y <= R; y++) for (int x = 0; x <= R; x++) {
            if (x || y || z) mass += copies(x, y, z) * g[at(x, y, z)];
            if (g[at(x, y, z)]) far = max(far, max(x, max(y, z)));
            failures += debt(x, y, z) < 0;
            if (debt(x, y, z) > owed) { owed = debt(x, y, z); ox = x; oy = y; oz = z; }
        }
        for (int Q = 1; Q < reach; Q += max(1, reach / 15)) {
            int inside = 0, rim = 0;
            for (int z = 0; z <= Q + 1; z++) for (int y = 0; y <= Q + 1; y++) for (int x = 0; x <= Q + 1; x++) {
                int q = x * x + y * y + z * z;
                if (q < Q * Q) inside = max(inside, debt(x, y, z));
                else if (q < (Q + 1) * (Q + 1)) rim = max(rim, debt(x, y, z));
            }
            failures += inside > rim + 11. / 6 * (Q + 1) * (Q + 1);
        }
        int balls = 0;
        for (int b = 0; b < 200; b++) {
            int cx = random() % (reach + 1), cy = random() % (reach + 1), cz = random() % (reach + 1), q = 1 + random() % max(1, reach / 4);
            if (cx * cx + cy * cy + cz * cz <= (q + 2) * (q + 2)) continue;
            auto in = [&](int x, int y, int z) {
                int m = max(abs(x), max(abs(y), abs(z)));
                return (x - cx) * (x - cx) + (y - cy) * (y - cy) + (z - cz) * (z - cz) <= q * q && m < R && settled[at(abs(x), abs(y), abs(z))] > 0;
            };
            Int toppled = 0, held = 0;
            for (int z = cz - q - 1; z <= cz + q + 1; z++) for (int y = cy - q - 1; y <= cy + q + 1; y++) for (int x = cx - q - 1; x <= cx + q + 1; x++) {
                bool here = in(x, y, z); toppled += here;
                if (max(abs(x), max(abs(y), abs(z))) > R) continue;
                if (here || in(x + 1, y, z) || in(x - 1, y, z) || in(x, y + 1, z) || in(x, y - 1, z) || in(x, y, z + 1) || in(x, y, z - 1)) held += g[at(abs(x), abs(y), abs(z))];
            }
            if (toppled) { balls++; failures += held < 3 * toppled; }
        }
        double M = mass, n = reach;
        printf("distance %d at step %lld: %lld grains (settled), %lld (running); settled reach %d; T/M %.4f; T/n^3 %.3f; G(0)M/(6n^3) %.3f; most owed %d at (%d,%d,%d), over M^(2/3) %.4f; %d balls\n",
               reach, step, mass, running, far, step / M, step / (n * n * n), 1.5163860592 / 6 * M / (n * n * n), owed, ox, oy, oz, owed / pow(M, 2. / 3), balls);
        fflush(stdout);
    }
    puts(failures ? "FAILED" : "PASSED");
    return failures != 0;
}
