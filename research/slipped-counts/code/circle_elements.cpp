// Look-and-say on a circle: does every circle split into Conway's elements?  Tests CIRCLE_THEOREM.md.
//
// Usage: ./circle_elements [MAXLENGTH] [RANDOM]     (defaults 11 and 60000, a few minutes)
//
// A cut between symbols l and r of a circle is permanent when l never equals the first symbol of any
// descendant of the word that starts at r. (The last symbol of a word never changes under look-and-say.)
// First symbols depend only on a prefix, so they are followed on a prefix of whole runs, at most 24
// symbols, until it repeats. That makes the test for a cut exact. The elements are derived here, from
// the descendants of 1 and of a digit above 3, not read from a list. Written for this repository.
#include <algorithm>
#include <bitset>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <random>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
typedef string Word;   // symbols are small numbers, not digits

static string text(const Word& a) { string o; for (char c : a) o += char('0' + c); return o; }

static Word step(const Word& a) {
    Word o;
    for (size_t i = 0, j; i < a.size(); i = j) {
        for (j = i; j < a.size() && a[j] == a[i];) j++;
        o += char(j - i); o += a[i];
    }
    return o;
}
static Word open_at_run(const Word& a) {
    size_t n = a.size();
    for (size_t i = 0; i < n; i++) if (a[i] != a[(i + n - 1) % n]) return a.substr(i) + a.substr(0, i);
    return a;                                            // a single run
}
static Word circle_step(const Word& a) { return step(open_at_run(a)); }

static Word prefix(const Word& r) {
    if (r.size() <= 24) return r;
    size_t k = 24;
    while (k > 1 && r[k] == r[k - 1]) k--;
    return r.substr(0, k);
}
// bit d is set when some descendant of r starts with symbol d (run lengths here stay below 128)
static const bitset<128>& first_symbols(const Word& word) {
    static unordered_map<Word, bitset<128>> memo;
    Word start = prefix(word), r = start;
    auto it = memo.find(start);
    if (it != memo.end()) return it->second;
    set<Word> seen; bitset<128> bits;
    while (seen.insert(r).second) { bits.set(r[0]); r = prefix(step(r)); }
    return memo[start] = bits;
}
static bool permanent(char left, const Word& right) { return !first_symbols(right).test(left); }

static vector<Word> split_line(const Word& a) {
    vector<Word> o; size_t from = 0;
    for (size_t i = 1; i < a.size(); i++)
        if (permanent(a[i - 1], a.substr(i, 60))) { o.push_back(a.substr(from, i - from)); from = i; }
    o.push_back(a.substr(from));
    return o;
}
static vector<Word> split_circle(const Word& a) {        // empty if there is no permanent cut
    size_t n = a.size(); Word turns = a; vector<size_t> cuts; vector<Word> o;
    while (turns.size() < 2 * n + 80) turns += a;
    for (size_t i = 1; i <= n; i++) if (permanent(turns[i - 1], turns.substr(i, 60))) cuts.push_back(i);
    for (size_t k = 0; k < cuts.size(); k++)
        o.push_back(turns.substr(cuts[k], (k + 1 < cuts.size() ? cuts[k + 1] : cuts[0] + n) - cuts[k]));
    return o;
}

static set<Word> elements;
static bool is_element(Word x) {                         // 9 stands for any one digit above 3
    int big = 0;
    for (char& c : x) if (c > 3) { c = 9; big++; }
    return big <= 1 && elements.count(x);
}
static long wrong = 0;
// first generation made of elements only; -1 if none by 40
static int split_time(Word a) {
    const Word start = a;
    for (int t = 0; t <= 40; t++, a = circle_step(a)) {
        vector<Word> p = split_circle(a);
        if (p.empty() || !all_of(p.begin(), p.end(), is_element)) continue;
        Word line; for (auto& x : p) line += x;          // opened there, line and circle must agree
        Word ring = line;
        for (int k = 0; k < 6; k++) {
            line = step(line); ring = circle_step(ring);
            wrong += line.size() != ring.size() || line[0] == line.back();
        }
        return t;
    }
    printf("NOT SPLIT by generation 40: %s\n", text(start).c_str());
    wrong++;
    return -1;
}
static int longest_run(const Word& opened) {
    int best = 1, r = 1;
    for (size_t i = 1; i < opened.size(); i++) best = max(best, r = opened[i] == opened[i - 1] ? r + 1 : 1);
    return best;
}

int main(int argc, char** argv) {
    int max_length = argc > 1 ? atoi(argv[1]) : 11, randoms = argc > 2 ? atoi(argv[2]) : 60000;
    for (int seed : {1, 9}) {
        Word a(1, char(seed));
        for (int t = 0; t < 44; t++, a = step(a)) {
            if (t < 36) continue;
            auto p = split_line(a); elements.insert(p.begin(), p.end());
        }
    }
    long big = count_if(elements.begin(), elements.end(), [](const Word& x) { return x.find(char(9)) != Word::npos; });
    printf("elements: %zu common, %ld with a digit above 3\n", elements.size() - big, big);
    if (elements.size() != 94 || big != 2) return 1;

    map<int, long> when; Word slowest; int latest = -1; long tested = 0;
    for (int n = 2; n <= max_length; n++) {
        long total = 1; for (int i = 0; i < n; i++) total *= 3;
        for (long code = 0; code < total; code++) {
            Word w; long q = code; for (int i = 0; i < n; i++, q /= 3) w += char(1 + q % 3);
            bool least = true;                           // one word per circle
            for (int i = 1; i < n && least; i++) least = w <= w.substr(i) + w.substr(0, i);
            Word o = open_at_run(w);
            if (!least || o[0] == o.back() || longest_run(o) > 3) continue;
            int t = split_time(w); tested++; when[t]++;
            if (t > latest) { latest = t; slowest = w; }
        }
    }
    printf("all %ld circles of length 2 to %d over 1, 2, 3 with runs of at most 3: split by generation %d (slowest %s)\n", tested, max_length, latest, text(slowest).c_str());
    for (auto& x : when) printf(" %d:%ld", x.first, x.second);
    puts("");
    if (latest > 24) wrong++;
    printf("circle 1131333222 splits at generation %d\n", split_time({1, 1, 3, 1, 3, 3, 3, 2, 2, 2}));

    mt19937 g(3); latest = 0; tested = 0;
    for (int i = 0; i < randoms; i++) {
        int n = 1 + g() % (i % 10 ? 14 : 120), digits = 1 + g() % 9; Word w;
        for (int k = 0; k < n; k++) w += char(k && g() % 4 == 0 ? w[k - 1] : 1 + g() % digits);
        if (w == Word(2, 2)) continue;
        latest = max(latest, split_time(w)); tested++;
    }
    for (int d = 1; d <= 9; d++) for (int m = 1; m <= 30; m++) if (d != 2 || m != 2) { latest = max(latest, split_time(Word(m, char(d)))); tested++; }
    printf("%ld arbitrary circles, digits to 9, long runs, single runs: split by generation %d\n", tested, latest);
    if (latest > 28) wrong++;

    Word h(2, 2);
    bool fixed = circle_step(h) == h && split_circle(h).empty();
    printf("circle 22 maps to itself and has no permanent cut: %s\n", fixed ? "yes" : "NO");
    puts(wrong || !fixed ? "FAILED" : "PASSED");
    return wrong || !fixed;
}
