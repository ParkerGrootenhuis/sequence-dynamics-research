// NC Max on a circle: how fast does each short start grow?  [Empirical]
//
// Usage: ./circle_nc_max MAXLENGTH
// For every start of length up to 5 over 1..3 (95 up to rotation) and for the line from 1, runs until
// the word has MAXLENGTH symbols or 6,000 steps have passed, and prints the exponent e in
// length ~ t^e, estimated as log2(L(t)/L(t/2)) at the last t and at half and a quarter of it.
// A word that is a single run counts as its own neighbour. Written for this repository.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <string>
#include <vector>
using namespace std;
typedef vector<unsigned char> Word;

static Word step(const Word& a, bool circle) {
    static vector<int> value, length; value.clear(); length.clear();
    for (size_t i = 0; i < a.size(); i++) {
        if (i == 0 || a[i] != a[i - 1]) { value.push_back(a[i]); length.push_back(0); }
        length.back()++;
    }
    if (circle && value.size() > 1 && value[0] == value.back()) { length[0] += length.back(); value.pop_back(); length.pop_back(); }
    int n = value.size(); Word out; out.reserve(2 * n);
    for (int i = 0; i < n; i++) {
        int p = i ? length[i - 1] : circle ? length[n - 1] : 0, l = i + 1 < n ? length[i + 1] : circle ? length[0] : 0;
        out.push_back(max(length[i], max(p, l))); out.push_back(value[i]);
    }
    return out;
}

static void report(const string& name, Word a, bool circle, size_t limit) {
    vector<double> L;
    while (L.size() <= 6000 && a.size() < limit) { L.push_back(a.size()); a = step(a, circle); if (L.size() > 400 && L.back() == L[L.size() - 300]) break; }
    size_t t = L.size() - 1; auto e = [&](size_t s) { return log2(L[s] / L[s / 2]); };
    if (L[t] == L[t / 2]) printf("%-6s settles at length %.0f\n", name.c_str(), L[t]);
    else printf("%-6s t=%zu length %.0f exponents %.2f %.2f %.2f\n", name.c_str(), t, L[t], e(t / 4), e(t / 2), e(t));
}

int main(int argc, char** argv) {
    size_t limit = argc > 1 ? atol(argv[1]) : 3000000;
    report("line 1", {1}, false, limit);
    set<pair<size_t, Word>> starts;
    for (int n = 1; n <= 5; n++) for (int m = 0, top = pow(3, n) + .5; m < top; m++) {
        Word w; for (int i = 0, q = m; i < n; i++, q /= 3) w.push_back(1 + q % 3);
        Word best = w; for (int i = 1; i < n; i++) { rotate(w.begin(), w.begin() + 1, w.end()); best = min(best, w); }
        starts.insert({best.size(), best});
    }
    for (auto& s : starts) { string name; for (int c : s.second) name += char('0' + c); report(name, s.second, true, limit); }
}
