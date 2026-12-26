// Surviving loops of base 10 for larger slips, modulo 2^31 - 1.   See SURVIVING_LOOPS.md.
//
// g++ -O3 -march=native -fopenmp -std=c++20 -o big surviving_loops_big.cpp
// ./big S START R COLUMNS
//
// Lists all stretches of R runs, shrinks each chain of the graph to one arc, and then finds
//   1. the shortest recurrence that a random loop follows under the rule.  It is found from twice as many numbers as there
//      are loops, so it is the true one.  Without factors x, its order is a lower bound for the number of survivors.
//   2. the rank of what comes from COLUMNS random loops in 120 steps.  This is a probabilistic estimate from above, not a
//      certified bound: unlucky random numbers can hide survivors.  Loops that die later than that are still in it.
//      COLUMNS = 0 leaves this out.
// Times go to stderr.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <deque>
#include <map>
#include <string>
#include <string_view>
#include <unordered_map>
#include <vector>
using namespace std;
typedef uint64_t u64;
typedef uint32_t u32;
const u64 P = 2147483647;
int S, R;

u64 power(u64 a, u64 e) {
    u64 r = 1;
    for (; e; e >>= 1, a = a * a % P)
        if (e & 1) r = r * a % P;
    return r;
}
u64 draw(u64& x) { x ^= x << 13; x ^= x >> 7; x ^= x << 17; return x % P; }

// A run is one byte: digit * 16 + length.  A row of runs is a string.
int digit(char c) { return (unsigned char)c >> 4; }
int length(char c) { return c & 15; }

string runs(const string& t) {  // of a circular text of digits
    size_t n = t.size(), i = 0;
    while (t[i] == t[(i + n - 1) % n]) i++;
    string out;
    for (size_t j = 0, k; j < n; j = k) {
        for (k = j; k < n && t[(i + k) % n] == t[(i + j) % n];) k++;
        out += char(t[(i + j) % n] * 16 + (k - j));
    }
    return out;
}
string step(const string& w) {
    string t;
    int n = w.size();
    for (int j = 0; j < n; j++) t += char(length(w[j])), t += char(digit(w[((j - S) % n + n) % n]));
    return runs(t);
}

vector<u64> cyclotomic(int n) {  // coefficients modulo P, the constant one first
    static map<int, vector<u64>> known;
    if (known.count(n)) return known[n];
    vector<u64> a(n + 1);
    a[0] = P - 1, a[n] = 1;
    for (int d = 1; d < n; d++)
        if (n % d == 0) {
            vector<u64> b = cyclotomic(d), q(a.size() - b.size() + 1);
            for (size_t i = q.size(); i--;) {
                q[i] = a[i + b.size() - 1];
                for (size_t j = 0; j < b.size(); j++) a[i + j] = (a[i + j] + (P - q[i]) * b[j]) % P;
            }
            a = q;
        }
    return known[n] = a;
}

vector<u64> shortest_recurrence(const vector<u64>& s) {  // Berlekamp-Massey; the polynomial, constant coefficient first
    vector<u64> C{1}, B{1};
    size_t L = 0, m = 1;
    u64 b = 1;
    for (size_t n = 0; n < s.size(); n++) {
        unsigned __int128 sum = 0;
        for (size_t i = 0; i < C.size() && i <= n; i++) sum += C[i] * s[n - i];
        u64 d = sum % P;
        if (!d) { m++; continue; }
        u64 f = (P - d * power(b, P - 2) % P) % P;
        vector<u64> old = C;
        if (C.size() < B.size() + m) C.resize(B.size() + m);
        for (size_t i = 0; i < B.size(); i++) C[i + m] = (C[i + m] + f * B[i]) % P;
        if (2 * L <= n) L = n + 1 - L, B = old, b = d, m = 1;
        else m++;
    }
    C.resize(L + 1);
    reverse(C.begin(), C.end());
    return C;
}

int main(int argc, char** argv) {
    if (argc < 5) return puts("usage: big S START R COLUMNS"), 2;
    S = atoi(argv[1]), R = atoi(argv[3]);
    int K = atoi(argv[4]);
    auto begin = chrono::steady_clock::now();
    auto clock = [&](const char* what) {
        fflush(stdout);
        fprintf(stderr, "[%.0f s] %s\n", chrono::duration<double>(chrono::steady_clock::now() - begin).count(), what);
    };

    // ---- the complete list of stretches
    string w = argv[2];
    for (char& x : w) x -= '0';
    w = runs(w);
    while (w.size() < 30000) w = step(w);
    deque<string> list;  // a deque does not move its strings
    unordered_map<string_view, u32> number;
    auto num = [&](const string& e) {
        auto z = number.find(e);
        if (z != number.end()) return z->second;
        list.push_back(e);
        u32 n = list.size() - 1;
        number.emplace(string_view(list.back()), n);
        return n;
    };
    string round = w + w.substr(0, R);
    for (size_t i = 0; i < w.size(); i++) num(round.substr(i, R));
    size_t first = list.size();
    vector<u32> at{0}, image;  // the images of stretch e are image[at[e]], ..., image[at[e + 1] - 1]
    for (size_t q = 0; q < list.size(); q++) {
        const string& e = list[q];
        string t, made;  // the text "count j, digit j - S"; what begins in its first pair comes from run 0
        for (int j = S + 1; j < R; j++) t += char(length(e[j])), t += char(digit(e[j - S]));
        vector<int> start;
        int own = 0;
        for (size_t a = 0; a < t.size(); a++)
            if (t[a] != (a ? t[a - 1] : char(digit(e[0])))) start.push_back(a), own += a < 2;
        if ((int)start.size() - 1 < own + R) return puts("the stretches do not decide enough"), 1;  // condition (G)
        for (size_t a = 0; a + 1 < start.size(); a++) made += char(t[start[a]] * 16 + (start[a + 1] - start[a]));
        for (int a = 0; a < own; a++) image.push_back(num(made.substr(a, R)));
        at.push_back(image.size());
    }
    size_t E = list.size();

    // ---- test: the counts of three real steps
    bool right = true;
    vector<u64> count(E), next;
    for (size_t i = 0; i < w.size(); i++) count[number.at(string_view(round).substr(i, R))]++;
    string real = w;
    for (int s = 0; s < 3; s++) {
        next.assign(E, 0);
        for (size_t e = 0; e < E; e++)
            for (u32 a = at[e]; a < at[e + 1]; a++) next[image[a]] += count[e];
        real = step(real);
        round = real + real.substr(0, R);
        count.assign(E, 0);
        for (size_t i = 0; i < real.size(); i++) {
            auto f = number.find(string_view(round).substr(i, R));
            if (f == number.end()) right = false;
            else count[f->second]++;
        }
        right &= count == next;
    }
    printf("decimal S=%d from %s: %zu stretches of %d runs, three real steps %s\n", S, argv[2], E, R, right ? "right" : "WRONG");
    clock("list");

    // ---- the graph, with chains shrunk to arcs
    unordered_map<string_view, u32> corner;
    vector<u32> tail(E), head(E);
    for (size_t e = 0; e < E; e++) {
        string_view s(list[e]);
        tail[e] = corner.emplace(s.substr(0, R - 1), (u32)corner.size()).first->second;
        head[e] = corner.emplace(s.substr(1), (u32)corner.size()).first->second;
    }
    size_t C = corner.size();
    vector<u32> in(C), out(C), after(C), arc(E, ~0u), sample, from, to, name(C, ~0u);
    for (size_t e = 0; e < E; e++) in[head[e]]++, out[tail[e]]++, after[tail[e]] = e;
    auto branches = [&](u32 c) { return in[c] != 1 || out[c] != 1; };
    u32 V = 0;
    auto rename = [&](u32 c) { return name[c] == ~0u ? name[c] = V++ : name[c]; };
    for (size_t e = 0; e < E; e++)
        if (branches(tail[e])) {
            u32 f = e;
            arc[f] = sample.size();
            while (!branches(head[f])) f = after[head[f]], arc[f] = sample.size();
            from.push_back(rename(tail[e])), to.push_back(rename(head[f])), sample.push_back(e);
        }
    if (find(arc.begin(), arc.end(), ~0u) != arc.end()) return puts("a part of the graph is a ring"), 1;
    size_t Q = sample.size();
    // the new number on an arc is the sum of the old numbers on origin[begins[a]], ...
    vector<u32> wanted(E, ~0u), begins{0}, origin;
    for (size_t a = 0; a < Q; a++) wanted[sample[a]] = a;
    vector<vector<u32>> source(Q);
    for (size_t e = 0; e < E; e++)
        for (u32 a = at[e]; a < at[e + 1]; a++)
            if (wanted[image[a]] != ~0u) source[wanted[image[a]]].push_back(arc[e]);
    for (auto& z : source) origin.insert(origin.end(), z.begin(), z.end()), begins.push_back(origin.size());

    // ---- random loops: random numbers on the arcs outside a spanning tree decide the others
    vector<vector<pair<u32, bool>>> near(V);
    for (size_t a = 0; a < Q; a++) near[from[a]].push_back({a, true}), near[to[a]].push_back({a, false});
    vector<char> seen(V), tree(Q);
    struct Branch { u32 corner, arc; bool inward; };
    vector<Branch> order;
    int parts = 0;
    for (u32 r = 0; r < V; r++) {
        if (seen[r]) continue;
        parts++, seen[r] = 1;
        vector<u32> queue{r};
        for (size_t i = 0; i < queue.size(); i++)
            for (auto [a, forward] : near[queue[i]]) {
                u32 c = forward ? to[a] : from[a];
                if (!seen[c]) seen[c] = tree[a] = 1, order.push_back({c, a, forward}), queue.push_back(c);
            }
    }
    size_t D = Q - V + parts;
    auto loop = [&](u64 seed) {
        u64 s = seed * 0x9E3779B97F4A7C15ull | 1;
        for (int i = 0; i < 20; i++) draw(s);
        vector<u32> z(Q);
        vector<u64> excess(V);
        for (size_t a = 0; a < Q; a++)
            if (!tree[a]) z[a] = draw(s), excess[to[a]] += z[a], excess[from[a]] += P - z[a];
        for (size_t i = order.size(); i--;) {
            auto [c, a, inward] = order[i];
            u64 e = excess[c] % P;
            z[a] = inward ? (P - e) % P : e;
            excess[inward ? from[a] : to[a]] += e;
        }
        return z;
    };
    auto closed = [&](const vector<u32>& z) {
        vector<u64> excess(V);
        for (size_t a = 0; a < Q; a++) excess[to[a]] += z[a], excess[from[a]] += P - z[a];
        return all_of(excess.begin(), excess.end(), [](u64 e) { return e % P == 0; });
    };
    auto apply = [&](const vector<u32>& z, vector<u32>& y, size_t lo, size_t hi) {
        for (size_t a = lo; a < hi; a++) {
            u64 sum = 0;
            for (u32 i = begins[a]; i < begins[a + 1]; i++) sum += z[origin[i]];
            y[a] = sum % P;
        }
    };
    vector<u32> z = loop(1), y(Q);
    bool good = closed(z);
    apply(z, y, 0, Q);
    printf("  %d part, %zu loops, shrunk to %zu arcs, loops go to loops: %s\n", parts, D, Q, good && closed(y) ? "yes" : "NO");
    clock("graph");

    // ---- 1. the shortest recurrence
    const int skip = 300, terms = 2 * D;
    vector<u64> sequence;
    vector<u32> u(Q);
    u64 s = 99991;
    for (auto& q : u) q = draw(s);
#pragma omp parallel num_threads(4)
    for (int t = 0; t < skip + terms; t++) {
#pragma omp single
        if (t >= skip) {
            u64 r = 0;
            for (size_t a = 0; a < Q; a++) r += (u64)u[a] * z[a] % P;
            sequence.push_back(r % P);
        }
#pragma omp for schedule(static)
        for (size_t block = 0; block < 64; block++) apply(z, y, Q * block / 64, Q * (block + 1) / 64);
#pragma omp single
        swap(z, y);
    }
    vector<u64> p = shortest_recurrence(sequence);
    size_t zeros = 0;
    while (!p[zeros]) zeros++;
    p.erase(p.begin(), p.begin() + zeros);
    size_t whole = p.size() - 1;
    printf("  shortest recurrence of a random loop, from %d numbers: order %zu, so at least %zu survive\n  it has roots of unity of order {", terms, whole, whole);
    for (int n = 1; n < 400; n++)
        for (vector<u64> f = cyclotomic(n); f.size() <= p.size();) {
            vector<u64> rest = p, q(p.size() - f.size() + 1);
            for (size_t i = q.size(); i--;) {
                q[i] = rest[i + f.size() - 1];
                for (size_t j = 0; j < f.size(); j++) rest[i + j] = (rest[i + j] + (P - q[i]) * f[j]) % P;
            }
            if (any_of(rest.begin(), rest.end(), [](u64 x) { return x != 0; })) break;
            p = q;
            printf(" %d", n);
        }
    printf(" }, rest %zu\n", p.size() - 1);
    clock("recurrence");

    // ---- do the late words have one pattern?  (as in surviving_loops.py)
    vector<char> late(E), now(E), then(E);
    fill(late.begin(), late.begin() + first, 1);
    auto spread = [&](vector<char>& X) {
        fill(then.begin(), then.end(), 0);
        for (size_t e = 0; e < E; e++)
            if (X[e])
                for (u32 a = at[e]; a < at[e + 1]; a++) then[image[a]] = 1;
        bool same = X == then;
        X.swap(then);
        return same;
    };
    int limit = 400;
    while (limit && !spread(late)) limit--;
    string answer = "not shown";
    for (size_t trial = 0, a = 0; limit && trial < 25 && answer == "not shown"; trial++, a = E * trial / 25) {
        while (a < E && !late[a]) a++;
        if (a == E) break;
        auto covers = [&] { for (size_t e = 0; e < E; e++) if (late[e] && !now[e]) return false; return true; };
        int m = 0;
        fill(now.begin(), now.end(), 0), now[a] = 1;
        for (; m < 200 && !covers(); m++) spread(now);
        if (!covers()) continue;
        fill(now.begin(), now.end(), 0), now[a] = 1;
        for (int n = 1; n <= 200; n++) {  // now = the stretches from which a comes in exactly n steps
            for (size_t e = 0; e < E; e++) {
                then[e] = 0;
                for (u32 i = at[e]; i < at[e + 1]; i++) then[e] |= now[image[i]];
            }
            now.swap(then);
            if (n % 20) continue;
            // the late stretches without a: take away corners that nothing enters until none is left
            vector<u32> enter(C), free;
            vector<vector<u32>> leave(C);
            size_t left = 0;
            for (size_t e = 0; e < E; e++)
                if (late[e] && !now[e]) enter[head[e]]++, leave[tail[e]].push_back(head[e]), left++;
            for (u32 c = 0; c < C; c++) if (!enter[c]) free.push_back(c);
            while (!free.empty()) {
                u32 c = free.back();
                free.pop_back();
                for (u32 d : leave[c]) {
                    left--;
                    if (!--enter[d]) free.push_back(d);
                }
            }
            if (!left) { answer = "yes (" + to_string(n) + " + " + to_string(m) + " steps)"; break; }
        }
    }
    printf("  one pattern: %s\n", answer.c_str());
    clock("pattern");
    if (!K) return 0;

    // ---- 2. the rank of what is left after 120 steps, seen through K random sums
    vector<vector<u32>> G(K, vector<u32>(K));
#pragma omp parallel for schedule(dynamic)
    for (int k = 0; k < K; k += 16) {
        int kk = min(16, K - k);
        vector<u32> z(Q * 16), y(Q * 16);
        for (int j = 0; j < kk; j++) {
            vector<u32> one = loop(1000 + k + j);
            for (size_t a = 0; a < Q; a++) z[a * 16 + j] = one[a];
        }
        for (int t = 0; t < 120; t++) {
            for (size_t a = 0; a < Q; a++) {
                u64 sum[16] = {};
                for (u32 i = begins[a]; i < begins[a + 1]; i++)
                    for (int j = 0; j < 16; j++) sum[j] += z[(size_t)origin[i] * 16 + j];
                for (int j = 0; j < 16; j++) y[a * 16 + j] = sum[j] % P;
            }
            swap(z, y);
        }
        vector<u64> sums((size_t)K * 16);
        u64 s = 424242;  // the same sums for every loop: each arc goes into four of them
        for (size_t a = 0; a < Q; a++)
            for (int h = 0; h < 4; h++) {
                size_t b = draw(s) % K;
                u64 f = draw(s);
                for (int j = 0; j < 16; j++) sums[b * 16 + j] = (sums[b * 16 + j] + f * z[a * 16 + j]) % P;
            }
        for (int j = 0; j < kk; j++)
            for (int b = 0; b < K; b++) G[k + j][b] = sums[(size_t)b * 16 + j];
    }
    int rank = 0;
    for (int c = 0; c < K && rank < K; c++) {
        int q = rank;
        while (q < K && !G[q][c]) q++;
        if (q == K) continue;
        swap(G[q], G[rank]);
        u64 inverse = power(G[rank][c], P - 2);
        const u32* g = G[rank].data();
        for (int j = c; j < K; j++) G[rank][j] = G[rank][j] * inverse % P;
#pragma omp parallel for schedule(static)
        for (int i = rank + 1; i < K; i++) {
            u64 f = P - G[i][c];
            if (f == P) continue;
            u32* h = G[i].data();
            for (int j = c; j < K; j++) {
                u64 t = h[j] + f * g[j];
                t = (t & P) + (t >> 31), t = (t & P) + (t >> 31);
                h[j] = t >= P ? t - P : t;
            }
        }
        rank++;
    }
    printf("  rank after 120 steps: %d, of %d random loops\n", rank, K);
    clock("rank");
}
