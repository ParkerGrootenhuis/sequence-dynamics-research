// Slipped look-and-say on a circle with the counts written in another numeral system: how far a change is felt (reach), and
// how many different stretches of r runs occur.  [Empirical]     Usage: ./stretches SYSTEM SLIP      or: ./stretches table
// The method and the settings are those of slip_reach.cpp (400 joins on each side) and neighbourhoods.cpp (8 million runs).
#include <bits/stdc++.h>
#include "numerals.h"
using namespace std;
typedef vector<int> V; typedef vector<signed char> C;
static vector<Digits> say; static int S;
struct Word { V a, id; };
static void step(Word& w) {
    V v, k, q; int n = w.a.size();
    for (int i = 0; i < n;) { int j = i; while (j < n && w.a[j] == w.a[i]) j++; v.push_back(w.a[i]); k.push_back(j - i); q.push_back(w.id[i]); i = j; }
    int m = v.size(); Word o;
    for (int i = 0; i < m; i++) { if (i + S < m) for (int x : say.at(k[i + S])) o.a.push_back(x), o.id.push_back(q[i]); o.a.push_back(v[i]); o.id.push_back(q[i]); }
    w = move(o);
}
int main(int argc, char** argv) {
    if (argc == 2) { for (string s : {"decimal","negabinary","backwards2","gray","fibonacci","bijective2","backwards3","balanced3","negaternary","factorial","doubled"}) { printf("%-12s", s.c_str()); for (int n = 1; n < 10; n++) { printf(" "); for (int x : numeral(s, n)) printf("%d", x); } puts(""); } return 0; }
    string sys = argv[1]; S = atoi(argv[2]); say.push_back({0}); for (int n = 1; n < 100000; n++) say.push_back(numeral(sys, n));
    Digits st = start_word(sys, S); C w(st.begin(), st.end()), v; V k; size_t before = 0; int steps = 0;
    while (true) {
        size_t old = v.size(); v.clear(); k.clear();
        for (int x : w) if (!v.empty() && v.back() == x) k.back()++; else v.push_back(x), k.push_back(1);
        if (v.size() > 1 && v[0] == v.back()) k[0] += k.back(), v.pop_back(), k.pop_back();
        before = old; if (v.size() >= 8000000) break;
        if (++steps > 400) { printf("%s %d | does not grow: %zu runs after 400 steps\n", argv[1], S, v.size()); return 0; }
        w.clear(); for (size_t i = 0, n = v.size(); i < n; i++) { for (int x : say.at(k[(i + S) % n])) w.push_back(x); w.push_back(v[i]); }
    }
    const size_t n = v.size(); double growth = double(n) / before;
    mt19937_64 g(5); const int N = 400, A = 70, STEPS = 60, NEAR = 3000, FAR = 6000; double total = 0; int near_end = 0;
    for (int side = 0; side < 2; side++) for (int z = 0; z < N; z++) {
        size_t a = g() % (n - A), b, c; auto fits = [&](size_t x) { return side ? v[x + A - 1] != v[a] : v[a + A - 1] != v[x]; };
        do b = g() % (n - A); while (!fits(b)); do c = g() % (n - A); while (!fits(c) || c == b);
        auto make = [&](size_t x, size_t y) { Word o; for (int s = 0; s < 2; s++) for (int i = 0; i < A; i++) { size_t q = (s ? y : x) + i; for (int j = 0; j < k[q]; j++) o.a.push_back(v[q]), o.id.push_back(s * A + i); } return o; };
        Word p = side ? make(b, a) : make(a, b), q = side ? make(c, a) : make(a, c); int best = 0;
        for (int t = 1; t <= STEPS; t++) {
            step(p); step(q); long P = p.a.size(), Q = q.a.size(), m = min(P, Q), i = 0; int d; if (!P || !Q) break;
            if (!side) { while (i < m && p.a[i] == q.a[i]) i++; int e = min(i < P ? p.id[i] : 2 * A, i < Q ? q.id[i] : 2 * A); d = A - e; }
            else { while (i < m && p.a[P - 1 - i] == q.a[Q - 1 - i]) i++; int e = max(i < P ? p.id[P - 1 - i] : 0, i < Q ? q.id[Q - 1 - i] : 0); d = e - A + 1; }
            best = max(best, d);
            for (Word* x : {&p, &q}) for (V* u : {&x->a, &x->id}) { long L = u->size(), lo = side ? max(0L, L - i - FAR) : max(0L, i - NEAR), hi = side ? min(L, L - i + NEAR) : min(L, i + FAR); *u = V(u->begin() + lo, u->begin() + hi); }
        }
        near_end += best > A - 6; total += double(best) / N;
    }
    printf("%s %d | runs %zu growth %.5f longest_run %d reach %.2f near_end %d |", argv[1], S, n, growth, *max_element(k.begin(), k.end()), total, near_end);
    vector<uint64_t> h(n, 88172645463325252ull), s(n), u; for (size_t i = 0; i < n; i++) s[i] = uint64_t(v[i]) * 1009 + k[i] + 7;
    for (int r = 1; r <= 40; r++) { for (size_t i = 0; i < n; i++) { size_t q = i + r - 1; uint64_t x = (h[i] ^ s[q < n ? q : q - n]) * 0x2545F4914F6CDD1Dull; h[i] = x ^ x >> 29; } if (r > 20 && r != 24 && r != 32 && r != 40) continue; u = h; sort(u.begin(), u.end()); printf(" %d:%zu", r, size_t(unique(u.begin(), u.end()) - u.begin())); }
    puts("");
}