// How many different neighbourhoods occur?  [Empirical]
//
// Usage: ./neighbourhoods plain BASE SLIP    slipped look-and-say on a circle, from 102 (base 2: from 100)
//        ./neighbourhoods stutter BASE SLIP  the same, with a count n said n times
//        ./neighbourhoods RULE               another rule of the repository, named as in reach.cpp, from 400 random symbols
//
// Grows a circular word to several million runs and prints, for r = 1 to 20, the number of different stretches of r runs in it
// (digits and lengths, compared by 64-bit hashes). For the largest rules the numbers still grow with the word. Written for
// this repository.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <string>
#include <vector>
using namespace std;
typedef vector<int> V;
static string rule;
static int base = 1000, slip = 0;

static int written(const V& k, int i) {  // the number that run i writes
    const int n = k.size();
    auto at = [&](int j) { return k[((i + j) % n + n) % n]; };
    if (rule == "plain" || rule == "stutter") return at(slip);
    const int p = at(-1), s = at(0), l = at(1);
    if (rule == "selfleft") return p + s;
    if (rule == "NC1") return s + l;
    if (rule == "NC2") return p + s + l;
    if (rule == "bsum") return p + l;
    if (rule == "bmax") return max(p, l);
    if (rule == "median") return max(min(p, s), min(max(p, s), l));
    if (rule == "range") return max({p, s, l}) - min({p, s, l});
    if (rule == "cons") return p == l ? p : s;
    if (rule == "reb") return s > p && s > l ? min(p, l) : s < p && s < l ? max(p, l) : s;
    if (rule == "NC4") return at(-2) + p + s + l + at(2);
    if (rule == "NC4b") return at(-2) + p + 2 * s + l + at(2);
    puts("unknown rule");
    exit(2);
}

int main(int argc, char** argv) {
    if (argc != 2 && argc != 4) return puts("usage: neighbourhoods RULE | plain BASE SLIP | stutter BASE SLIP"), 2;
    rule = argv[1];
    const bool slipped = argc == 4;
    if (slipped) base = atoi(argv[2]), slip = atoi(argv[3]);
    mt19937_64 g(5);
    V w;
    if (slipped) w = base > 2 ? V{1, 0, 2} : V{1, 0, 0};
    else for (int i = 0; i < 400; i++) w.push_back(1 + g() % 3);
    V v, k;
    while (true) {
        v.clear(), k.clear();
        for (int x : w) if (!v.empty() && v.back() == x) k.back()++; else v.push_back(x), k.push_back(1);
        if (v.size() > 1 && v[0] == v.back()) k[0] += k.back(), v.pop_back(), k.pop_back();
        if (v.size() >= 8000000) break;
        w.clear();
        for (int i = 0, n = v.size(); i < n; i++) {
            const int c = written(k, i);
            V digits;
            for (int x = c; x; x /= base) digits.push_back(x % base);
            if (!c) digits.push_back(0);
            for (int r = 0; r < (rule == "stutter" ? c : 1); r++) w.insert(w.end(), digits.rbegin(), digits.rend());
            w.push_back(v[i]);
        }
    }
    const size_t n = v.size();
    for (int i = 1; i < argc; i++) printf("%s ", argv[i]);
    printf("| runs %zu |", n);
    vector<uint64_t> h(n);
    for (int r = 1; r <= 20; r++) {
        for (size_t i = 0; i < n; i++) {
            uint64_t x = 1469598103934665603ull;
            for (int j = 0; j < r; j++) {
                const size_t q = i + j < n ? i + j : i + j - n;
                x = (x ^ (uint64_t(v[q]) * 1009 + k[q] + 7)) * 1099511628211ull;
                x ^= x >> 29;
            }
            h[i] = x;
        }
        sort(h.begin(), h.end());
        printf(" %zu", size_t(unique(h.begin(), h.end()) - h.begin()));
        fflush(stdout);
    }
    puts("");
}
