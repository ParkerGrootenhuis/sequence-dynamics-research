// Search for cuts that close look-and-say with slipped counts (the count is the length of the run S places
// ahead). Writes a list of cuts for slip_verify.cpp, which proves everything afresh; nothing here
// needs to be trusted. (It does check its own frozen cuts, and drops any that fail.)
//
// Usage: ./slip_search S MAX_PERIOD MAX_STATES CUTS WINDOW_RUNS SECONDS
//   slips 1 and 2:  ./slip_search 1 12 400000 cuts.txt 60 15      (under 2 minutes)
//   slip 3:         ./slip_search 3 40 4000000 cuts.txt 60 150    (about 25 minutes, 2 cores)
// If CUTS already exists its ordinary cuts are the starting point. Time limits make runs differ.
//
// What makes it find cuts that ../../nc4/code/ncgen2.py cannot: the count written between the two
// sides of a cut may go to either side at each step; only the right side of the window has to
// recur, because the rule never reads left; and cuts found while the grammar is being built are used
// at once, since every split is exact whichever cuts it uses. Written for this repository.
#include <bits/stdc++.h>
using namespace std;
typedef string W;
typedef uint64_t U;
static int S;
static int HM = 12, WM = 60;
struct Ph {
    array<unsigned char, 8> len;
    unsigned char bit, c;
    bool operator==(const Ph& o) const { return len == o.len && bit == o.bit && c == o.c; }
    bool operator<(const Ph& o) const { return tie(len, bit, c) < tie(o.len, o.bit, o.c); }
};
struct Cert {
    vector<Ph> ph;
};
struct Runs {
    vector<int> st;
    vector<unsigned char> v;
    vector<int> k;
};
static void runs(const W& a, Runs& r) {
    r.st.clear();
    r.v.clear();
    r.k.clear();
    int n = a.size();
    for (int i = 0; i < n;) {
        int j = i;
        while (j < n && a[j] == a[i]) j++;
        r.st.push_back(i);
        r.v.push_back(a[i]);
        r.k.push_back(j - i);
        i = j;
    }
}
static bool cert(const W& pat, int h, vector<Ph>& res, int cap = 6000) {  // boundary after pat[0]
    struct Nd {
        int par;
        Ph p;
    };
    static thread_local vector<Nd> nd;
    nd.clear();
    W a = pat, out;
    vector<pair<int, int>> B = {{1, -1}}, nb;
    Runs r;
    if (pat[0] == pat[1]) return false;
    for (int t = 0; t < h; t++) {
        runs(a, r);
        int n = r.st.size();
        if (n < S + 2) return false;
        out.clear();
        nb.clear();
        size_t b = 0;
        for (int i = 0; i + S <= n - 2; i++) {
            int c = r.k[i + S];
            while (b < B.size() && B[b].first < r.st[i]) b++;
            if (b < B.size() && B[b].first == r.st[i]) {
                Ph p;
                p.len.fill(0);
                for (int j = 0; j < S; j++) p.len[j] = r.k[i + j];
                int o = out.size();
                if (o && out.back() != c) {
                    p.bit = 0;
                    p.c = 0;
                    nd.push_back({B[b].second, p});
                    nb.push_back({o, (int)nd.size() - 1});
                }
                if (c != r.v[i]) {
                    p.bit = 1;
                    p.c = c;
                    nd.push_back({B[b].second, p});
                    nb.push_back({o + 1, (int)nd.size() - 1});
                }
            }
            out.push_back(c);
            out.push_back(r.v[i]);
        }
        if (nb.empty()) return false;
        for (size_t i = a.size() * 0, f = out.find(pat); f != W::npos; f = out.find(pat, f + 1)) {
            auto it = lower_bound(nb.begin(), nb.end(), make_pair((int)f + 1, -1));
            if (it != nb.end() && it->first == (int)f + 1) {
                res.clear();
                for (int x = it->second; x >= 0; x = nd[x].par) res.push_back(nd[x].p);
                reverse(res.begin(), res.end());
                return true;
            }
        }
        int lo = max(0, nb[0].first - 1);
        a = out.substr(lo, cap);
        B.clear();
        for (auto& x : nb)
            if (x.first - lo < (int)a.size() - 1) B.push_back({x.first - lo, x.second});
        if (B.empty()) return false;
    }
    return false;
}
// library trie
struct Tr {
    array<int, 16> n;
    int id;
    Tr() {
        n.fill(0);
        id = -1;
    }
};
static vector<Tr> tr(1);
struct Lib {
    W p;
    vector<Ph> ph;
    bool sc;
    int ord = 0;
    unsigned char lv = 0;
    vector<pair<int, int>> rr;
};
static int nsc = 0;
static set<W> banned;
static map<int, int> scR, scL;
static vector<Lib> lib;
static void addlib(const W& p, const vector<Ph>& ph, bool sc = false) {
    int x = 0;
    for (char c : p) {
        if (!tr[x].n[(int)c]) {
            tr[x].n[(int)c] = tr.size();
            tr.emplace_back();
        }
        x = tr[x].n[(int)c];
    }
    if (tr[x].id < 0) {
        tr[x].id = lib.size();
        lib.push_back({p, ph, sc});
    }
}
static int match(const W& a, int j) {  // best certificate for the boundary before position j
    int x = 0, best = -1;
    for (size_t i = j - 1; i < a.size(); i++) {
        x = tr[x].n[(int)a[i]];
        if (!x) break;
        int d = tr[x].id;
        if (d >= 0 && (best < 0 || make_tuple(lib[d].sc, lib[d].ph.size(), d) <
                                       make_tuple(lib[best].sc, lib[best].ph.size(), best)))
            best = d;
    }
    return best;
}
// drivers: interned cyclic sequences
static map<vector<Ph>, int> rid;
static vector<vector<Ph>> rs;
static vector<int> rn;
static map<vector<unsigned char>, int> lid;
static vector<vector<unsigned char>> ls;
static vector<int> ln;
template <class T>
static int intern(map<vector<T>, int>& m, vector<vector<T>>& s, vector<int>& nx, vector<T> p,
                  bool reduce = true) {
    if (reduce)
        for (size_t d = 1; d <= p.size(); d++)
            if (p.size() % d == 0) {
                bool ok = true;
                for (size_t i = d; i < p.size(); i++)
                    if (!(p[i] == p[i - d])) {
                        ok = false;
                        break;
                    }
                if (ok) {
                    p.resize(d);
                    break;
                }
            }
    auto it = m.find(p);
    if (it != m.end()) return it->second;
    int first = s.size();
    size_t n = p.size();
    vector<int> id;
    auto q = p;
    for (size_t i = 0; i < n; i++) {
        auto it2 = m.find(q);
        int x;
        if (it2 == m.end()) {
            x = s.size();
            m[q] = x;
            s.push_back(q);
            nx.push_back(-1);
        } else
            x = it2->second;
        id.push_back(x);
        rotate(q.begin(), q.begin() + 1, q.end());
    }
    for (size_t i = 0; i < n; i++) nx[id[i]] = id[(i + 1) % n];
    (void)first;
    return id[0];
}
struct St {
    W a;
    int L, R;
    bool operator==(const St& o) const { return L == o.L && R == o.R && a == o.a; }
};
struct Hs {
    size_t operator()(const St& s) const {
        return hash<W>()(s.a) * 1000003u ^ (U)s.L * 7919u ^ (U)s.R * 104729u;
    }
};
static void step(const St& s, W& o) {
    static Runs r;
    runs(s.a, r);
    int m = r.st.size();
    const Ph& p = rs[s.R][0];
    unsigned char lb = ls[s.L][0];
    o.clear();
    for (int i = 0; i < m; i++) {
        int q = i + S;
        int k = q < m ? r.k[q] : p.len[q - m];
        if (i || !lb) o.push_back(k);
        o.push_back(r.v[i]);
    }
    if (p.bit) o.push_back(p.c);
}
static void split(const W& b, int L, int R, vector<St>& out) {
    out.clear();
    int s = 0;
    for (size_t j = 1; j < b.size(); j++)
        if (b[j] != b[j - 1]) {
            int d = match(b, j);
            if (d < 0) continue;
            const Lib& l = lib[d];
            static map<int, pair<int, int>> memo;
            auto it = memo.find(d);
            if (it == memo.end()) {
                vector<unsigned char> bt;
                for (auto& x : l.ph) bt.push_back(x.bit);
                auto ph = l.ph;
                if (l.sc) {
                    ph.push_back(ph[0]);
                    bt.push_back(bt[0]);
                    for (int z = 0; z < l.ord; z++) {
                        ph.push_back(ph[0]);
                        bt.push_back(bt[0]);
                    }
                }
                it =
                    memo.emplace(d, make_pair(intern(lid, ls, ln, bt, !l.sc), intern(rid, rs, rn, ph, !l.sc)))
                        .first;
                if (l.sc) {
                    scL[it->second.first] = d;
                    scR[it->second.second] = d;
                }
            }
            out.push_back({b.substr(s, j - s), L, it->second.second});
            s = j;
            L = it->second.first;
        }
    out.push_back({b.substr(s), L, R});
}
static void ban(int d) {
    int x = 0;
    for (char c : lib[d].p) x = tr[x].n[(int)c];
    tr[x].id = -1;
    banned.insert(lib[d].p);
}
static unordered_set<U> failed;
static int census(const W& a, int samples, U seed, int maxP, double budget) {
    Runs r;
    runs(a, r);
    int n = r.st.size();
    if (n < 20) return 0;
    mt19937_64 g(seed);
    vector<int> ix(n - 1);
    iota(ix.begin(), ix.end(), 1);
    shuffle(ix.begin(), ix.end(), g);
    if ((int)ix.size() > samples) ix.resize(samples);
    int got = 0;
    auto t0 = chrono::steady_clock::now();
    vector<int> ws;
    for (int w : {S + 5, S + 10, S + 17, S + 27, 45, 60})
        if (w <= WM) ws.push_back(w);
    const int BL = 64;
    for (size_t b = 0; b < ix.size(); b += BL) {
        if (chrono::duration<double>(chrono::steady_clock::now() - t0).count() > budget) break;
        vector<pair<W, vector<Ph>>> f(BL);
        vector<U> fk(BL, 0);
#pragma omp parallel for schedule(dynamic, 1)
        for (int q = 0; q < BL; q++) {
            if (b + q >= ix.size()) continue;
            int i = ix[b + q];
            if (match(a, r.st[i]) >= 0) continue;
            {
                int e = i + WM < n ? r.st[i + WM] : a.size();
                fk[q] = hash<string_view>()(string_view(a).substr(r.st[i] - 1, e - r.st[i] + 1)) | 1;
                if (failed.count(fk[q])) continue;
            }
            for (int w : ws) {
                int e = i + w < n ? r.st[i + w] : a.size();
                W p = a.substr(r.st[i] - 1, e - r.st[i] + 1);
                vector<Ph> ph;
                if (!cert(p, maxP, ph)) continue;
                for (int st = p.size() / 2; st;) {
                    if ((int)p.size() - st >= 2) {
                        vector<Ph> p2;
                        if (cert(p.substr(0, p.size() - st), maxP, p2)) {
                            p.resize(p.size() - st);
                            ph = p2;
                            continue;
                        }
                    }
                    st /= 2;
                }
                f[q] = {p, ph};
                break;
            }
        }
        for (int q = 0; q < BL; q++)
            if (f[q].second.empty() && fk[q]) failed.insert(fk[q]);
        for (auto& x : f)
            if (x.second.size()) {
                size_t z = lib.size();
                addlib(x.first, x.second);
                got += lib.size() > z;
            }
    }
    return got;
}
// Frozen regions: find the longest run-periodic stretch of a stuck word; if the rule maps the block to
// itself up to a shift, add a self-consistent cut at each boundary with an image at the same phase.
static int frozen(const W& a) {
    Runs r;
    runs(a, r);
    int n = r.st.size(), bp = 0, bs = 0, bl = 0;
    for (int p = 1; p <= 200; p++)
        for (int i = 0, j = 0; i + p < n; i = j + 1) {
            j = i;
            while (j + p < n && r.v[j] == r.v[j + p] && r.k[j] == r.k[j + p]) j++;
            if (j - i > bl + 2 * p) {
                bl = j - i;
                bp = p;
                bs = i;
            }
        }
    if (!bp) {
        puts("   no periodic stretch");
        return 0;
    }
    vector<pair<int, int>> B;
    for (int i = 0; i < bp; i++) B.push_back({r.v[bs + 1 + i], r.k[bs + 1 + i]});
    printf("   periodic stretch: %d of %d runs, block", bl + bp, n);
    for (auto& x : B) printf(" %d^%d", x.first, x.second);
    vector<int> off(bp + 1, 0);
    W w;
    for (int i = 0; i < bp; i++) {
        off[i + 1] = off[i] + B[i].second;
        w += W(B[i].second, (char)B[i].first);
    }
    int q = off[bp];
    W o;
    for (int i = 0; i < bp; i++) {
        o += (char)(B[(i + S) % bp].second);
        o += (char)B[i].first;
    }
    if ((int)o.size() != q) {
        puts(" (not a fixed point: length changes)");
        return 0;
    }
    int added = 0;
    vector<int> shifts;
    for (int sh = 0; sh < q; sh++) {
        bool ok = true;
        for (int i = 0; i < q && ok; i++) ok = o[i] == w[(i + sh) % q];
        if (ok) shifts.push_back(sh);
    }
    if (shifts.empty()) {
        puts(" (not mapped to itself)");
        return 0;
    }
    printf(" ; fixed up to shift; permanent boundaries before runs");
    for (int j = 0; j < bp; j++) {
        int c = B[(j + S) % bp].second;
        for (int bit = 0; bit < 2; bit++) {
            int pos = 2 * j + bit;
            bool ok = false;
            for (int sh : shifts)
                if ((pos + sh) % q == off[j] % q) ok = true;
            W d = o + o + o;
            if (d[q + pos - 1] == d[q + pos]) ok = false;
            if (!ok) continue;
            Ph p;
            p.len.fill(0);
            for (int z = 0; z < S; z++) p.len[z] = B[(j + z) % bp].second;
            p.bit = bit;
            p.c = bit ? c : 0;
            W pt(1, (char)B[(j + bp - 1) % bp].first);
            for (int z = 0; z < max(2 * bp, S + 3); z++)
                pt += W(B[(j + z) % bp].second, (char)B[(j + z) % bp].first);
            if (banned.count(pt) || added) continue;
            size_t z0 = lib.size();
            addlib(pt, {p}, true);
            if (lib.size() > z0) {
                Lib& l = lib.back();
                l.ord = nsc++;
                l.lv = pt[0];
                for (int z = 0; z <= S; z++) l.rr.push_back(B[(j + z) % bp]);
                added++;
                printf(" %d(bit %d)", j, bit);
            }
            break;
        }
    }
    puts("");
    fflush(stdout);
    return added;
}
// Searches along the padded line from 0100201. Any source of typical words would do: cuts are local.
static W seedw() { return W({0, 1, 0, 0, 2, 0, 1}); }
int main(int c, char** v) {
    if (c < 7) {
        puts("usage: slip_search S MAX_PERIOD MAX_STATES CUTS WINDOW_RUNS SECONDS");
        return 2;
    }
    S = atoi(v[1]);
    HM = atoi(v[2]);
    size_t lim = atol(v[3]);
    WM = atoi(v[5]);
    auto T0 = chrono::steady_clock::now();
    auto el = [&] { return chrono::duration<double>(chrono::steady_clock::now() - T0).count(); };
    Ph z;
    z.len.fill(0);
    z.bit = 0;
    z.c = 0;
    vector<unsigned char> z1{0};
    W a = seedw();
    vector<size_t> lens;
    auto line = [&](const W& x) {
        St s{x, 0, 0};
        W o;
        step(s, o);
        return o;
    };
    intern(lid, ls, ln, z1);
    intern(rid, rs, rn, vector<Ph>{z});
    vector<W> hist;
    while (a.size() < 3000000) {
        lens.push_back(a.size());
        a = line(a);
    }
    {
        ifstream f(v[4]);
        string q;
        while (f >> q) {
            if (q == "frozen") {
                f >> q >> q;
                continue;
            }
            W p;
            for (char x : q) p += char(x - '0');
            vector<Ph> ph;
            if (cert(p, 64, ph)) addlib(p, ph);
        }
    }
    int g = census(a, 200000, 1, HM, atof(v[6]));
    auto save = [&] {
        ofstream f(v[4]);
        for (auto& l : lib) {
            if (l.sc) {
                if (banned.count(l.p)) continue;
                f << "frozen " << (int)l.ph[0].bit << " ";
            }
            for (char x : l.p) f << char('0' + x);
            f << "\n";
        }
    };
    save();
    printf("[%5.0f] S=%d first census: %d certificates\n", el(), S, g);
    fflush(stdout);
    for (int round = 0; round < 60; round++) {
        unordered_map<St, int, Hs> id;
        deque<St> st;
        vector<vector<pair<int, int>>> ed;
        auto get = [&](const St& s) {
            auto it = id.find(s);
            if (it != id.end()) return it->second;
            int x = st.size();
            id.emplace(s, x);
            st.push_back(s);
            return x;
        };
        get({seedw(), 0, 0});
        W o;
        vector<St> ch;
        bool restart = false, open = false;
        size_t mx = 0;
        U tot = 0;
        vector<char> tried;
        size_t trig = 5000;
        for (size_t i = 0; i < st.size(); i++) {
            if (st.size() > lim) {
                open = true;
                break;
            }
            St s = st[i];
            mx = max(mx, s.a.size());
            // every split is an exact decomposition whatever certificates it uses, so the library may grow as
            // we go
            if (i % 20000 == 0 && i) {
                printf("[%5.0f]   expanded %zu of %zu states, longest %zu, library %zu, mean word %.0f\n",
                       el(), i, st.size(), mx, lib.size(), (double)tot / i);
                fflush(stdout);
            }
            if (s.a.size() > 2000) {
                int g = census(s.a, 300, i * 7 + 3, HM, 4);
                if (!g && s.a.size() > trig) {
                    printf("[%5.0f]   state %zu: %zu symbols, no new cuts\n", el(), i, s.a.size());
                    g = frozen(s.a);
                    if (g) {
                        restart = true;
                        break;
                    }
                    trig = s.a.size() * 2;
                    if (trig > 200000) {
                        open = true;
                        ofstream("stuck.txt") << [&] {
                            string q;
                            for (char x : s.a) q += char('0' + x);
                            return q;
                        }();
                        break;
                    }
                }
            }
            step(s, o);
            tot += o.size();
            split(o, ln[s.L], rn[s.R], ch);
            map<int, int> m;
            for (auto& x : ch) m[get(x)]++;
            ed.emplace_back(m.begin(), m.end());
        }
        save();
        if (restart) continue;
        printf("[%5.0f] round %d: %zu states, %s, longest word %zu, library %zu\n", el(), round, st.size(),
               open ? "OPEN" : "CLOSED", mx, lib.size());
        fflush(stdout);
        if (open) return 1;
        {
            size_t used = 0, bad = 0, one = 0, both = 0;
            set<int> badk;
            Runs r;
            for (auto& s : st) {
                size_t bb = bad;
                runs(s.a, r);
                auto a = scR.find(s.R), b = scL.find(s.L);
                bool A = a != scR.end(), C = b != scL.end();
                one += A != C;
                both += A && C;
                if (A) {
                    used++;
                    bad += r.v.back() != lib[a->second].lv;
                    if (bad > bb) badk.insert(a->second);
                    bb = bad;
                }
                if (C) {
                    used++;
                    auto& e = lib[b->second].rr;
                    bool ok = r.v.size() >= e.size();
                    for (size_t i = 0; ok && i < e.size(); i++)
                        ok = r.v[i] == e[i].first && r.k[i] == e[i].second;
                    bad += !ok;
                    if (!ok) badk.insert(b->second);
                }
            }
            printf(
                "self-consistent cuts: %d kinds; states with one beside %zu, on both sides %zu; ends checked "
                "%zu, violations %zu\n",
                nsc, one, both, used, bad);
            if (bad) {
                for (int d : badk) ban(d);
                printf("   REJECTED: dropped %zu kinds, rebuilding\n", badk.size());
                continue;
            }
        }
        // check against the real sequence
        {
            vector<U> cn(st.size(), 0), d;
            cn[0] = 1;
            bool ok = true;
            for (size_t t = 0; t < lens.size(); t++) {
                U L = 0;
                for (size_t i = 0; i < st.size(); i++) L += cn[i] * st[i].a.size();
                if (L != lens[t]) {
                    ok = false;
                    break;
                }
                d.assign(st.size(), 0);
                for (size_t i = 0; i < st.size(); i++)
                    if (cn[i])
                        for (auto& e : ed[i]) d[e.first] += cn[i] * e.second;
                cn.swap(d);
            }
            printf("lengths agree with the real sequence through generation %zu: %s\n", lens.size() - 1,
                   ok ? "True" : "FALSE");
        }
        return 0;
    }
}
