// How far does information travel, for slipped look-and-say plain or stuttered, in any base?  [Empirical]
//
// Usage: ./slip_reach KIND BASE SLIP SAMPLES     KIND: plain (run of n d's -> n d) or stutter (-> n written n times, d)
//
// As in reach.cpp: join 70 typical runs A to two different neighbours, let both words evolve, and count how many runs of A,
// back from the join, ever have different descendants. Here only 3,000 symbols on the equal side of the first difference
// and 6,000 beyond it are kept, so that fast rules can be followed for STEPS = 60 steps too. The part cut off cannot
// matter: a rule reads at most S runs away in a step, and the words between only get longer.
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> V;
static bool stutter;
static int B, S;
struct Word { V a, id; };
static void step(Word& w, bool circle) {
    V v, k, q; int n = w.a.size();
    for (int i = 0; i < n;) { int j = i; while (j < n && w.a[j] == w.a[i]) j++; v.push_back(w.a[i]); k.push_back(j - i); q.push_back(w.id[i]); i = j; }
    if (circle && v.size() > 1 && v[0] == v.back()) { k[0] += k.back(); v.pop_back(); k.pop_back(); q.pop_back(); }
    int m = v.size(); Word o; o.a.reserve(3 * n); o.id.reserve(3 * n);
    for (int i = 0; i < m; i++) {
        int j = i + S, c = circle ? k[j % m] : j < m ? k[j] : 0, t[12], z = 0;
        for (int x = c; x; x /= B) t[z++] = x % B;
        for (int r = 0; r < (stutter ? c : 1); r++) for (int y = z; y--;) o.a.push_back(t[y]), o.id.push_back(q[i]);
        o.a.push_back(v[i]); o.id.push_back(q[i]);
    }
    w = move(o);
}
int main(int argc, char** argv) {
    if (argc < 5) { puts("usage: slip_reach KIND BASE SLIP SAMPLES"); return 2; }
    stutter = argv[1][0] == 's'; B = atoi(argv[2]); S = atoi(argv[3]); const int N = atoi(argv[4]), A = 70, STEPS = 60, NEAR = 3000, FAR = 6000;
    mt19937_64 g(5); Word w; w.a = B > 2 ? V{1, 0, 2} : V{1, 0, 0}; w.id = w.a; while (w.a.size() < 3e6) step(w, true);
    V v, k; for (size_t i = 0; i < w.a.size();) { size_t j = i; while (j < w.a.size() && w.a[j] == w.a[i]) j++; v.push_back(w.a[i]); k.push_back(j - i); i = j; }
    double total[2] = {0, 0}, moment = 0; int near_end = 0; V when_all;
    for (int side = 0; side < 2; side++) for (int z = 0; z < N; z++) {
        size_t a = g() % (v.size() - A), b, c;
        auto fits = [&](size_t x) { return side ? v[x + A - 1] != v[a] : v[a + A - 1] != v[x]; };
        do b = g() % (v.size() - A); while (!fits(b));
        do c = g() % (v.size() - A); while (!fits(c) || c == b);
        auto make = [&](size_t x, size_t y) { Word o; for (int s = 0; s < 2; s++) for (int i = 0; i < A; i++) { size_t q = (s ? y : x) + i; for (int j = 0; j < k[q]; j++) o.a.push_back(v[q]), o.id.push_back(s * A + i); } return o; };
        Word p = side ? make(b, a) : make(a, b), q = side ? make(c, a) : make(a, c); int best = 0, when = 0;
        for (int t = 1; t <= STEPS; t++) {
            step(p, false); step(q, false);
            long P = p.a.size(), Q = q.a.size(), n = min(P, Q), i = 0; int d;
            if (!side) { while (i < n && p.a[i] == q.a[i]) i++; int e = min(i < P ? p.id[i] : 2 * A, i < Q ? q.id[i] : 2 * A); d = A - e; }
            else { while (i < n && p.a[P - 1 - i] == q.a[Q - 1 - i]) i++; int e = max(i < P ? p.id[P - 1 - i] : 0, i < Q ? q.id[Q - 1 - i] : 0); d = e - A + 1; }
            if (d > best) best = d, when = t;
            for (Word* x : {&p, &q}) for (V* u : {&x->a, &x->id}) { long L = u->size(), lo = side ? max(0L, L - i - FAR) : max(0L, i - NEAR), hi = side ? min(L, L - i + NEAR) : min(L, i + FAR); *u = V(u->begin() + lo, u->begin() + hi); }
        }
        near_end += best > A - 6; total[side] += double(best) / N; moment += double(best) * best / N; when_all.push_back(when);
    }
    double reach = total[0] + total[1], mean = 0; for (int x : when_all) mean += x / double(when_all.size());
    printf("%s base=%d slip=%d reach=%.2f error=%.2f from_right=%.2f from_left=%.2f time_mean=%.1f near_end=%d\n", stutter ? "stutter" : "plain", B, S, reach,
           sqrt(max(0.0, moment - total[0] * total[0] - total[1] * total[1]) / N), total[0], total[1], mean, near_end);
}
