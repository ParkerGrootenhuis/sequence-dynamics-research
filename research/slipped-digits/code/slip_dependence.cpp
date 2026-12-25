// Slipped digits on a circle, kept as runs: growth, and how far the counts depend on the digits they land beside.
// [Empirical]  LARGE_SLIPS.md, part 3.
//
// Usage: ./slip_dependence S SEED MAXRUNS
//   S >= 0   fixed slip
//   S = -1   a fresh random slip at every step (so that counts and digits are independent by construction)
//   S = -2   all counts shuffled at every step
// Starts from 20,000 random runs. Prints the growth of the number of runs per step over the last 12 and 24
// steps, the shares p of the digits 1, 2, 3 and q of the counts, the shares Q of equal neighbouring counts, and
// the mutual information between three neighbouring counts and three neighbouring digits, less its expected
// value for independent data (both in nats).
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;
typedef vector<unsigned char> Row;

int main(int argc, char** argv) {
    if (argc < 4) { puts("usage: slip_dependence S SEED MAXRUNS"); return 2; }
    const long long S = atoll(argv[1]); const size_t most = size_t(atof(argv[3]));
    mt19937_64 rng(atoi(argv[2]) * 1000003 + 7);
    Row length, value;
    for (int i = 0; i < 20000; i++) {
        int x;
        do x = 1 + rng() % 3; while (!value.empty() && (x == value.back() || (i == 19999 && x == value[0])));
        value.push_back(x); length.push_back(1 + rng() % 3);
    }
    vector<double> size;
    for (;;) {
        const size_t n = value.size(); size.push_back(n);
        Row count(n);                                       // the count written before value i
        if (S == -2) { count = length; for (size_t i = n; i > 1; i--) swap(count[i - 1], count[rng() % i]); }
        else {
            const size_t s = S >= 0 ? S % n : rng() % n;
            for (size_t i = 0; i < n; i++) count[i] = length[i + s < n ? i + s : i + s - n];
        }
        if (n >= most) {
            double p[4] = {}, q[4] = {}, Q[4] = {}; vector<double> joint(729, 0), a(27, 0), b(27, 0);
            for (size_t i = 0; i < n; i++) {
                const size_t j = i + 1 < n ? i + 1 : 0, k = j + 1 < n ? j + 1 : 0;
                p[value[i]]++; q[count[i]]++; if (count[i] == count[j]) Q[count[i]]++;
                const int x = (count[i] - 1) * 9 + (count[j] - 1) * 3 + count[k] - 1, y = (value[i] - 1) * 9 + (value[j] - 1) * 3 + value[k] - 1;
                joint[x * 27 + y]++; a[x]++; b[y]++;
            }
            double g = 0, da = -1, db = -1;
            for (int x = 0; x < 27; x++) { da += a[x] > 0; db += b[x] > 0; }
            for (int x = 0; x < 27; x++) for (int y = 0; y < 27; y++) if (joint[x * 27 + y] > 0) g += 2 * joint[x * 27 + y] * log(joint[x * 27 + y] * n / a[x] / b[y]);
            const int t = size.size() - 1;
            if (t < 24) { puts("MAXRUNS too small: fewer than 24 steps"); return 2; }
            printf("S=%lld seed %d, %zu runs: growth %.6f (12 steps) %.6f (24); p %.5f %.5f %.5f; q %.5f %.5f %.5f; Q %.5f %.5f %.5f; dependence %.1e\n", S, atoi(argv[2]), n,
                   pow(size[t] / size[t - 12], 1 / 12.), pow(size[t] / size[t - 24], 1 / 24.), p[1] / n, p[2] / n, p[3] / n, q[1] / n, q[2] / n, q[3] / n, Q[1] / n, Q[2] / n, Q[3] / n, (g - da * db) / 2 / n);
            return 0;
        }
        Row l, v; l.reserve(n + n / 3); v.reserve(n + n / 3);
        for (size_t i = 0; i < n; i++) {                     // the run around value i, then a run of its own for the next count
            const size_t j = i + 1 < n ? i + 1 : 0; const unsigned char x = value[i], c = count[j];
            l.push_back(1 + (count[i] == x) + (c == x)); v.push_back(x);
            if (c != x && c != value[j]) { l.push_back(1); v.push_back(c); }
        }
        length.swap(l); value.swap(v);
    }
}
