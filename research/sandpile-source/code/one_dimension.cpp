// The endless source on a line: tests every claim of ONE_DIMENSION.md.
//
// Usage: ./one_dimension [STEPS] [N]     (defaults 1800000 and 5000; about a minute)
// Part 1 moves single grains on the whole line and compares with u(i) <- floor((u(i-1)+u(i+1))/2).
// Part 2 computes first arrivals up to distance N. Prints PASSED if no exact statement failed.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;
typedef long long Int;

static Int failures = 0;
static void check(bool ok) { failures += !ok; }
static Int half(Int x) { return x >= 0 ? x / 2 : -((1 - x) / 2); }     // rounds down

static Int exact(int k, Int i, Int t) {                                 // Z0 .. Z4
    Int q = i * (i - 1) / 2;
    return k == 0 ? 0 : k == 1 ? q : k == 2 ? q + half(i + t) : k == 3 ? 2 * q + half(i + t) : 2 * q + t;
}

int main(int argc, char** argv) {
    const Int steps = argc > 1 ? atoll(argv[1]) : 1800000;
    const int far = argc > 2 ? atoi(argv[2]) : 5000;
    const double A = sqrt(1 + sqrt(0.5)), B = sqrt(1 - sqrt(0.5));

    mt19937 random(1);
    auto pick = [&](int n) { return Int(random() % (2 * n + 1)) - n; };
    for (int k = 0; k < 5; k++) for (int z = 0; z < 20000; z++) {
        Int i = pick(80), t = pick(80), m = pick(9), b = pick(9);
        auto f = [&](Int x, Int s) { return exact(k, x, s) + m * x + b; };
        check(f(i, t + 1) == half(f(i - 1, t) + f(i + 1, t)));
    }

    for (int t = 1; t <= 400; t++) {                                    // the settled pile, half-line
        vector<Int> s(60, 0); s[1] = t;
        for (bool moved = true; moved;) {
            moved = false;
            for (size_t i = 1; i + 1 < s.size(); i++) if (Int q = s[i] / 2) { s[i] -= 2 * q; s[i - 1] += q; s[i + 1] += q; moved = true; }
            s[0] = 0;
        }
        int m = 0, empty = 0; Int sum = 0;
        for (size_t i = 1; i < s.size(); i++) { sum += i * s[i]; if (s[i]) m = i; }
        for (int i = 1; i <= m; i++) empty += s[i] == 0;
        check(sum == t && empty <= 1 && m * (m - 1) / 2 <= t && t <= m * (m + 1) / 2);
    }
    printf("exact solutions and settled piles: %lld failures\n", failures);

    const int half_width = int(1.5 * sqrt(double(steps))) + 50;
    vector<int> grains(2 * half_width + 1, 0), active;
    vector<Int> u(half_width + 1, 0), v(half_width + 1, 0), w(half_width + 1, 0);
    int reach = 0; Int next = 1000;
    for (Int t = 1; t <= steps; t++) {
        active.assign(1, 0);
        for (int i = -reach; i <= reach; i++) if (i && grains[half_width + i] >= 2) active.push_back(i);
        for (int i : active) { grains[half_width + i] -= 2; if (i >= 0) u[i]++; }
        for (int i : active) { grains[half_width + i - 1]++; grains[half_width + i + 1]++; reach = max(reach, abs(i) + 1); }
        grains[half_width] = 0;
        if (t <= 60000) {
            w[0] = t;
            for (int i = 1; i <= reach + 1; i++) w[i] = half(v[i - 1] + v[i + 1]);
            swap(v, w);
            check(equal(u.begin(), u.begin() + reach + 1, v.begin()));
        }
        if (t % 997 == 0 || t == next) {
            Int moment = 0;
            for (int i = 1; i <= reach; i++) {
                int h = grains[half_width + i];
                moment += Int(i) * h; check(h <= 3 && h == grains[half_width - i] && u[i] <= u[i - 1]);
            }
            check(moment == t);
            for (int j = 0; j <= reach - 2; j++) check(2 * u[j] >= Int(reach - j - 2) * (reach - j - 1));
        }
        if (t == next || t == steps) {
            double root = sqrt(double(t)), worst = 0;
            for (int i = 0; i <= reach; i++) {
                double p = max(0., A * root - i), q = max(0., B * root - i);
                worst = max(worst, fabs(u[i] - (p * p + q * q) / 2));
            }
            auto density = [&](double x, double y) {
                double sum = 0; int a = int(x * root), b = int(y * root);
                for (int i = a; i < b; i++) sum += grains[half_width + i];
                return sum / (b - a);
            };
            printf("step %lld: reach %d, predicted %.2f; largest error / t %.6f; grains per site %.3f inside, %.3f outside\n",
                   t, reach, A * root, worst / t, density(0.05, 0.50), density(0.60, 1.25));
            fflush(stdout);
            next = next == 1000 ? 10000 : next == 10000 ? 50000 : next == 50000 ? 200000 : next * 3;
        }
    }

    vector<int> h(far + 4, 0), top(far + 4, 0); reach = 0;
    long double low = 9, high = -9; const long double c = 2 - sqrtl(2.0L);
    printf("first arrivals:");
    for (Int t = 1; reach < far; t++) {
        top[0] = 1;
        for (int i = 1; i <= reach + 1; i++) top[i] = h[i] > 1;
        for (int i = 1; i <= reach + 1; i++) h[i] += top[i - 1] + top[i + 1] - 2 * top[i];
        if (!h[reach + 1]) continue;
        reach++;
        long double d = t - c * reach * reach; low = min(low, d); high = max(high, d);
        if (reach <= 25) printf(" %lld", t);
        if (reach == 25) puts("");
        if (reach == 100 || reach == 1000 || reach == far) printf("distance %d first reached at step %lld; so far a(n) - (2-sqrt 2)n^2 lies between %.3Lf and %.3Lf\n", reach, t, low, high);
    }
    puts(failures ? "FAILED" : "PASSED");
    return failures != 0;
}
