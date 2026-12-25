// Slipped look-and-say in base B on a circle: find cuts, prove them, and build the closed list of pieces.
//
// The rule: go round the circle once; say each count right away, written in base B, but its digit S runs late. So
// before the digit of run i stands the count of run i+S, and that count can have several symbols.
//
// With an s after the base (3s) the rule stutters, as in Comes's look-and-say: a count n is said n times, 111 ->
// 3331. Instead of a base, B can be the name of a numeral system in numerals/numerals.h, such as gray.
//
// Usage: ./base_cuts B S START THRESHOLD GRAPH WORDS [CUTS]
//   without CUTS   finds cuts while it builds the list: whenever a piece is longer than THRESHOLD it looks for a new
//   one.
//                  Then it starts afresh with the fixed list of cuts. Writes them to GRAPH.cuts.
//   with CUTS      uses only the cuts in that file.
// Either way, every cut is proved by following its pattern until the pattern comes back around a descendant of the
// cut (see slip_verify.cpp, whose method this is). A cut may fall before, inside or after the count between its two
// sides, wherever the touching symbols differ. The final list is complete for the given start, and its lengths are
// compared with a direct run up to 3,000,000 symbols. GRAPH and WORDS are in the format of slip_verify, for
// word_recurrence.cpp and merge_states.cpp. Written for this repository.
#include <bits/stdc++.h>
#include "numerals/numerals.h"
using namespace std;
typedef string W;
static int B, S;
struct Run {
    int start, value, length;
};
static void runs(const W& a, vector<Run>& r) {
    r.clear();
    for (int i = 0, n = a.size(); i < n; i++) {
        if (!i || a[i] != a[i - 1]) r.push_back({i, a[i], 0});
        r.back().length++;
    }
}
static bool stutter;
static string numerals;  // another way of writing counts, if B is a name such as gray
static W num(int q) {  // how a count is written: once, or q times if the rule stutters
    W s, all;
    if (!numerals.empty()) {
        static map<int, W> known;
        W& w = known[q];
        if (w.empty())
            for (int x : numeral(numerals, q)) w += char(x);
        return w;
    }
    for (int x = q; x; x /= B) s += char(x % B);
    reverse(s.begin(), s.end());
    for (int i = 0; i < (stutter ? q : 1); i++) all += s;
    return all;
}
struct Info {
    vector<int> ahead;
    int k = 0;
    W gift;
    bool operator<(const Info& o) const { return tie(ahead, k, gift) < tie(o.ahead, o.k, o.gift); }
    bool operator==(const Info& o) const { return ahead == o.ahead && k == o.k && gift == o.gift; }
};
// How long to follow a pattern before giving up: steps, symbols and places. Smaller numbers can only miss a cut, never
// accept a false one, and they make the search much faster when runs are long. Base 4 with stuttering and S = 2 needs
// g++ ... -DMAXP=16 -DMAXW=600 -DMAXN=3000
#ifndef MAXP
#define MAXP 80
#endif
#ifndef MAXW
#define MAXW 6000
#endif
#ifndef MAXN
#define MAXN 2000000
#endif
// Is it true that a word can always be cut after the first symbol of this pattern? If so, path says what crosses the
// cut at each step: the lengths of the S runs beyond it, and the symbols of the next count that go to the left side.
static bool prove(const W& pat, vector<Info>& path) {
    struct N {
        int par;
        Info x;
    };
    vector<N> nd;
    map<int, int> cuts{{1, -1}};
    W w = pat;
    vector<Run> r;
    if (pat.size() < 2 || pat[0] == pat[1]) return false;
    for (int t = 0; t < MAXP; t++) {
        runs(w, r);
        W next;
        map<int, int> nc;
        for (size_t i = 0; i + S + 1 < r.size(); i++) {
            W c = num(r[i + S].length);
            int at = next.size();
            auto it = cuts.find(r[i].start);
            if (it != cuts.end() && i > 0) {
                for (int k = 0; k <= (int)c.size(); k++) {
                    char l = k ? c[k - 1] : char(r[i - 1].value), g = k < (int)c.size() ? c[k] : char(r[i].value);
                    if (l == g) continue;
                    Info x;
                    for (int j = 0; j < S; j++) x.ahead.push_back(r[i + j].length);
                    x.k = k;
                    x.gift = c.substr(0, k);
                    nd.push_back({it->second, x});
                    nc.emplace(at + k, nd.size() - 1);
                }
            }
            next += c;
            next += char(r[i].value);
        }
        if (nc.empty()) return false;
        for (auto& q : nc)
            if (q.first > 0 && next.compare(q.first - 1, pat.size(), pat) == 0) {
                path.clear();
                for (int x = q.second; x >= 0; x = nd[x].par) path.push_back(nd[x].x);
                reverse(path.begin(), path.end());
                return true;
            }
        int from = max(0, nc.begin()->first - 1);
        w = next.substr(from, MAXW);
        cuts.clear();
        for (auto& q : nc)
            if (q.first - from < (int)w.size() && q.first - from > 0) cuts.emplace(q.first - from, q.second);
        if (nd.size() > MAXN) return false;
    }
    return false;
}
template <class T>
struct Dr {
    vector<T> now;
    vector<int> next;
    map<vector<T>, int> known;
    int add(vector<T> q) {
        for (size_t d = 1; d <= q.size(); d++) {
            bool ok = q.size() % d == 0;
            for (size_t i = d; ok && i < q.size(); i++) ok = q[i] == q[i - d];
            if (ok) {
                q.resize(d);
                break;
            }
        }
        auto it = known.find(q);
        if (it != known.end()) return it->second;
        int f = now.size(), n = q.size();
        for (int i = 0; i < n; i++) {
            now.push_back(q[i]);
            next.push_back(f + (i + 1) % n);
            vector<T> o(q);
            rotate(o.begin(), o.begin() + i, o.end());
            known[o] = f + i;
        }
        return f;
    }
};
struct Cut {
    W pat;
    int L, R;
    size_t per;
};
static vector<Cut> cuts;
static Dr<int> ld;
static Dr<Info> rd;
struct Node {
    array<int, 10> c{};
    int cut = -1;
};
static vector<Node> trie(1);
static bool add(const W& p) {
    vector<Info> path;
    if (!prove(p, path)) return false;
    vector<int> b;
    for (auto& x : path) b.push_back(x.k);
    Cut c{p, ld.add(b), rd.add(path), path.size()};
    int x = 0;
    for (char h : p) {
        if (!trie[x].c[(int)h]) {
            int z = trie.size();
            trie[x].c[(int)h] = z;
            trie.emplace_back();
        }
        x = trie[x].c[(int)h];
    }
    if (trie[x].cut < 0) {
        trie[x].cut = cuts.size();
        cuts.push_back(c);
    }
    return true;
}
static int find(const W& a, size_t j) {
    int best = -1, x = 0;
    for (size_t i = j - 1; i < a.size(); i++) {
        x = trie[x].c[(int)a[i]];
        if (!x) break;
        int d = trie[x].cut;
        if (d >= 0 && (best < 0 || cuts[d].per < cuts[best].per)) best = d;
    }
    return best;
}
struct St {
    W w;
    int L, R;
    bool operator<(const St& o) const { return tie(w, L, R) < tie(o.w, o.L, o.R); }
};
static W circ(const W& a) {
    static vector<Run> r;
    runs(a, r);
    if (r.size() > 1 && r[0].value == r.back().value) {
        r[0].length += r.back().length;
        r.pop_back();
    }
    W o;
    for (size_t i = 0; i < r.size(); i++) {
        o += num(r[(i + S) % r.size()].length);
        o += char(r[i].value);
    }
    return o;
}
static W step(const St& s) {
    static vector<Run> r;
    runs(s.w, r);
    const Info& b = rd.now[s.R];
    W o;
    for (size_t i = 0; i < r.size(); i++) {
        size_t q = i + S;
        W c = num(q < r.size() ? r[q].length : b.ahead[q - r.size()]);
        if (!i) c = c.substr(ld.now[s.L]);
        o += c;
        o += char(r[i].value);
    }
    return o + b.gift;
}
static set<W> failed;
static bool search(const W& b) {  // find one new cut inside b, shortest pattern first
    static const int ws[] = {6,  8,  10, 12, 14, 16, 18, 20,  22,  24,  27,  30,  34, 38,
                             43, 48, 54, 60, 70, 80, 95, 110, 130, 150, 180, 210, 250};
    for (int w : ws) {
        if (w > (int)b.size()) break;
        for (size_t j = 1; j - 1 + w <= b.size(); j++) {
            if (b[j] == b[j - 1]) continue;
            W p = b.substr(j - 1, w);
            if (failed.count(p)) continue;
            if (add(p)) return true;
            failed.insert(p);
        }
    }
    return false;
}
int main(int c, char** v) {
    if (c < 7) {
        cerr << "usage: base_cuts B S START THRESHOLD GRAPH WORDS [CUTS]\n";
        return 2;
    }
    B = atoi(v[1]);
    if (B)
        stutter = string(v[1]).back() == 's';
    else
        numerals = v[1];
    S = atoi(v[2]);
    W start;
    for (char* p = v[3]; *p; p++) start += char(*p - '0');
    size_t T = atoi(v[4]);
    bool given = c > 7;
    if (given) {
        ifstream f(v[7]);
        W p;
        while (f >> p) {
            for (char& x : p) x -= '0';
            if (!add(p)) {
                puts("cut not proved");
                return 1;
            }
        }
    }
    const size_t LIMIT = 3000000;
    for (int pass = given ? 1 : 0; pass < 2; pass++) {
        vector<St> st;
        map<St, int> ix;
        auto id = [&](const St& s) {
            auto r = ix.emplace(s, st.size());
            if (r.second) st.push_back(s);
            return r.first->second;
        };
        W a = start;
        int s0 = 0;
        bool open = false;
        for (; !open; s0++) {
            if (a.size() > 60000) {
                puts("never opened");
                return 1;
            }
            W ar = a;
            while (ar.size() < 2 * a.size() + 600) ar += a;
            for (size_t j = 1; j <= a.size() && !open; j++) {
                if (ar[j] == ar[j - 1]) continue;
                int d = find(ar, j);
                if (d >= 0) {
                    id({ar.substr(j, a.size()), cuts[d].L, cuts[d].R});
                    open = true;
                }
            }
            if (!open && !pass && a.size() > 200) {
                if (search(ar.substr(0, 600))) {
                    s0--;
                    continue;
                }
            }
            if (!open)
                a = circ(a);
            else
                break;
        }
        vector<vector<pair<int, int>>> E;
        size_t big = 0;
        bool stuck = false;
        for (size_t i = 0; i < st.size(); i++) {
            big = max(big, st[i].w.size());
            if (st.size() > LIMIT || big > 60000) {
                stuck = true;
                break;
            }
            St s = st[i];
            W b = step(s);
            vector<St> kids;
            while (true) {
                kids.clear();
                size_t from = 0;
                int L = ld.next[s.L];
                for (size_t j = 1; j < b.size(); j++) {
                    if (b[j] == b[j - 1]) continue;
                    int d = find(b, j);
                    if (d < 0) continue;
                    kids.push_back({b.substr(from, j - from), L, cuts[d].R});
                    from = j;
                    L = cuts[d].L;
                }
                kids.push_back({b.substr(from), L, rd.next[s.R]});
                if (pass) break;
                bool more = false;
                for (auto& k : kids)
                    if (k.w.size() > T && !more) more = search(k.w);
                if (!more) break;
            }
            map<int, int> ch;
            for (auto& k : kids) ch[id(k)]++;
            E.emplace_back(ch.begin(), ch.end());
        }
        if (stuck) {
            printf("pass %d NOT CLOSED: %zu pieces, longest %zu, %zu cuts\n", pass + 1, st.size(), big, cuts.size());
            auto& x =
                *max_element(st.begin(), st.end(), [](const St& p, const St& q) { return p.w.size() < q.w.size(); });
            for (char h : x.w.substr(0, 1500)) putchar('0' + h);
            puts("");
            return 1;
        }
        printf("pass %d closed: %zu pieces, longest %zu, %zu cuts, circle opened at step %d\n", pass + 1, st.size(),
               big, cuts.size(), s0);
        if (pass) {
            map<int, uint64_t> now{{0, 1}};
            int t = 0;
            for (;; t++) {
                uint64_t z = 0;
                for (auto& x : now) z += x.second * st[x.first].w.size();
                if (z != a.size()) {
                    printf("WRONG LENGTH at step %d\n", t);
                    return 1;
                }
                if (z > 3000000) break;
                map<int, uint64_t> n2;
                for (auto& x : now)
                    for (auto& e : E[x.first]) n2[e.first] += x.second * e.second;
                now.swap(n2);
                a = circ(a);
            }
            printf("lengths agree with a direct run for %d steps\n", t);
            size_t m = 0;
            for (auto& e : E) m += e.size();
            FILE* f = fopen(v[5], "w");
            fprintf(f, "%zu %zu\n", st.size(), m);
            for (size_t i = 0; i < E.size(); i++)
                for (auto& e : E[i]) fprintf(f, "%zu %d %d\n", i, e.first, e.second);
            for (auto& s : st) fprintf(f, "%zu ", s.w.size());
            fprintf(f, "\n0\n");
            fclose(f);
            f = fopen(v[6], "w");
            for (auto& s : st) {
                for (char x : s.w) fputc('0' + x, f);
                fputc('\n', f);
            }
            fclose(f);
            f = fopen((W(v[5]) + ".cuts").c_str(), "w");
            for (auto& q : cuts) {
                for (char x : q.pat) fputc('0' + x, f);
                fputc('\n', f);
            }
            fclose(f);
        }
    }
}
