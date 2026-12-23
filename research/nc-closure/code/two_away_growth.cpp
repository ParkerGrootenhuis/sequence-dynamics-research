// Growth estimates for rules that look two runs away, by direct simulation.  [Empirical]
// Usage: ./two_away_growth       (about 2 minutes)
// Each rule writes the count f, then the run's value; k[j] is the length of the run j places away, 0
// beyond the ends. Words are grown to about 150 million symbols. Written for this repository.
#include <bits/stdc++.h>
using namespace std;
typedef vector<unsigned char> V;
int main() {
    auto go = [&](const char* n, int mode, V a) {
        vector<double> L;
        while (a.size() < 150000000) {
            L.push_back(a.size());
            vector<unsigned char> v, k;
            for (size_t i = 0; i < a.size();) {
                size_t j = i;
                while (j < a.size() && a[j] == a[i]) j++;
                v.push_back(a[i]);
                k.push_back(j - i);
                i = j;
            }
            size_t N = v.size();
            V o(2 * N);
            auto K = [&](long i) { return i < 0 || i >= (long)N ? 0 : (int)k[i]; };
            for (long i = 0; i < (long)N; i++) {
                int f = mode == 0   ? K(i - 2) + K(i + 2)
                        : mode == 1 ? K(i - 2) + K(i + 1)
                        : mode == 2 ? K(i - 1) + K(i + 2)
                        : mode == 3 ? K(i + 2) + 1
                        : mode == 4 ? abs(K(i - 1) - K(i + 1))
                                    : max({K(i - 2), K(i - 1), K(i + 1), K(i + 2)});
                o[2 * i] = f;
                o[2 * i + 1] = v[i];
            }
            a.swap(o);
        }
        int t = L.size() - 1;
        printf("%-22s gens %d growth over last 10/20/30: %.6f %.6f %.6f\n", n, t, pow(L[t] / L[t - 10], .1),
               pow(L[t] / L[t - 20], .05), pow(L[t] / L[t - 30], 1 / 30.));
        fflush(stdout);
    };
    go("two away each side", 0, {1, 2, 1});
    go("two away (other seed)", 0, {1, 2, 1, 1, 3, 1, 2});
    go("two back + next", 1, {1});
    go("two back+next (other)", 1, {1, 2, 1, 1, 3, 1, 2});
    go("prev + after next", 2, {1});
    go("run after next", 3, {1, 2, 1, 1, 3, 1, 2});
    go("neighbour difference", 4, {1, 2, 1});
    go("max of four", 5, {1});
}
