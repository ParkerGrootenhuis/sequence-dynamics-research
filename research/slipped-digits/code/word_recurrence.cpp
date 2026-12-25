// The shortest recurrence of the true word lengths, modulo 2^31-1, and which pieces its extra factors come from.
//
// Usage: ./word_recurrence GRAPH WORDS TERMS     (GRAPH and WORDS as written by slip_verify for one start)
//
// It follows the start (state 0), adds up the lengths of its pieces, leaves out the first 400 steps and finds the
// shortest recurrence of TERMS further terms, which must be more than twice the degree. It does so three times:
//   whole word     all pieces; this does not depend on where the word was cut
//   growing part   only the pieces of the largest component
//   crumbs         only the pieces of closed cycles that never give off another piece
// and prints each degree with its cyclotomic factors of order up to 400. Written for this repository.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <functional>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
typedef uint64_t U;
static const U P = 2147483647;
static U power(U a, U e) { U r = 1; for (; e; e >>= 1, a = a * a % P) if (e & 1) r = r * a % P; return r; }

// Berlekamp-Massey: s[t] + C[1] s[t-1] + ... + C[L] s[t-L] = 0. `confirmed` counts the terms after the last correction.
static vector<U> shortest(const vector<U>& s, size_t& confirmed) {
    vector<U> C{1}, B{1}; size_t L = 0, m = 1, last = 0; U b = 1;
    for (size_t t = 0; t < s.size(); t++) {
        U d = 0; for (size_t i = 0; i < C.size() && i <= L; i++) d = (d + C[i] * s[t - i]) % P;
        if (!d) { m++; continue; }
        last = t; U c = P - d * power(b, P - 2) % P; vector<U> old = C;
        if (C.size() < B.size() + m) C.resize(B.size() + m, 0);
        for (size_t i = 0; i < B.size(); i++) C[i + m] = (C[i + m] + c * B[i]) % P;
        if (2 * L <= t) { L = t + 1 - L; B = old; b = d; m = 1; } else m++;
    }
    C.resize(L + 1, 0); confirmed = s.size() - 1 - last; return C;
}
static bool divide(vector<U>& a, const vector<U>& q) {          // by a monic q, if it divides a
    if (a.size() < q.size()) return false;
    vector<U> r = a, z(a.size() - q.size() + 1);
    for (size_t i = z.size(); i-- > 0;) { U c = z[i] = r[i + q.size() - 1]; for (size_t j = 0; c && j < q.size(); j++) r[i + j] = (r[i + j] + (P - c) * q[j]) % P; }
    for (size_t i = 0; i + 1 < q.size(); i++) if (r[i]) return false;
    a = z; return true;
}
int main(int argc, char** argv) {
    if (argc < 4) { cerr << "usage: word_recurrence GRAPH WORDS TERMS\n"; return 2; }
    ifstream f(argv[1]), g(argv[2]); const int terms = atoi(argv[3]); int n, m; f >> n >> m;
    vector<vector<pair<int, U>>> to(n); vector<U> length(n); vector<string> word(n);
    for (int i = 0, a, b, w; i < m; i++) { f >> a >> b >> w; to[a].push_back({b, U(w)}); }
    for (auto& x : length) f >> x;
    for (auto& x : word) g >> x;
    if (!f || !g) { puts("bad input"); return 1; }
    for (int i = 0; i < n; i++) if (word[i].size() != length[i]) { puts("GRAPH and WORDS do not belong together"); return 1; }

    // strongly connected components
    vector<vector<int>> back(n); for (int i = 0; i < n; i++) for (auto& e : to[i]) back[e.first].push_back(i);
    vector<int> order, comp(n, -1), size; vector<char> seen(n, 0);
    for (int s = 0; s < n; s++) {
        if (seen[s]) continue;
        vector<pair<int, size_t>> path{{s, 0}}; seen[s] = 1;
        while (!path.empty()) {
            int x = path.back().first;
            if (path.back().second < to[x].size()) { int y = to[x][path.back().second++].first; if (!seen[y]) { seen[y] = 1; path.push_back({y, 0}); } }
            else { order.push_back(x); path.pop_back(); }
        }
    }
    for (int i = n - 1; i >= 0; i--) {
        if (comp[order[i]] >= 0) continue;
        int k = size.size(); size.push_back(0); vector<int> todo{order[i]}; comp[order[i]] = k;
        while (!todo.empty()) { int x = todo.back(); todo.pop_back(); size[k]++; for (int y : back[x]) if (comp[y] < 0) { comp[y] = k; todo.push_back(y); } }
    }
    const int growing = max_element(size.begin(), size.end()) - size.begin();
    vector<char> closed(size.size(), 1);
    for (int i = 0; i < n; i++) { U out = 0; for (auto& e : to[i]) out += e.second; if (out != 1 || comp[to[i][0].first] != comp[i]) closed[comp[i]] = 0; }
    printf("pieces: %d, in the growing part: %d\n", n, size[growing]);
    set<string> shown;
    for (int i = 0; i < n; i++) if (closed[comp[i]] && size[comp[i]] > 1 && comp[i] != growing) {
        string line; vector<int> loop; for (int k = 0, y = i; k < size[comp[i]]; k++, y = to[y][0].first) loop.push_back(y);
        int start = 0; for (size_t k = 0; k < loop.size(); k++) if (length[loop[k]] > length[loop[(k + 1) % loop.size()]]) start = (k + 1) % loop.size();
        for (size_t k = 0; k < loop.size(); k++) line += (k ? ", " : "") + word[loop[(start + k) % loop.size()]];
        if (shown.insert(to_string(comp[i])).second) printf("crumb: a cycle of %d pieces: %s\n", size[comp[i]], line.c_str());
    }

    map<int, vector<U>> cyclotomic;
    for (int k = 1; k <= 400; k++) { vector<U> q(k + 1, 0); q[0] = P - 1; q[k] = 1; for (int d = 1; d < k; d++) if (k % d == 0) divide(q, cyclotomic[d]); cyclotomic[k] = q; }
    const char* name[3] = {"whole word", "growing part", "crumbs"}; vector<U> s[3], a(n, 0), b; a[0] = 1;
    for (int t = 0; t < 400 + terms; t++) {
        if (t >= 400) {
            U sum[3] = {0, 0, 0};
            for (int i = 0; i < n; i++) if (a[i]) { U z = a[i] * length[i]; sum[0] = (sum[0] + z) % P; if (comp[i] == growing) sum[1] = (sum[1] + z) % P; else if (closed[comp[i]]) sum[2] = (sum[2] + z) % P; }
            for (int k = 0; k < 3; k++) s[k].push_back(sum[k]);
        }
        b.assign(n, 0); for (int i = 0; i < n; i++) if (a[i]) for (auto& e : to[i]) b[e.first] = (b[e.first] + a[i] * e.second) % P;
        a.swap(b);
    }
    for (int k = 0; k < 3; k++) {
        size_t confirmed; vector<U> c = shortest(s[k], confirmed); size_t degree = c.size() - 1;
        if (confirmed < 50) { printf("%s: no recurrence found, take more terms\n", name[k]); return 1; }
        reverse(c.begin(), c.end()); string text;
        for (auto& q : cyclotomic) while (divide(c, q.second)) text += (text.empty() ? "" : " ") + to_string(q.first);
        printf("%s: recurrence degree %zu, cyclotomic factors of order {%s}, without them %zu\n", name[k], degree, text.c_str(), c.size() - 1);
    }
}
