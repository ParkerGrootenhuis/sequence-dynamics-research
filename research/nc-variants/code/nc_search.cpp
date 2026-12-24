// Search for cuts that close a neighbour-count grammar (count f(p,k,l) first, then the value; seed 1).
// For NC Range it writes a list that nc_verify.cpp can prove afresh; nothing here is trusted. The
// published proof of NC Range turned out to need none of these cuts, only the frozen one.
//
// Usage: ./nc_search RULE MAX_PERIOD MAX_STATES CUTS WINDOW_RUNS SECONDS FROZEN_MARGIN [GRAPH]
//   RULE: 0 range, 1 NC1 (k+l), 2 NC2 (p+k+l), 3 blind sum (p+l), 4 blind max, 5 consensus.
//   NC Range:  ./nc_search 0 40 400000 cuts.txt 60 40 3     (about a minute on two cores)
//   Consensus: ./nc_search 5 12 400000 cuts.txt 90 15 0
//   Controls:  ./nc_search 1 12 400000 nc1.txt 40 10 0      (likewise rules 2 and 4)
// FROZEN_MARGIN 0 turns the frozen cuts off; they are only meaningful for NC Range. If CUTS already
// exists its ordinary cuts are the starting point. Time limits make runs differ slightly.
// The two-sided counterpart of ../../slipped-counts/code/slip_search.cpp. Written for this repository.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef string W;
typedef uint64_t U;
typedef function<int(int, int, int)> F0;
static int rule;
static inline int f(int p, int k, int l) {
    switch (rule) {
        case 0:
            return max({p, k, l}) - min({p, k, l});
        case 1:
            return k + l;
        case 2:
            return p + k + l;
        case 3:
            return p + l;
        case 4:
            return max(p, l);
        case 5:
            return p == l ? p : k;
    }
    return 0;
}
struct R {
    int s, v, k;
};
static void runs(const W& a, vector<R>& r) {
    r.clear();
    for (int i = 0, n = a.size(); i < n; i++) {
        if (!i || a[i] != a[i - 1]) r.push_back({i, a[i], 0});
        r.back().k++;
    }
}
struct Ph {
    unsigned char p, l, bit, c;
    bool operator==(const Ph& o) const { return p == o.p && l == o.l && bit == o.bit && c == o.c; }
};
static bool prove(const W& pat, int cut, int H, vector<Ph>& path, int cap = 5000) {
    if (cut < 1 || cut >= (int)pat.size() || pat[cut - 1] == pat[cut]) return false;
    struct N {
        int par;
        Ph x;
    };
    static thread_local vector<N> nd;
    nd.clear();
    W a = pat, o;
    vector<pair<int, int>> B{{cut, -1}}, nb;
    static thread_local vector<R> r;
    for (int t = 0; t < H; t++) {
        runs(a, r);
        int n = r.size();
        if (n < 6) return false;
        o.clear();
        nb.clear();
        o += (char)r[1].v;
        size_t b = 0;
        for (int i = 2; i <= n - 3; i++) {
            int c = f(r[i - 1].k, r[i].k, r[i + 1].k);
            while (b < B.size() && B[b].first < r[i].s) b++;
            if (b < B.size() && B[b].first == r[i].s) {
                int at = o.size();
                Ph x{(unsigned char)r[i - 1].k, (unsigned char)r[i].k, 0, 0};
                if (r[i - 1].v != c) {
                    nd.push_back({B[b].second, x});
                    nb.push_back({at, (int)nd.size() - 1});
                }
                if (c != r[i].v) {
                    x.bit = 1;
                    x.c = c;
                    nd.push_back({B[b].second, x});
                    nb.push_back({at + 1, (int)nd.size() - 1});
                }
            }
            o += (char)c;
            o += (char)r[i].v;
        }
        if (nb.empty()) return false;
        for (auto& q : nb) {
            int s = q.first - cut;
            if (s >= 0 && s + pat.size() <= o.size() && !memcmp(&o[s], &pat[0], pat.size())) {
                path.clear();
                for (int x = q.second; x >= 0; x = nd[x].par) path.push_back(nd[x].x);
                reverse(path.begin(), path.end());
                return true;
            }
        }
        int lo = max(0, nb[0].first - cap / 2), hi = min((int)o.size(), nb.back().first + cap / 2);
        a = o.substr(lo, hi - lo);
        B.clear();
        for (auto& q : nb) B.push_back({q.first - lo, q.second});
    }
    return false;
}
struct Cut {
    W p;
    int off;
    vector<Ph> ph;
    int L, Rr;
    bool fz;
};
static vector<Cut> cuts;
struct T {
    array<int, 24> n;
    vector<int> id;
    T() { n.fill(0); }
};
static vector<T> tr(1);
struct Dr {
    vector<Ph> now;
    vector<int> nx;
    map<vector<array<int, 3>>, int> m;
};
static Dr LD, RD;
static int intern(Dr& d, vector<Ph> q, bool left, bool own) {
    for (auto& x : q) {
        if (left) {
            x.l = 0;
            x.c = 0;
        } else
            x.p = 0;
    }
    for (size_t e = 1; e <= q.size(); e++)
        if (q.size() % e == 0) {
            bool ok = true;
            for (size_t i = e; ok && i < q.size(); i++) ok = q[i] == q[i - e];
            if (ok) {
                q.resize(e);
                break;
            }
        }
    auto key = [&](const vector<Ph>& z) {
        vector<array<int, 3>> k;
        for (auto& x : z) k.push_back({x.p + 100 * x.l, x.bit, x.c});
        return k;
    };
    if (!own) {
        auto it = d.m.find(key(q));
        if (it != d.m.end()) return it->second;
    }
    int b = d.now.size(), n = q.size();
    for (int i = 0; i < n; i++) {
        d.now.push_back(q[i]);
        d.nx.push_back(b + (i + 1) % n);
        if (!own) {
            auto z = q;
            rotate(z.begin(), z.begin() + i, z.end());
            d.m[key(z)] = b + i;
        }
    }
    return b;
}
static bool add(const W& p, int off, const vector<Ph>& ph) {
    int x = 0;
    for (char c : p) {
        if (!tr[x].n[(int)c]) {
            tr[x].n[(int)c] = tr.size();
            tr.emplace_back();
        }
        x = tr[x].n[(int)c];
    }
    for (int d : tr[x].id)
        if (cuts[d].off == off) return false;
    tr[x].id.push_back(cuts.size());
    cuts.push_back({p, off, ph, intern(LD, ph, true, false), intern(RD, ph, false, false), false});
    return true;
}
static int FM = 0, FL, FR;                 // frozen margin; drivers
static bool frozenAt(const W& a, int j) {  // ...222x|222y..., FM markers each side
    int n = a.size();
    if (j - 4 * FM < 0 || j + 4 * FM > n) return false;
    for (int m = 0; m < FM; m++) {
        int u = j - 4 * (m + 1);
        if (a[u] != 2 || a[u + 1] != 2 || a[u + 2] != 2 || a[u + 3] == 2) return false;
        u = j + 4 * m;
        if (a[u] != 2 || a[u + 1] != 2 || a[u + 2] != 2 || a[u + 3] == 2) return false;
    }
    return j - 4 * FM == 0 || a[j - 4 * FM - 1] != 2;
}
static void findcuts(const W& a, vector<int>& best) {
    int n = a.size();
    best.assign(n + 1, -1);
    for (int i = 0; i < n; i++) {
        int x = 0;
        for (int j = i; j < n; j++) {
            x = tr[x].n[(int)a[j]];
            if (!x) break;
            for (int d : tr[x].id) {
                int& b = best[i + cuts[d].off];
                if (b < 0 ||
                    make_pair(cuts[d].ph.size(), (size_t)d) < make_pair(cuts[b].ph.size(), (size_t)b))
                    b = d;
            }
        }
    }
    if (FM)
        for (int j = 1; j < n; j++)
            if (best[j] < 0 && a[j] == 2 && a[j - 1] != 2 && frozenAt(a, j)) best[j] = -2;
}
static unordered_set<U> failed;
static int WM = 60;
static int census(const W& a, int samples, U seed, int H, double budget) {
    vector<R> r;
    runs(a, r);
    int n = r.size();
    if (n < 16) return 0;
    mt19937_64 g(seed);
    vector<int> ix;
    vector<int> bc;
    findcuts(a, bc);
    for (int i = 4; i < n - 4; i++)
        if (bc[r[i].s] == -1) ix.push_back(i);
    shuffle(ix.begin(), ix.end(), g);
    if ((int)ix.size() > samples) ix.resize(samples);
    int got = 0;
    double t0 = omp_get_wtime();
    static const int ws[] = {6, 9, 14, 20, 28, 40, 60, 90};
    const int BL = 64;
    for (size_t b = 0; b < ix.size(); b += BL) {
        if (omp_get_wtime() - t0 > budget) break;
        struct Z {
            W p;
            int off;
            vector<Ph> ph;
        };
        vector<Z> fo(BL);
        vector<U> fk(BL, 0);
        if (b && got) findcuts(a, bc);
#pragma omp parallel for schedule(dynamic, 1)
        for (int q = 0; q < BL; q++) {
            if (b + q >= ix.size()) continue;
            int i = ix[b + q], c = r[i].s;
            if (bc[c] != -1) continue;
            auto win = [&](int w) {
                int lo = i - w >= 0 ? r[i - w].s : 0, hi = i + w < n ? r[i + w].s : a.size();
                return make_pair(lo, hi);
            };
            {
                auto z = win(WM);
                fk[q] = (hash<string_view>()(string_view(a).substr(z.first, z.second - z.first)) * 31 +
                         (c - z.first)) |
                        1;
                if (failed.count(fk[q])) continue;
            }
            int plo = -1, phi = -1;
            for (int w : ws) {
                if (w > WM) break;
                auto z = win(w);
                if (z.first == plo && z.second == phi) break;
                plo = z.first;
                phi = z.second;
                W p = a.substr(z.first, z.second - z.first);
                int off = c - z.first;
                vector<Ph> ph, p2;
                if (!prove(p, off, H, ph)) continue;
                for (int side = 0; side < 2; side++)
                    for (int st = max<int>((side ? p.size() - off : off) / 2, 1); st;) {
                        bool ok = false;
                        if (side) {
                            if ((int)p.size() - st > off && prove(p.substr(0, p.size() - st), off, H, p2)) {
                                p.resize(p.size() - st);
                                ok = true;
                            }
                        } else if (off - st >= 1 && prove(p.substr(st), off - st, H, p2)) {
                            p = p.substr(st);
                            off -= st;
                            ok = true;
                        }
                        if (ok)
                            ph = p2;
                        else
                            st /= 2;
                    }
                fo[q] = {p, off, ph};
                break;
            }
        }
        for (int q = 0; q < BL; q++) {
            if (fo[q].ph.size())
                got += add(fo[q].p, fo[q].off, fo[q].ph);
            else if (fk[q])
                failed.insert(fk[q]);
        }
    }
    return got;
}
struct St {
    W a;
    int L, Rr;
};
static deque<St> st;
struct Hs {
    size_t operator()(int i) const {
        auto& s = st[i];
        return hash<W>()(s.a) ^ (s.L * 0x9e3779b97f4a7c15ull) ^ (s.Rr * 0xc2b2ae3d27d4eb4full);
    }
};
struct Eq {
    bool operator()(int i, int j) const {
        auto &a = st[i], &b = st[j];
        return a.L == b.L && a.Rr == b.Rr && a.a == b.a;
    }
};
static W step(const St& s) {
    static vector<R> r;
    runs(s.a, r);
    int n = r.size();
    const Ph &A = LD.now[s.L], &B = RD.now[s.Rr];
    W o;
    for (int i = 0; i < n; i++) {
        int c = f(i ? r[i - 1].k : A.p, r[i].k, i + 1 < n ? r[i + 1].k : B.l);
        if (i || !A.bit) o += (char)c;
        o += (char)r[i].v;
    }
    if (B.bit) o += (char)B.c;
    return o;
}
static string show(const W& a) {
    string s;
    for (char c : a) s += c < 10 ? char('0' + c) : char('a' + c - 10);
    return s;
}
int main(int c, char** v) {
    if (c < 8) {
        puts("usage: nc_search RULE MAX_PERIOD MAX_STATES CUTS WINDOW_RUNS SECONDS FROZEN_MARGIN [GRAPH]");
        return 2;
    }
    rule = atoi(v[1]);
    int H = atoi(v[2]);
    size_t lim = atol(v[3]);
    WM = atoi(v[5]);
    FM = atoi(v[7]);
    double T0 = omp_get_wtime();
    auto el = [&] { return omp_get_wtime() - T0; };
    int zl = intern(LD, {Ph{0, 0, 0, 0}}, true, false), zr = intern(RD, {Ph{0, 0, 0, 0}}, false, false);
    FL = intern(LD, {Ph{1, 0, 0, 0}}, true, true);
    FR = intern(RD, {Ph{0, 3, 0, 0}}, false, true);
    St s0{W(1, 1), zl, zr};
    vector<size_t> len;
    W a = s0.a;
    while (a.size() < 3000000) {
        len.push_back(a.size());
        a = step({a, zl, zr});
    }
    printf("gens %zu growth %.5f\n", len.size(), (double)len.back() / len[len.size() - 2]);
    {
        ifstream i(v[4]);
        string l, r;
        while (i >> l >> r) {
            if (l == "frozen") continue;
            W p;
            for (char x : l + r) p += char(x >= 'a' ? x - 'a' + 10 : x - '0');
            vector<Ph> ph;
            if (prove(p, l.size(), 64, ph)) add(p, l.size(), ph);
        }
    }
    int g = census(a, 300000, 1, H, atof(v[6]));
    auto save = [&] {
        ofstream o(v[4]);
        for (auto& x : cuts) o << show(x.p.substr(0, x.off)) << " " << show(x.p.substr(x.off)) << "\n";
        if (FM) o << "frozen " << FM << "\n";
    };
    save();
    {
        map<int, int> pc;
        for (auto& x : cuts) pc[x.ph.size()]++;
        printf("[%5.0f] first census %d cuts; periods", el(), g);
        for (auto& x : pc) printf(" %d:%d", x.first, x.second);
        puts("");
        fflush(stdout);
    }
    unordered_set<int, Hs, Eq> ix;
    auto id = [&](St&& s) {
        st.push_back(move(s));
        int i = st.size() - 1;
        auto q = ix.insert(i);
        if (!q.second) st.pop_back();
        return *q.first;
    };
    id(move(s0));
    vector<vector<pair<int, int>>> ed;
    size_t mx = 0, tot = 0;
    vector<int> bc;
    size_t trig = 3000;
    for (size_t i = 0; i < st.size(); i++) {
        mx = max(mx, st[i].a.size());
        if (i % 20000 == 0 && i) {
            printf("[%5.0f] expanded %zu of %zu, longest %zu, cuts %zu, mean %.0f\n", el(), i, st.size(), mx,
                   cuts.size(), (double)tot / i);
            fflush(stdout);
        }
        if (st.size() > lim) {
            puts("LIMIT");
            save();
            return 1;
        }
        if (st[i].a.size() > 1500) {
            int g = census(st[i].a, 400, i * 7 + 3, H, 5);
            if (!g && st[i].a.size() > trig) {
                printf("[%5.0f]  state %zu: %zu symbols, no new cuts\n", el(), i, st[i].a.size());
                fflush(stdout);
                trig *= 2;
                if (trig > 200000) {
                    ofstream("stuck.txt") << show(st[i].a);
                    puts("STUCK");
                    save();
                    return 1;
                }
            }
        }
        W b = step(st[i]);
        tot += b.size();
        int L = LD.nx[st[i].L], Rr = RD.nx[st[i].Rr];
        findcuts(b, bc);
        map<int, int> m;
        size_t from = 0;
        for (size_t j = 1; j < b.size(); j++)
            if (bc[j] != -1) {
                int d = bc[j];
                m[id({b.substr(from, j - from), L, d == -2 ? FR : cuts[d].Rr})]++;
                from = j;
                L = d == -2 ? FL : cuts[d].L;
            }
        m[id({b.substr(from), L, Rr})]++;
        ed.emplace_back(m.begin(), m.end());
    }
    save();
    printf("[%5.0f] CLOSED %zu states, longest %zu, cuts %zu\n", el(), st.size(), mx, cuts.size());
    {
        size_t u = 0, bad = 0;
        vector<R> r;
        vector<string> ex;
        for (auto& s : st) {
            runs(s.a, r);
            if (s.Rr == FR) {
                u++;
                if (r.back().v == 2 || r.back().k != 1) {
                    bad++;
                    ex.push_back("L " + show(s.a).substr(max<int>(0, (int)s.a.size() - 40)));
                }
            }
            if (s.L == FL) {
                u++;
                if (r[0].v != 2 || r[0].k != 3) {
                    bad++;
                    ex.push_back("R " + show(s.a).substr(0, 40));
                }
            }
        }
        printf("frozen ends %zu violations %zu\n", u, bad);
        for (size_t i = 0; i < ex.size() && i < 5; i++) puts(ex[i].c_str());
    }
    {
        vector<U> n(st.size(), 0), m;
        n[0] = 1;
        bool ok = true;
        size_t t = 0;
        for (; t < len.size() && ok; t++) {
            U s = 0;
            for (size_t i = 0; i < n.size(); i++) s += n[i] * st[i].a.size();
            ok = s == len[t];
            m.assign(n.size(), 0);
            for (size_t i = 0; i < n.size(); i++)
                if (n[i])
                    for (auto& e : ed[i]) m[e.first] += n[i] * e.second;
            n.swap(m);
        }
        printf("lengths through %zu: %s\n", t - 1, ok ? "True" : "FALSE");
    }
    if (c > 8) {
        size_t m = 0;
        for (auto& e : ed) m += e.size();
        FILE* o = fopen(v[8], "w");
        fprintf(o, "%zu %zu\n", st.size(), m);
        for (size_t i = 0; i < ed.size(); i++)
            for (auto& e : ed[i]) fprintf(o, "%zu %d %d\n", i, e.first, e.second);
        for (auto& s : st) fprintf(o, "%zu ", s.a.size());
        fprintf(o, "\n0\n");
        fclose(o);
    }
}
