// Neighbour-count rules on a circle: the last run of the word is next to the first.  [Empirical]
//
// Usage: ./circles MAXLENGTH SYMBOLS       (data/circles.txt is the output of ./circles 6 3, about 20
// minutes) For fifteen rules, runs every circular start (up to rotation) of the given length and symbols, and
// sorts them into: settles (with period), polynomial growth, or exponential growth, with the measured
// growth factors. "subexponential" means it grew past 400,000 symbols by less than 3% per step.
// A word that is a single run counts as its own neighbour. Written for this repository.
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> V;
typedef vector<pair<int, int>> R;
R runs(const V& a, bool circ) {
    R r;
    for (int x : a) {
        if (r.size() && r.back().first == x)
            r.back().second++;
        else
            r.push_back({x, 1});
    }
    if (circ && r.size() > 1 && r[0].first == r.back().first) {
        r[0].second += r.back().second;
        r.pop_back();
    }
    return r;
}
typedef function<int(int, int, int, int)> F;  // p,k,l,v
V step(const F& f, const V& a, bool circ) {
    R r = runs(a, circ);
    int n = r.size();
    V o;
    o.reserve(2 * n);
    for (int i = 0; i < n; i++) {
        int p = i ? r[i - 1].second : (circ ? r[n - 1].second : 0),
            l = i + 1 < n ? r[i + 1].second : (circ ? r[0].second : 0);
        o.push_back(f(p, r[i].second, l, r[i].first));
        o.push_back(r[i].first);
    }
    return o;
}
V canon(const V& a) {
    int n = a.size(), i = 0, j = 1, k = 0;
    while (i < n && j < n && k < n) {
        int x = a[(i + k) % n], y = a[(j + k) % n];
        if (x == y) {
            k++;
            continue;
        }
        if (x > y)
            i += k + 1;
        else
            j += k + 1;
        if (i == j) j++;
        k = 0;
    }
    int s = min(i, j);
    V b(n);
    for (int q = 0; q < n; q++) b[q] = a[(s + q) % n];
    return b;
}
string S(const V& a) {
    string s;
    for (int x : a) s += x < 10 ? string(1, '0' + x) : "(" + to_string(x) + ")";
    return s;
}
int main(int c, char** v) {
    int N = atoi(v[1]), A = atoi(v[2]);
    vector<pair<string, F>> rules = {
        {"look-and-say k", [](int p, int k, int l, int) { return k; }},
        {"left-only p+1", [](int p, int k, int l, int) { return p + 1; }},
        {"right-only l+1", [](int p, int k, int l, int) { return l + 1; }},
        {"left+self", [](int p, int k, int l, int) { return p + k; }},
        {"NC1 k+l", [](int p, int k, int l, int) { return k + l; }},
        {"blind sum", [](int p, int k, int l, int) { return p + l; }},
        {"NC2", [](int p, int k, int l, int) { return p + k + l; }},
        {"NC max", [](int p, int k, int l, int) { return max({p, k, l}); }},
        {"NC min", [](int p, int k, int l, int) { return min({p, k, l}); }},
        {"NC median", [](int p, int k, int l, int) { return max(min(p, k), min(max(p, k), l)); }},
        {"blind max", [](int p, int k, int l, int) { return max(p, l); }},
        {"NC range", [](int p, int k, int l, int) { return max({p, k, l}) - min({p, k, l}); }},
        {"consensus", [](int p, int k, int l, int) { return p == l ? p : k; }},
        {"rebellion",
         [](int p, int k, int l, int) { return k > max(p, l)   ? min(p, l)
                                               : k < min(p, l) ? max(p, l)
                                                               : k; }},
        {"difference-and-say", [](int p, int k, int l, int v) { return 1 + abs(k - v); }}};
    // line reference from (1)
    for (auto& [nm, f] : rules) {
        map<string, int> cls;
        map<string, string> ex;
        map<string, V> exs;
        double gmin = 9, gmax = 0;
        int tot = 0, maxset = 0;
        set<pair<V, int>> attract;
        for (int n = 1; n <= N; n++) {
            V w(n, 1);
            while (1) {
                if (canon(w) == w) {
                    tot++;
                    V a = w;
                    int t = 0;
                    size_t last = 0;
                    int since = 0;
                    map<V, int> seen;
                    string res;
                    vector<size_t> L;
                    while (1) {
                        if (a.size() != last) {
                            last = a.size();
                            since = t;
                            seen.clear();
                        }
                        L.push_back(a.size());
                        if (a.size() < 3000 && t - since >= 0) {
                            V q = canon(a);
                            auto it = seen.find(q);
                            if (it != seen.end()) {
                                int per = t - it->second;
                                res = "settles, period " + to_string(per);
                                attract.insert({min_element(seen.begin(), seen.end(),
                                                            [&](auto& x, auto& y) {
                                                                bool a1 = x.second >= it->second,
                                                                     b1 = y.second >= it->second;
                                                                if (a1 != b1) return a1;
                                                                return x.first < y.first;
                                                            })
                                                    ->first,
                                                per});
                                maxset = max(maxset, since);
                                break;
                            }
                            if (seen.size() < 3000) seen[q] = t;
                        }
                        if (a.size() > 400000) {
                            double g = pow((double)L[t] / L[t - 8], 1 / 8.);
                            if (g > 1.03) {
                                res = "exponential";
                                gmin = min(gmin, g);
                                gmax = max(gmax, g);
                            } else
                                res = "subexponential";
                            break;
                        }
                        if (t >= 1500) {
                            double e = log((double)L[t] / L[t / 2]) / log(2.);
                            char b[60];
                            snprintf(b, 60, "polynomial, exponent %.1f", e);
                            res = b;
                            break;
                        }
                        a = step(f, a, true);
                        t++;
                    }
                    cls[res]++;
                    if (!ex.count(res) || ex[res].size() > S(w).size()) ex[res] = S(w);
                }
                int i = n - 1;
                while (i >= 0 && w[i] == A) w[i--] = 1;
                if (i < 0) break;
                w[i]++;
            }
        }
        V a{1};
        vector<size_t> L;
        while (a.size() < 400000 && L.size() < 1500) {
            L.push_back(a.size());
            a = step(f, a, false);
        }
        double g = pow((double)L.back() / L[L.size() - 9], 1 / 8.),
               e = log((double)L.back() / L[L.size() / 2]) / log(2.);
        printf("\n%s  [line from 1: %s]\n", nm.c_str(),
               L.size() < 1500
                   ? ("growth ~" + to_string(g)).c_str()
                   : ("no exp growth, exponent " + to_string(e) + ", length " + to_string(L.back())).c_str());
        for (auto& [k, m] : cls)
            printf(
                "   %5d of %d  %s%s   e.g. start %s\n", m, tot, k.c_str(),
                k == "exponential" ? (" (" + to_string(gmin) + " to " + to_string(gmax) + ")").c_str() : "",
                ex[k].c_str());
        if (attract.size()) {
            printf("   %zu settled patterns (slowest settles at step %d):", attract.size(), maxset);
            int z = 0;
            for (auto& [q, p] : attract) {
                if (q.size() <= 14 && z++ < 7) printf(" %s/p%d", S(q).c_str(), p);
            }
            puts("");
        }
        fflush(stdout);
    }
}
