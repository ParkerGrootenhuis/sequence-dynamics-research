// Verify the closed grammar of NC Range or NC Consensus from a list of cuts.
//
// Rule: replace each run v^k by (f, v), where p and l are the lengths of the runs before and after it,
// 0 beyond the ends. Seed 1.
//   range      f = max(p,k,l) - min(p,k,l)
//   consensus  f = p if p = l, otherwise k
//
// Usage: ./nc_verify range|consensus CUTS [GRAPH_OUT]
//
// Nothing in CUTS is trusted. Its lines are
//
//   LEFT RIGHT    an ordinary cut: wherever the digits LEFT RIGHT occur, the word can be cut between
//                 them and the two sides evolve separately for ever, given the lengths they pass
//                 each other. Proved here by following the window LEFT RIGHT until it recurs around a
//                 descendant of the cut. The count written between the sides goes to whichever side
//                 keeps their touching symbols different.
//   frozen M      (range only) self-consistent cuts, for stretches 222x222y222z... with single markers x, y, z
//                 other than 2. The rule maps such a stretch to itself whatever the markers are,
//                 because only the lengths 3,1,3,1,... matter. Cut after a marker that has M blocks
//                 222x on its left (its own included) and M on its right. ASSUMED: the left side goes
//                 on ending in a single symbol other than 2, and the right side goes on starting
//                 with exactly three 2s. So the lengths passed are always 1 and 3. After the grammar
//                 is built, every state beside such a cut must satisfy this. By induction on time it
//                 then holds for ever. If any state fails, verification fails.
//
// Exit status 0: every cut is justified, the set of states reachable from the seed is finite and
// complete, and the grammar's lengths equal the real sequence's as far as checked.
// The proof of NC Range needs only the line "frozen 3" (data/range/cuts.txt), and the proof of NC
// Consensus only one ordinary cut (data/consensus/cuts.txt). Longer lists found by nc_search.cpp,
// written independently, can be checked too.
// Written for this repository.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <deque>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <tuple>
#include <vector>
using namespace std;

struct Run { int start, value, length; };
static vector<Run> get_runs(const string& a) {
    vector<Run> r;
    for (int i = 0, n = a.size(); i < n; i++) {
        if (i == 0 || a[i] != a[i - 1]) r.push_back({i, a[i], 0});
        r.back().length++;
    }
    return r;
}
static bool consensus = false;
static int rule(int p, int k, int l) {
    if (consensus) return p == l ? p : k;
    return max(p, max(k, l)) - min(p, min(k, l));
}

// what crosses a cut in one step: the lengths of the runs touching it, and the count written there
struct Info {
    int left_length, right_length;
    bool count_goes_left; int count;                  // count is recorded only when it goes left
};

// Outside the window everything is unknown, so its first and last runs have unknown length. A run's
// count is known only if its own length and both neighbours' are.
static bool prove(const string& left, const string& right, vector<Info>& path) {
    struct Node { int parent; Info info; };
    vector<Node> nodes; map<int, int> cuts{{(int)left.size(), -1}};
    const string pattern = left + right; string word = pattern;
    if (left.empty() || right.empty() || left.back() == right[0]) return false;
    for (int t = 0; t < 64; t++) {
        vector<Run> r = get_runs(word); int n = r.size();
        if (n < 5) return false;
        string next(1, char(r[1].value)); map<int, int> next_cuts;
        for (int i = 2; i + 2 < n; i++) {
            int c = rule(r[i - 1].length, r[i].length, r[i + 1].length), at = next.size();
            auto it = cuts.find(r[i].start);
            if (it != cuts.end()) {
                Info x{r[i - 1].length, r[i].length, false, 0};
                if (r[i - 1].value != c) { nodes.push_back({it->second, x}); next_cuts.emplace(at, nodes.size() - 1); }
                x.count_goes_left = true; x.count = c;
                if (c != r[i].value) { nodes.push_back({it->second, x}); next_cuts.emplace(at + 1, nodes.size() - 1); }
            }
            next += char(c); next += char(r[i].value);
        }
        for (auto& q : next_cuts) {
            int from = q.first - (int)left.size();
            if (from >= 0 && next.compare(from, pattern.size(), pattern) == 0) {
                path.clear();
                for (int x = q.second; x >= 0; x = nodes[x].parent) path.push_back(nodes[x].info);
                reverse(path.begin(), path.end());
                return true;
            }
        }
        if (next_cuts.empty() || next.size() > 200000) return false;
        word = next; cuts = next_cuts;
    }
    return false;
}

// A driver is a phase of a periodic sequence of what a side receives: (length, count given or taken, count)
typedef tuple<int, int, int> Signal;
static vector<Signal> signal_now; static vector<int> signal_next; static map<vector<Signal>, int> known;
static int driver(vector<Signal> s, bool own) {
    for (size_t d = 1; d <= s.size(); d++) {
        bool ok = s.size() % d == 0;
        for (size_t i = d; ok && i < s.size(); i++) ok = s[i] == s[i - d];
        if (ok) { s.resize(d); break; }
    }
    if (!own && known.count(s)) return known[s];
    int first = signal_now.size(), n = s.size();
    for (int i = 0; i < n; i++) {
        signal_now.push_back(s[i]); signal_next.push_back(first + (i + 1) % n);
        vector<Signal> rot(s); rotate(rot.begin(), rot.begin() + i, rot.end());
        if (!own) known[rot] = first + i;
    }
    return first;
}

struct Cut { string pattern; int at; size_t period; int for_left, for_right; };
static vector<Cut> cuts; static map<char, vector<int>> by_first;
static int margin = 0, frozen_for_left, frozen_for_right;

static bool frozen_cut(const string& a, int j) {
    if (margin == 0 || j < 4 * margin || j + 4 * margin > (int)a.size()) return false;
    for (int s = j - 4 * margin; s < j + 4 * margin; s += 4)
        if (a[s] != 2 || a[s + 1] != 2 || a[s + 2] != 2 || a[s + 3] == 2) return false;
    return true;
}

typedef tuple<string, int, int> State;                // word, driver from the left, driver from the right
static string step(const State& s) {
    vector<Run> r = get_runs(get<0>(s)); int n = r.size(); string out;
    auto [p, given, unused] = signal_now[get<1>(s)]; auto [l, taken, count] = signal_now[get<2>(s)]; (void)unused;
    for (int i = 0; i < n; i++) {
        int c = rule(i ? r[i - 1].length : p, r[i].length, i + 1 < n ? r[i + 1].length : l);
        if (i > 0 || !given) out += char(c);
        out += char(r[i].value);
    }
    if (taken) out += char(count);
    return out;
}

int main(int argc, char** argv) {
    const string name = argc > 2 ? argv[1] : "";
    if (name != "range" && name != "consensus") { cerr << "usage: nc_verify range|consensus CUTS [GRAPH_OUT]\n"; return 2; }
    consensus = name == "consensus";
    int edge = driver({Signal(0, 0, 0)}, false);      // beyond the ends of the word: length 0, no count
    frozen_for_right = driver({Signal(1, 0, 0)}, true); frozen_for_left = driver({Signal(3, 0, 0)}, true);
    ifstream in(argv[2]); string l, r; size_t longest_period = 0;
    if (!in) { cerr << "cannot read " << argv[2] << "\n"; return 2; }
    while (in >> l >> r) {
        if (l == "frozen") { margin = atoi(r.c_str()); if (margin < 1 || consensus) { puts("bad margin"); return 1; } continue; }
        for (string* s : {&l, &r}) for (char& c : *s) { if (c < '0' || c > '9') { puts("bad digit"); return 1; } c -= '0'; }
        vector<Info> path; vector<Signal> to_left, to_right;
        if (!prove(l, r, path)) { printf("CUT NOT PROVED (number %zu)\n", cuts.size() + 1); return 1; }
        for (auto& x : path) {
            to_left.emplace_back(x.right_length, x.count_goes_left, x.count_goes_left ? x.count : 0);
            to_right.emplace_back(x.left_length, x.count_goes_left, 0);
        }
        longest_period = max(longest_period, path.size()); by_first[l[0]].push_back(cuts.size());
        cuts.push_back({l + r, (int)l.size(), path.size(), driver(to_left, false), driver(to_right, false)});
    }
    printf("%zu ordinary cuts proved (longest period %zu); frozen cuts with margin %d\n", cuts.size(), longest_period, margin);

    map<State, int> index; deque<State> states; vector<map<int, int>> edges; size_t longest = 0;
    auto id = [&](const State& s) {
        auto q = index.emplace(s, states.size());
        if (q.second) states.push_back(s);
        return q.first->second;
    };
    id(State(string(1, char(1)), edge, edge));
    for (size_t i = 0; i < states.size(); i++) {
        const State s = states[i]; string b = step(s); longest = max(longest, get<0>(s).size());
        if (states.size() > 1000000 || longest > 100000) { printf("NOT CLOSED: %zu states, longest word %zu\n", states.size(), longest); return 1; }
        vector<int> best(b.size() + 1, -1);
        for (size_t j = 0; j < b.size(); j++)
            for (int d : by_first[b[j]])
                if (b.compare(j, cuts[d].pattern.size(), cuts[d].pattern) == 0) {
                    int& q = best[j + cuts[d].at];
                    if (q < 0 || cuts[d].period < cuts[q].period) q = d;
                }
        map<int, int> children; size_t from = 0; int left = signal_next[get<1>(s)];
        for (size_t j = 1; j < b.size(); j++) {
            bool frozen = best[j] < 0 && frozen_cut(b, j);
            if (best[j] < 0 && !frozen) continue;
            children[id(State(b.substr(from, j - from), left, frozen ? frozen_for_left : cuts[best[j]].for_left))]++;
            from = j; left = frozen ? frozen_for_right : cuts[best[j]].for_right;
        }
        children[id(State(b.substr(from), left, signal_next[get<2>(s)]))]++;
        edges.push_back(children);
    }
    printf("closed: %zu states, longest word %zu\n", states.size(), longest);

    size_t checked = 0, bad = 0;
    for (auto& s : states) {
        vector<Run> q = get_runs(get<0>(s));
        if (get<2>(s) == frozen_for_left) { checked++; bad += q.back().value == 2 || q.back().length != 1; }
        if (get<1>(s) == frozen_for_right) { checked++; bad += q[0].value != 2 || q[0].length != 3; }
    }
    printf("frozen cuts: %zu piece ends checked, %zu violations\n", checked, bad);
    if (bad) return 1;

    vector<uint64_t> n(states.size(), 0), m; n[0] = 1; State real = states[0]; int t = 0;
    for (;; t++) {
        uint64_t total = 0;
        for (size_t i = 0; i < n.size(); i++) total += n[i] * get<0>(states[i]).size();
        if (total != get<0>(real).size()) { printf("LENGTH MISMATCH at generation %d\n", t); return 1; }
        if (total > 3000000) break;
        m.assign(n.size(), 0);
        for (size_t i = 0; i < n.size(); i++) for (auto& e : edges[i]) m[e.first] += n[i] * e.second;
        n.swap(m); get<0>(real) = step(real);
    }
    printf("lengths agree with the real sequence through generation %d\nVERIFIED\n", t);
    if (argc > 3) {
        ofstream f(argv[3]); size_t count = 0; for (auto& e : edges) count += e.size();
        f << states.size() << " " << count << "\n";
        for (size_t i = 0; i < edges.size(); i++) for (auto& e : edges[i]) f << i << " " << e.first << " " << e.second << "\n";
        for (auto& s : states) f << get<0>(s).size() << " ";
        f << "\n0\n";
    }
}
