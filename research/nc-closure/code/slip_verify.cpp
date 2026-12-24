// Verify a closed grammar for look-and-say with slipped counts, from a list of cuts.
//
// Rule (slip S): replace each run v^k by the pair (c, v), where c is 1 + the length of the run S
// places ahead (0 past the end of the word). Seed 1211312 unless CUTS says otherwise.
//
// Usage: ./slip_verify S CUTS [GRAPH_OUT] [--circles FILE]
//
// CUTS holds one pattern per line (digits). A pattern asserts that whenever it occurs in a word, the
// word can be cut after the pattern's first symbol and the two sides evolve separately for ever.
// Nothing in the file is trusted. Two optional lines come first:
//
//   seed DIGITS           start from this word instead of 1211312.
//   listed                where several cuts apply at one place, use the one listed first. Otherwise
//                         ordinary cuts come first, then short periods. Any choice is valid; it only
//                         changes how many states there are.
//
// Every other line is either
//
//   PATTERN               an ordinary cut. Proved here by following the pattern. The count written
//                         between the two sides goes to the left or to the right side, whichever
//                         keeps the sides' touching symbols different. If the pattern recurs around
//                         a descendant of the cut, the cut is permanent, with periodic choices.
//   frozen BIT PATTERN    a self-consistent cut, for a region the rule maps to itself. It ASSUMES
//                         that the run left of the cut keeps its value and the S+1 runs right of it
//                         keep their values and lengths (as in PATTERN); the count always goes to
//                         the left (BIT 1) or right (BIT 0) side. After the grammar is built, every
//                         state beside such a cut must satisfy the assumption. By induction on time
//                         it then holds for ever. If any state fails, verification fails.
//
// A state is (word, left driver, right driver). The rule reads only to the right, so the right
// driver of a piece gives, for each step, the lengths of the S runs beyond its right end and the
// count it receives there, if any; the left driver says only whether the piece's first count is
// given away.
//
// With --circles, FILE holds one circular word per line. Each is followed until it repeats (it is then
// a loop and never grows) or contains an ordinary cut. A cut depends only on the symbols near it, so
// the circle can be opened there without changing anything, and becomes a state like any other. The
// program then checks that exactly one component of the grammar grows, that the seed and every opened
// circle lead to it, and that each circle's lengths equal the real ones up to 20,000 symbols.
//
// Exit status 0 means: every cut is justified, the set of states reachable from the seed
// is finite and complete, and the grammar's lengths equal the real sequence's as far as checked.
// Written for this repository, independently of slip_search.cpp, which finds the cuts.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <deque>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <set>
#include <unordered_set>
#include <vector>
using namespace std;

static int S;
static const int MAX_PERIOD = 64, MAX_WINDOW = 8000;
static const size_t MAX_WORD = 100000, MAX_STATES = 6000000;

struct Run { int start, value, length; };
static void get_runs(const string& a, vector<Run>& r) {
    r.clear();
    for (int i = 0, n = a.size(); i < n; i++) {
        if (i == 0 || a[i] != a[i - 1]) r.push_back({i, a[i], 0});
        r.back().length++;
    }
}

// what crosses a cut in one step
struct Info {
    array<int8_t, 6> ahead{};   // lengths of the S runs right of the cut
    int8_t to_left = 0;         // does the count between the sides go to the left side?
    int8_t count = 0;           // that count, if so
    bool operator==(const Info& o) const { return ahead == o.ahead && to_left == o.to_left && count == o.count; }
    bool operator<(const Info& o) const {
        if (ahead != o.ahead) return ahead < o.ahead;
        return to_left != o.to_left ? to_left < o.to_left : count < o.count;
    }
};

// Prove an ordinary cut. Symbols outside the window are unknown, so the length of the window's last
// run is unknown and is never read. Nor is the length of its first run known. For S = 0 the count made from
// it is wrong, but that count lies left of the symbol kept beside the cut and is dropped.
static bool prove(const string& pattern, vector<Info>& path) {
    struct Node { int parent; Info info; };
    vector<Node> nodes;
    map<int, int> cuts{{1, -1}};                     // position of a descendant cut -> last node
    string word = pattern;
    vector<Run> r;
    if (pattern.size() < 2 || pattern[0] == pattern[1]) return false;
    for (int t = 0; t < MAX_PERIOD; t++) {
        get_runs(word, r);
        string next; map<int, int> next_cuts;
        for (size_t i = 0; i + S + 1 < r.size(); i++) {          // run i+S must not be the last
            int c = r[i + S].length + 1, at = next.size();
            auto it = cuts.find(r[i].start);
            if (it != cuts.end() && i > 0) {
                Info x;
                for (int j = 0; j < S; j++) x.ahead[j] = r[i + j].length;
                if (r[i - 1].value != c) {                       // count goes right
                    nodes.push_back({it->second, x}); next_cuts.emplace(at, nodes.size() - 1);
                }
                if (c != r[i].value) {                           // count goes left
                    x.to_left = 1; x.count = c;
                    nodes.push_back({it->second, x}); next_cuts.emplace(at + 1, nodes.size() - 1);
                }
            }
            next += char(c); next += char(r[i].value);
        }
        if (next_cuts.empty()) return false;
        for (auto& q : next_cuts)
            if (next.compare(q.first - 1, pattern.size(), pattern) == 0) {
                path.clear();
                for (int x = q.second; x >= 0; x = nodes[x].parent) path.push_back(nodes[x].info);
                reverse(path.begin(), path.end());
                return true;
            }
        int from = next_cuts.begin()->first - 1;                 // keep one symbol left of the first cut
        word = next.substr(from, MAX_WINDOW); cuts.clear();
        for (auto& q : next_cuts)
            if (q.first - from < (int)word.size()) cuts.emplace(q.first - from, q.second);
    }
    return false;
}

struct Cut {
    string pattern; bool frozen; size_t period;
    int left_driver, right_driver;                   // left driver of the right side, and vice versa
    int left_value = 0; vector<Run> right_runs;      // frozen cuts: what the check requires
};
static vector<Cut> cuts;
static bool listed = false;

// Drivers: phases of cyclic sequences. Ordinary ones are shared when equal up to rotation. Every
// frozen cut gets drivers of its own, so that the states beside it can be recognised.
template <class T> struct Drivers {
    vector<T> now; vector<int> next; map<vector<T>, int> known;
    int add(vector<T> seq, bool own) {
        for (size_t d = 1; d <= seq.size(); d++) {
            bool ok = seq.size() % d == 0;
            for (size_t i = d; ok && i < seq.size(); i++) ok = seq[i] == seq[i - d];
            if (ok) { seq.resize(d); break; }
        }
        if (!own) { auto it = known.find(seq); if (it != known.end()) return it->second; }
        int first = now.size(), n = seq.size();
        for (int i = 0; i < n; i++) {
            now.push_back(seq[i]); next.push_back(first + (i + 1) % n);
            if (!own) { vector<T> rot(seq); rotate(rot.begin(), rot.begin() + i, rot.end()); known[rot] = first + i; }
        }
        return first;
    }
};
static Drivers<int> left_drivers;
static Drivers<Info> right_drivers;

// trie of patterns
struct Node { array<int, 100> child{}; int cut = -1; };
static vector<Node> trie(1);
static int find_cut(const string& a, size_t j) {     // best cut before position j: ordinary first, then short period
    int best = -1, x = 0;
    for (size_t i = j - 1; i < a.size(); i++) {
        x = trie[x].child[(int)a[i]];
        if (!x) break;
        int d = trie[x].cut;
        if (d >= 0 && listed && (best < 0 || d < best)) best = d;
        if (d >= 0 && !listed && (best < 0 || make_pair(cuts[d].frozen, cuts[d].period) < make_pair(cuts[best].frozen, cuts[best].period))) best = d;
    }
    return best;
}

// ---- circles ----
struct Circle { string start; int state = -1, steps = 0; };  // state it became when opened; -2: a loop
static string circle_step(const string& a) {
    static vector<Run> r; get_runs(a, r);
    if (r.size() > 1 && r[0].value == r.back().value) { r[0].length += r.back().length; r.pop_back(); }
    string out;
    for (size_t i = 0; i < r.size(); i++) { out += char(1 + r[(i + S) % r.size()].length); out += char(r[i].value); }
    return out;
}
static string least_rotation(const string& a) {
    string best = a;
    for (size_t i = 1; i < a.size(); i++) best = min(best, a.substr(i) + a.substr(0, i));
    return best;
}

struct State { string word; int left, right; };
static deque<State> states;
struct Hash { size_t operator()(int i) const { const State& s = states[i]; return hash<string>()(s.word) ^ (s.left * 0x9e3779b97f4a7c15ull) ^ (s.right * 0xc2b2ae3d27d4eb4full); } };
struct Same { bool operator()(int i, int j) const { const State &a = states[i], &b = states[j]; return a.left == b.left && a.right == b.right && a.word == b.word; } };

static string step(const State& s) {
    static vector<Run> r; get_runs(s.word, r);
    const Info& beyond = right_drivers.now[s.right];
    string out;
    for (size_t i = 0; i < r.size(); i++) {
        size_t q = i + S;
        int c = 1 + (q < r.size() ? r[q].length : beyond.ahead[q - r.size()]);
        if (i > 0 || !left_drivers.now[s.left]) out += char(c);
        out += char(r[i].value);
    }
    if (beyond.to_left) out += char(beyond.count);
    return out;
}

int main(int argc, char** argv) {
    if (argc < 3) { cerr << "usage: slip_verify S CUTS [GRAPH_OUT] [--circles FILE]\n"; return 2; }
    const char *graph_out = nullptr, *circle_file = nullptr;
    for (int i = 3; i < argc; i++) {
        if (string(argv[i]) == "--circles" && i + 1 < argc) circle_file = argv[++i];
        else graph_out = argv[i];
    }
    S = atoi(argv[1]);
    if (S < 0 || S > 6) { cerr << "S must be 0..6\n"; return 2; }
    int no_left = left_drivers.add({0}, false), no_right = right_drivers.add({Info()}, false);

    ifstream in(argv[2]); string token; size_t ordinary = 0, longest_period = 0;
    string seed{1, 2, 1, 1, 3, 1, 2};
    while (in >> token) {
        if (token == "listed") { listed = true; continue; }
        if (token == "seed") {
            in >> seed;
            for (char& x : seed) { if (x < '0' || x > '9') { puts("bad seed"); return 1; } x -= '0'; }
            continue;
        }
        Cut c; c.frozen = token == "frozen"; int bit = 0;
        if (c.frozen) in >> bit >> token;
        for (char x : token) { if (x < '0' || x > '9') { puts("bad pattern"); return 1; } c.pattern += char(x - '0'); }
        vector<Info> path;
        if (c.frozen) {
            vector<Run> r; get_runs(c.pattern, r);
            if ((int)r.size() < S + 3 || r[0].length != 1) { puts("bad frozen pattern"); return 1; }
            Info x; for (int j = 0; j < S; j++) x.ahead[j] = r[1 + j].length;
            x.to_left = bit; x.count = bit ? r[1 + S].length + 1 : 0; path = {x};
            c.left_value = r[0].value; c.right_runs.assign(r.begin() + 1, r.begin() + 2 + S);
        } else {
            if (!prove(c.pattern, path)) { printf("CUT NOT PROVED: %s\n", token.c_str()); return 1; }
            ordinary++; longest_period = max(longest_period, path.size());
        }
        vector<int> bits; for (auto& x : path) bits.push_back(x.to_left);
        c.period = path.size(); c.left_driver = left_drivers.add(bits, c.frozen); c.right_driver = right_drivers.add(path, c.frozen);
        int x = 0;
        for (char ch : c.pattern) {
            if (!trie[x].child[(int)ch]) { trie[x].child[(int)ch] = trie.size(); trie.emplace_back(); }
            x = trie[x].child[(int)ch];
        }
        if (trie[x].cut < 0) { trie[x].cut = cuts.size(); cuts.push_back(c); }
    }
    printf("slip %d: %zu ordinary cuts proved (longest period %zu), %zu frozen cuts to check\n", S, ordinary, longest_period, cuts.size() - ordinary);
    fflush(stdout);

    unordered_set<int, Hash, Same> index;
    auto id = [&](State&& s) {
        states.push_back(move(s)); int i = states.size() - 1;
        auto r = index.insert(i);
        if (!r.second) states.pop_back();
        return *r.first;
    };
    id({seed, no_left, no_right});
    vector<Circle> circles; map<string, int> loops;
    if (circle_file) {
        ifstream f(circle_file); string line; int latest = 0; size_t opened = 0;
        while (f >> line) {
            Circle c; c.start = line;
            for (char& x : c.start) { if (x < '0' || x > '9') { puts("bad circle"); return 1; } x -= '0'; }
            set<string> seen;
            for (string a = c.start; c.state == -1; a = circle_step(a), c.steps++) {
                size_t n = a.size();
                if (n > 20000 || c.steps > 400 || *max_element(a.begin(), a.end()) > 99) { printf("UNDECIDED circle %s\n", line.c_str()); return 1; }
                string around = a;                               // enough turns to read a pattern across the join
                while (around.size() < 2 * n + 400) around += a;
                for (size_t j = 1; j <= n && c.state == -1; j++) {
                    if (around[j] == around[j - 1]) continue;
                    int d = find_cut(around, j);
                    if (d >= 0 && !cuts[d].frozen) c.state = id({around.substr(j, n), cuts[d].left_driver, cuts[d].right_driver});
                }
                if (c.state >= 0) break;
                if (n < 500) { string k = least_rotation(a); if (!seen.insert(k).second) { c.state = -2; loops[k]++; } }
            }
            if (c.state >= 0) { opened++; latest = max(latest, c.steps); }
            circles.push_back(c);
        }
        printf("circles: %zu, opened at a cut %zu (after at most %d steps), loops %zu\n", circles.size(), opened, latest, circles.size() - opened);
        for (auto& l : loops) { printf("  loop "); for (char x : l.first) putchar('0' + x); printf("  reached by %d\n", l.second); }
        fflush(stdout);
    }
    vector<vector<pair<int, int>>> edges; size_t longest = 0;
    for (size_t i = 0; i < states.size(); i++) {
        longest = max(longest, states[i].word.size());
        if (states.size() > MAX_STATES || longest > MAX_WORD) { printf("NOT CLOSED: %zu states, longest word %zu\n", states.size(), longest); return 1; }
        string b = step(states[i]);
        int left = left_drivers.next[states[i].left], right = right_drivers.next[states[i].right];
        map<int, int> children; size_t from = 0;
        for (size_t j = 1; j < b.size(); j++) {
            if (b[j] == b[j - 1]) continue;
            int d = find_cut(b, j);
            if (d < 0) continue;
            children[id({b.substr(from, j - from), left, cuts[d].right_driver})]++;
            from = j; left = cuts[d].left_driver;
        }
        children[id({b.substr(from), left, right})]++;
        edges.emplace_back(children.begin(), children.end());
    }
    printf("closed: %zu states, longest word %zu\n", states.size(), longest); fflush(stdout);

    size_t checked = 0, bad = 0; vector<Run> r;
    for (auto& s : states)
        for (auto& c : cuts) {
            if (!c.frozen || (s.right != c.right_driver && s.left != c.left_driver)) continue;
            get_runs(s.word, r);
            if (s.right == c.right_driver) { checked++; bad += r.back().value != c.left_value; }
            if (s.left == c.left_driver) {
                checked++; bool ok = r.size() >= c.right_runs.size();
                for (size_t i = 0; ok && i < c.right_runs.size(); i++) ok = r[i].value == c.right_runs[i].value && r[i].length == c.right_runs[i].length;
                bad += !ok;
            }
        }
    printf("frozen cuts: %zu piece ends checked, %zu violations\n", checked, bad);
    if (bad) return 1;

    if (circle_file) {                                           // strongly connected components
        int n = states.size(); vector<vector<int>> back(n);
        for (int i = 0; i < n; i++) for (auto& e : edges[i]) back[e.first].push_back(i);
        vector<int> order, comp(n, -1); vector<char> seen(n, 0); vector<pair<int, size_t>> path;
        for (int s = 0; s < n; s++) {
            if (seen[s]) continue;
            seen[s] = 1; path.push_back({s, 0});
            while (!path.empty()) {
                int x = path.back().first;
                if (path.back().second < edges[x].size()) {
                    int y = edges[x][path.back().second++].first;
                    if (!seen[y]) { seen[y] = 1; path.push_back({y, 0}); }
                } else { order.push_back(x); path.pop_back(); }
            }
        }
        vector<long> size, arrows; vector<int> todo;
        for (int i = n - 1; i >= 0; i--) {
            if (comp[order[i]] >= 0) continue;
            int k = size.size(); size.push_back(0); arrows.push_back(0); comp[order[i]] = k; todo = {order[i]};
            while (!todo.empty()) { int x = todo.back(); todo.pop_back(); size[k]++; for (int y : back[x]) if (comp[y] < 0) { comp[y] = k; todo.push_back(y); } }
        }
        for (int i = 0; i < n; i++) for (auto& e : edges[i]) if (comp[i] == comp[e.first]) arrows[comp[i]] += e.second;
        // a component with more arrows than states grows exponentially; otherwise it is one cycle or one state
        int growing = 0, main = -1;
        for (size_t k = 0; k < size.size(); k++) if (arrows[k] > size[k]) { growing++; main = k; }
        printf("components that grow: %d", growing);
        if (growing != 1) { puts(""); return 1; }
        vector<char> leads(n, 0); todo.clear();
        for (int i = 0; i < n; i++) if (comp[i] == main) { leads[i] = 1; todo.push_back(i); }
        while (!todo.empty()) { int x = todo.back(); todo.pop_back(); for (int y : back[x]) if (!leads[y]) { leads[y] = 1; todo.push_back(y); } }
        size_t lead = 0, opened = 0, wrong = 0;
        for (auto& c : circles) {
            if (c.state < 0) continue;
            opened++; lead += leads[c.state];
            string a = c.start; for (int t = 0; t < c.steps; t++) a = circle_step(a);
            map<int, uint64_t> now{{c.state, 1}};
            for (;;) {
                uint64_t total = 0; for (auto& x : now) total += x.second * states[x.first].word.size();
                if (total != a.size()) { wrong++; break; }
                if (total > 20000) break;
                map<int, uint64_t> then; for (auto& x : now) for (auto& e : edges[x.first]) then[e.first] += x.second * e.second;
                now.swap(then); a = circle_step(a);
            }
        }
        printf(" (%ld states); the seed leads to it: %s; circles leading to it: %zu of %zu opened; circles with wrong lengths: %zu\n",
               size[main], leads[0] ? "yes" : "no", lead, opened, wrong); fflush(stdout);
        if (!leads[0] || lead != opened || wrong) return 1;
    }

    // compare total lengths with the real sequence
    vector<uint64_t> n(states.size(), 0), m; n[0] = 1; State real{seed, no_left, no_right}; int t = 0;
    for (;; t++) {
        uint64_t total = 0;
        for (size_t i = 0; i < n.size(); i++) total += n[i] * states[i].word.size();
        if (total != real.word.size()) { printf("LENGTH MISMATCH at generation %d\n", t); return 1; }
        if (total > 3000000) break;
        m.assign(n.size(), 0);
        for (size_t i = 0; i < n.size(); i++) if (n[i]) for (auto& e : edges[i]) m[e.first] += n[i] * e.second;
        n.swap(m); real.word = step(real);
    }
    printf("lengths agree with the real sequence through generation %d\nVERIFIED\n", t);

    if (graph_out) {
        size_t count = 0; for (auto& e : edges) count += e.size();
        FILE* f = fopen(graph_out, "w"); fprintf(f, "%zu %zu\n", states.size(), count);
        for (size_t i = 0; i < edges.size(); i++) for (auto& e : edges[i]) fprintf(f, "%zu %d %d\n", i, e.first, e.second);
        for (auto& s : states) fprintf(f, "%zu ", s.word.size());
        fprintf(f, "\n0\n"); fclose(f);
    }
}
