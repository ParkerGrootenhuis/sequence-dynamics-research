// Slipped counts on a line, from the single symbol 1: when does slip S first differ from infinite slip,
// and how fast does it grow afterwards?  [Empirical, apart from the first difference]
// Usage: ./overhang_growth S MAXLENGTH     (LARGE_SLIPS.md uses MAXLENGTH = 4e8; needs about 2 GB)
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
typedef vector<unsigned short> Word;

static void runs(const Word& a, Word& k, Word& v) {
    k.clear(); v.clear();
    for (size_t i = 0, j; i < a.size(); i = j) {
        for (j = i; j < a.size() && a[j] == a[i];) j++;
        k.push_back(j - i); v.push_back(a[i]);
    }
}
int main(int argc, char** argv) {
    if (argc < 3) { puts("usage: overhang_growth S MAXLENGTH"); return 2; }
    const size_t S = atol(argv[1]), most = size_t(atof(argv[2]));
    Word a{1}, infinite{1}, k, v; vector<double> length{1}; long t = 0, overlap = -1, differ = -1;
    while (a.size() < most) {
        runs(a, k, v);
        const size_t n = k.size();
        if (overlap < 0 && n > S) overlap = t;
        Word o; o.reserve(2 * n);
        for (size_t j = 0; j < n + S; j++) {
            if (j < n) o.push_back(k[j]); else if (j < S) j = S;
            if (j >= S) o.push_back(v[j - S]);
        }
        if (differ < 0) { Word p, q; runs(infinite, p, q); p.insert(p.end(), q.begin(), q.end()); infinite.swap(p); }
        a.swap(o); length.push_back(a.size()); t++;
        if (differ < 0 && a != infinite) differ = t;
    }
    printf("S=%zu: more than S runs from generation %ld, first difference from infinite slip at %ld; generation %ld has %.0f symbols; growth per step, last ten steps first:",
           S, overlap, differ, t, length[t]);
    for (long e = t; e >= 10 && e > t - 50; e -= 10) printf(" %.5f", pow(length[e] / length[e - 10], 0.1));
    puts("");
}
