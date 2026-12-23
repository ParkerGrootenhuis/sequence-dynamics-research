// Sandpile fed by a source that never runs out: terms of OEIS A328506.
//
// Usage: ./sandpile N [PICTURE.pgm]
// Prints "n a(n)" for n = 1..N, where a(n) is the step at which a grain first lands at distance n from
// the centre (distance = the larger of |x|, |y|). Every 50 rings it also reports, on stderr, the step,
// the number of grains and their number divided by n^2. N = 800 takes about 4 minutes.
//
// At every step all squares holding 4 or more grains topple at once, losing 4 grains and giving one to
// each neighbour; the centre always topples. The pattern keeps the mirror symmetries of the square,
// so only the quarter x, y >= 0 is stored. Written for this repository.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "usage: sandpile N [PICTURE.pgm]\n"); return 2; }
    const int N = atoi(argv[1]), W = N + 8;
    vector<uint8_t> grains(size_t(W) * W, 0), topples(size_t(W) * W, 0);      // index (y+1, x+1)
    auto at = [&](vector<uint8_t>& v, int y, int x) { return &v[size_t(y + 1) * W + x + 1]; };
    int ring = 0;
    for (long step = 1; ring < N; step++) {
        *at(grains, 0, 0) = 4;                                                // the source is always ready
        bool grow = false;
        for (int y = 0; y <= ring; y++) {
            uint8_t *g = at(grains, y, 0), *t = at(topples, y, 0);
            for (int x = 0; x <= ring; x++) t[x] = g[x] >= 4;
            t[-1] = t[1]; grow |= t[ring];                                    // mirror image in x = 0
        }
        for (int x = 0; x <= ring; x++) *at(topples, -1, x) = *at(topples, 1, x);
        if (grow) ring++;
        for (int y = 0; y <= ring; y++) {
            uint8_t *g = at(grains, y, 0), *t = at(topples, y, 0), *up = at(topples, y - 1, 0), *down = at(topples, y + 1, 0);
            for (int x = 0; x <= ring; x++) g[x] = g[x] - 4 * t[x] + up[x] + down[x] + t[x - 1] + t[x + 1];
        }
        if (!grow) continue;
        printf("%d %ld\n", ring, step);
        if (ring % 50 == 0 || ring == N) {
            double total = 0; int highest = 0;
            for (int y = 0; y <= ring; y++) for (int x = 0; x <= ring; x++) {
                if (x == 0 && y == 0) continue;
                int g = *at(grains, y, x); total += (x ? 2 : 1) * (y ? 2 : 1) * g; highest = max(highest, g);
            }
            fprintf(stderr, "n %d step %ld grains %.0f grains/n^2 %.4f highest %d\n", ring, step, total, total / ring / ring, highest);
        }
    }
    if (argc > 2) {
        FILE* f = fopen(argv[2], "wb"); fprintf(f, "P5 %d %d 7\n", 2 * N + 1, 2 * N + 1);
        for (int y = -N; y <= N; y++) for (int x = -N; x <= N; x++) fputc(x || y ? *at(grains, abs(y), abs(x)) : 7, f);
        fclose(f);
    }
}
