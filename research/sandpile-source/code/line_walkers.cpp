// Exact arrival times on a line: compares the formula of LINE_EXACT.md with two simulations.
// Usage: ./line_walkers [GRAINS [WALKERS]]     distances for the grain-by-grain run and for the two walkers
//                                              (defaults 6000 and 100000, about 2 minutes)
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
typedef long long Int;
static Int root(Int x) { Int r = sqrtl((long double)x); while (r * r > x) r--; while ((r + 1) * (r + 1) <= x) r++; return r; }
static Int gap(Int n) {
    const Int p = 2 * n - 1, k = (root(2 * p * p) + 1) / 2;               // k: nearest whole number to p/sqrt(2)
    if (n > 1 && llabs(p * p - 2 * k * k) == 1) return 2 * (p - k);
    return 2 * (p - root(p * p / 2)) - 1;
}
int main(int argc, char** argv) {
    const Int far1 = argc > 1 ? atoll(argv[1]) : 6000, far2 = argc > 2 ? atoll(argv[2]) : 100000;
    Int wrong = 0, t = 0, last = 0, reach = 0;
    vector<int> height(far1 + 4, 0), top(far1 + 4, 0);
    while (reach < far1) {
        t++; top[0] = 1;
        for (Int i = 1; i <= reach + 1; i++) top[i] = height[i] > 1;
        for (Int i = 1; i <= reach + 1; i++) height[i] += top[i - 1] + top[i + 1] - 2 * top[i];
        if (height[reach + 1]) { reach++; wrong += t - last != gap(reach); last = t; }
    }
    printf("grain by grain: distance %lld at step %lld, wrong gaps so far %lld\n", reach, t, wrong);

    vector<char> bit(far2 + 4, 0); Int x = 0, y = 1, now = 0, arrival = 1; reach = 1; wrong += gap(1) != 1;
    while (reach < far2) {
        const Int x1 = x == 0 || bit[x] ? x + 1 : x - 1, y1 = bit[y] ? y + 1 : y - 1;
        if (x) bit[x] ^= 1;
        bit[y] ^= 1; x = min(x1, y1); y = max(x1, y1); now++;
        if (y > reach) { reach = y; wrong += now + 1 - arrival != gap(reach); arrival = now + 1; }
    }
    printf("two walkers: distance %lld at step %lld, wrong gaps so far %lld\n%s\n", reach, arrival, wrong, wrong ? "FAILED" : "PASSED");
    return wrong != 0;
}
