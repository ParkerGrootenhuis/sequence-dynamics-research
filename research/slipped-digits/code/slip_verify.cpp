// Verify a closed grammar for look-and-say with slipped digits, from a list of cuts.
//
// The rule (slip S). Split a word into runs with lengths k0 k1 ... and values v0 v1 ... Write the lengths
// in a row, the values in a row below, S places further right, and read down the columns, skipping gaps.
// So before the value v(i) stands the length k(i+S). Counts are written as they are.
//
//   line     as just described: both rows may stick out ("overhang"). This is the main version.
//   circle   the word is read around a circle, so k(i+S) always exists and nothing sticks out.
//   padded   no overhang on the left; a missing length on the right is written as 0. This is the older
//            version, in which the exact degrees were first proved.
//
// Usage: ./slip_verify S CUTS [STARTS [GRAPH_OUT [WORDS_OUT]]]
//
// STARTS holds lines "line WORD", "circle WORD", "both WORD" (line and circle) or "padded WORD". Without
// it (or with "-") the only start is "line 1". All starts go into one grammar.
//
// CUTS holds one pattern per line (digits). A pattern asserts that whenever it occurs in a word, the
// word can be cut after the pattern's first symbol and the two sides evolve separately for ever.
// Nothing in the file is trusted. An optional first line "listed" means: where several cuts apply at one
// place, use the one listed first. Otherwise ordinary cuts come first, then short periods. Any choice
// is valid; it only changes how many states there are. Every other line is either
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
// A state is (word, left driver, right driver). The rule reads only to the right, so the right driver of
// a piece gives, for each step, the lengths of the S runs beyond its right end and the count it receives
// there, if any; the left driver says whether the piece's first count is given away. The two ends of a
// line have drivers of their own: the left one adds the first S lengths in front, the right one leaves
// out counts that do not exist (line) or writes them as 0 (padded). Cuts are not affected by this,
// because a cut is only proved from runs that are present in its pattern.
//
// A start is followed until it repeats (it is then a loop and never grows). Otherwise a line is a state,
// and a circle becomes one as soon as it contains an ordinary cut: it can be opened there without
// changing anything, since a cut depends only on the symbols near it. The program then checks that
//   - exactly one component of the grammar grows exponentially, and its period is 1;
//   - every start that is not a loop leads to it;
//   - each start's lengths equal those of a separate direct implementation up to 20,000 symbols, and
//     up to 3,000,000 symbols for the first start;
//   - the words themselves are equal too, symbol by symbol: every state is replaced by its ordered list of
//     children, and the words of the states are written one after another (on a circle: up to rotation).
// So the lengths of all these starts grow like constants times the same rho^t (Perron-Frobenius).
//
// Exit status 0 means that all of this holds, every cut is justified, and the set of states reachable
// from the starts is finite and complete. Written independently of slip_search.cpp, which finds the cuts.
// Until December 2026 this program added 1 to every count; see README.md, "Older files".
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <deque>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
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
    int8_t end = 0;             // 0: more runs follow; 1: the word ends here; 2: it ends, and missing counts are 0
    int8_t to_left = 0;         // does the count between the sides go to the left side?
    int8_t count = 0;           // that count, if so
    bool operator==(const Info& o) const { return ahead == o.ahead && end == o.end && to_left == o.to_left && count == o.count; }
    bool operator<(const Info& o) const {
        if (ahead != o.ahead) return ahead < o.ahead;
        if (end != o.end) return end < o.end;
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
            int c = r[i + S].length, at = next.size();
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

// ---- starts ----
enum Kind { LINE, CIRCLE, PADDED };
struct Start { Kind kind; string word; int state = -1, steps = 0; };   // -2: a loop
// Direct implementation, column by column, used only for comparison.
static string line_step(const string& a, bool overhang) {
    vector<pair<int, char>> runs;
    for (char x : a) if (!runs.empty() && runs.back().second == x) runs.back().first++; else runs.push_back({1, x});
    string out; const size_t n = runs.size();
    for (size_t j = overhang ? 0 : S; j < n + S; j++) {
        if (j < n) out += char(runs[j].first); else if (!overhang) out += char(0);
        if (j >= size_t(S)) out += runs[j - S].second;
    }
    return out;
}
static string circle_step(const string& a) {
    static vector<Run> r; get_runs(a, r);
    if (r.size() > 1 && r[0].value == r.back().value) { r[0].length += r.back().length; r.pop_back(); }
    string out;
    for (size_t i = 0; i < r.size(); i++) { out += char(r[(i + S) % r.size()].length); out += char(r[i].value); }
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

static int LEFT_END;                                  // the driver at the left end of a line
static string step(const State& s) {
    static vector<Run> r; get_runs(s.word, r);
    const Info& beyond = right_drivers.now[s.right];
    string out;
    auto length = [&](size_t q) { return q < r.size() ? r[q].length : int(beyond.ahead[q - r.size()]); };
    auto exists = [&](size_t q) { return q < r.size() || beyond.end != 1; };
    if (s.left == LEFT_END) for (int q = 0; q < S; q++) if (exists(q)) out += char(length(q));
    for (size_t i = 0; i < r.size(); i++) {
        if (exists(i + S) && (i > 0 || !left_drivers.now[s.left])) out += char(length(i + S));
        out += char(r[i].value);
    }
    if (beyond.to_left) out += char(beyond.count);
    return out;
}

int main(int argc, char** argv) {
    if (argc < 3) { cerr << "usage: slip_verify S CUTS [STARTS [GRAPH_OUT [WORDS_OUT]]]\n"; return 2; }
    S = atoi(argv[1]);
    if (S < 0 || S > 6) { cerr << "S must be 0..6\n"; return 2; }
    const int no_left = left_drivers.add({0}, false);         // keeps its first count
    LEFT_END = left_drivers.add({0}, true);
    Info open_end, padded_end; open_end.end = 1; padded_end.end = 2;
    const int right_end = right_drivers.add({open_end}, true), right_padded = right_drivers.add({padded_end}, true);

    ifstream in(argv[2]); string token; size_t ordinary = 0, longest_period = 0;
    while (in >> token) {
        if (token == "listed") { listed = true; continue; }
        Cut c; c.frozen = token == "frozen"; int bit = 0;
        if (c.frozen) in >> bit >> token;
        for (char x : token) { if (x < '0' || x > '9') { puts("bad pattern"); return 1; } c.pattern += char(x - '0'); }
        vector<Info> path;
        if (c.frozen) {
            vector<Run> r; get_runs(c.pattern, r);
            if ((int)r.size() < S + 3 || r[0].length != 1) { puts("bad frozen pattern"); return 1; }
            Info x; for (int j = 0; j < S; j++) x.ahead[j] = r[1 + j].length;
            x.to_left = bit; x.count = bit ? r[1 + S].length : 0; path = {x};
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
    vector<Start> starts; map<string, int> loops;
    if (argc > 3 && string(argv[3]) != "-") {
        ifstream f(argv[3]); string kind, word;
        while (f >> kind >> word) {
            for (char& x : word) { if (x < '0' || x > '9') { puts("bad start"); return 1; } x -= '0'; }
            if (kind == "line" || kind == "both") starts.push_back({LINE, word});
            if (kind == "circle" || kind == "both") starts.push_back({CIRCLE, word});
            if (kind == "padded") starts.push_back({PADDED, word});
            if (kind != "line" && kind != "both" && kind != "circle" && kind != "padded") { puts("bad start"); return 1; }
        }
    } else starts.push_back({LINE, string(1, 1)});
    auto advance = [&](const Start& s, const string& a) { return s.kind == CIRCLE ? circle_step(a) : line_step(a, s.kind == LINE); };
    size_t total_of[3] = {0, 0, 0}, loops_of[3] = {0, 0, 0}; int latest = 0;
    for (auto& s : starts) {
        total_of[s.kind]++;
        set<string> seen;
        // a start that repeats does so at once or never within these small limits; longer cycles would be caught below
        string a = s.word;
        for (int t = 0; t < 60 && a.size() < 500; t++, a = advance(s, a))
            if (!seen.insert(s.kind == CIRCLE ? least_rotation(a) : a).second) { s.state = -2; loops_of[s.kind]++; if (s.kind == CIRCLE) loops[least_rotation(a)]++; break; }
        if (s.state == -2) continue;
        if (s.kind != CIRCLE) { s.state = id({s.word, s.kind == LINE ? LEFT_END : no_left, s.kind == LINE ? right_end : right_padded}); continue; }
        a = s.word;
        for (; s.state == -1; a = circle_step(a), s.steps++) {
            const size_t n = a.size();
            if (n > 20000 || s.steps > 400 || *max_element(a.begin(), a.end()) > 98) { puts("UNDECIDED circle"); return 1; }
            string around = a;                               // enough turns to read a pattern across the join
            while (around.size() < 2 * n + 400) around += a;
            for (size_t j = 1; j <= n && s.state == -1; j++) {
                if (around[j] == around[j - 1]) continue;
                int d = find_cut(around, j);
                if (d >= 0 && !cuts[d].frozen) s.state = id({around.substr(j, n), cuts[d].left_driver, cuts[d].right_driver});
            }
            if (s.state >= 0) break;
        }
        latest = max(latest, s.steps);
    }
    printf("starts: %zu lines (%zu loops), %zu circles (%zu loops; the others open at a cut within %d steps), %zu padded lines (%zu loops)\n",
           total_of[LINE], loops_of[LINE], total_of[CIRCLE], loops_of[CIRCLE], latest, total_of[PADDED], loops_of[PADDED]);
    for (auto& l : loops) { printf("  circular loop "); for (char x : l.first) putchar('0' + x); puts(""); }
    if (states.empty()) { puts("every start is a loop"); return 1; }
    fflush(stdout);
    vector<vector<pair<int, int>>> edges; vector<vector<int>> ordered; size_t longest = 0;
    for (size_t i = 0; i < states.size(); i++) {
        longest = max(longest, states[i].word.size());
        if (states.size() > MAX_STATES || longest > MAX_WORD) { printf("NOT CLOSED: %zu states, longest word %zu\n", states.size(), longest); if (getenv("SLIP_DUMP")) { for (char x : states.back().word) putchar('0' + x); puts(""); } return 1; }
        string b = step(states[i]);
        int left = left_drivers.next[states[i].left], right = right_drivers.next[states[i].right];
        map<int, int> children; vector<int> row; size_t from = 0;
        for (size_t j = 1; j < b.size(); j++) {
            if (b[j] == b[j - 1]) continue;
            int d = find_cut(b, j);
            if (d < 0) continue;
            row.push_back(id({b.substr(from, j - from), left, cuts[d].right_driver}));
            from = j; left = cuts[d].left_driver;
        }
        row.push_back(id({b.substr(from), left, right}));
        for (int x : row) children[x]++;
        ordered.push_back(row);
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

    {                                                            // strongly connected components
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
        if (growing != 1) { printf("components that grow: %d\n", growing); return 1; }
        int period = 0; vector<int> depth(n, -1), queue;           // gcd of all cycle lengths of the main component
        for (int i = 0; i < n && queue.empty(); i++) if (comp[i] == main) { depth[i] = 0; queue.push_back(i); }
        for (size_t h = 0; h < queue.size(); h++) for (auto& e : edges[queue[h]]) {
            if (comp[e.first] != main) continue;
            if (depth[e.first] < 0) { depth[e.first] = depth[queue[h]] + 1; queue.push_back(e.first); }
            period = gcd(period, abs(depth[queue[h]] + 1 - depth[e.first]));
        }
        printf("components that grow: 1, with %ld states and period %d\n", size[main], period);
        if (period != 1) return 1;
        vector<char> leads(n, 0); todo.clear();
        for (int i = 0; i < n; i++) if (comp[i] == main) { leads[i] = 1; todo.push_back(i); }
        while (!todo.empty()) { int x = todo.back(); todo.pop_back(); for (int y : back[x]) if (!leads[y]) { leads[y] = 1; todo.push_back(y); } }
        size_t lead[3] = {0, 0, 0}, wrong = 0, wrong_words = 0;
        for (size_t z = 0; z < starts.size(); z++) {
            const Start& s = starts[z];
            if (s.state < 0) continue;
            lead[s.kind] += leads[s.state];
            string a = s.word; for (int t = 0; t < s.steps; t++) a = advance(s, a);
            map<int, uint64_t> now{{s.state, 1}};
            vector<int> pieces{s.state};
            for (;;) {
                string joined; for (int x : pieces) joined += states[x].word;
                if (s.kind == CIRCLE ? joined.size() != a.size() || (a + a).find(joined) == string::npos : joined != a) { wrong_words++; break; }
                uint64_t total = 0; for (auto& x : now) total += x.second * states[x.first].word.size();
                if (total != a.size()) { wrong++; break; }
                if (total > (z ? 20000 : 3000000)) break;
                map<int, uint64_t> then; for (auto& x : now) for (auto& e : edges[x.first]) then[e.first] += x.second * e.second;
                now.swap(then); a = advance(s, a);
                vector<int> after; for (int x : pieces) after.insert(after.end(), ordered[x].begin(), ordered[x].end());
                pieces.swap(after);
            }
        }
        bool all = true; for (int k = 0; k < 3; k++) all &= lead[k] + loops_of[k] == total_of[k];
        printf("starts that lead to it: %zu lines, %zu circles, %zu padded lines; %s; wrong lengths: %zu\n", lead[LINE], lead[CIRCLE], lead[PADDED],
               all ? "all others are loops" : "SOME START NEITHER GROWS NOR LOOPS", wrong);
        printf("wrong words: %zu\n", wrong_words); fflush(stdout);
        if (!all || wrong || wrong_words) return 1;
    }
    puts("VERIFIED");

    if (argc > 4) {
        size_t count = 0; for (auto& e : edges) count += e.size();
        FILE* f = fopen(argv[4], "w"); fprintf(f, "%zu %zu\n", states.size(), count);
        for (size_t i = 0; i < edges.size(); i++) for (auto& e : edges[i]) fprintf(f, "%zu %d %d\n", i, e.first, e.second);
        for (auto& s : states) fprintf(f, "%zu ", s.word.size());
        fprintf(f, "\n0\n"); fclose(f);
    }
    if (argc > 5) {                                              // the word of every state, one per line
        FILE* f = fopen(argv[5], "w");
        for (auto& s : states) { for (char x : s.word) fputc('0' + x, f); fputc('\n', f); }
        fclose(f);
    }
}
