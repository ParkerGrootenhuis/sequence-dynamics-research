// Checks a right-end certificate of ends.cpp, as check_ends.py does, in much less memory: about 20 bytes for a line.
//     g++ -O3 -fopenmp -std=c++17 -o check_right check_right.cpp;  ./check_right FILE
// A line is a core, the runs outside it as digits 0-5 (nearest first), and h; h = 1 says that the state cannot occur.
// The digits are read as a number between 0 and 1 in base 6, so a line stands for an interval: all outsides that begin like this.
// Checked: the cores are all frozen words of 2(S+1) runs; for each core the intervals fill [0, 1) without gap or overlap; every line is
// marked as impossible exactly if it is; and for every other line x and every line y that can follow it, q * lost - p + h(y) >= h(x).
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std; typedef unsigned __int128 U;
#define NEED(x) do { if (!(x)) { printf("REJECTED: %s (line %d of the checker)\n", #x, __LINE__); exit(1); } } while (0)
static const int DIGITS = 45; static U six[DIGITS + 1]; static int S, K, p, q;
struct Run { char digit, count; bool operator==(const Run& o) const { return digit == o.digit && count == o.count; } bool operator<(const Run& o) const { return digit != o.digit ? digit < o.digit : count < o.count; } };
typedef vector<Run> Row; typedef vector<Run>::const_iterator It;
static Run run_of(int x) { return {char('1' + x / 3), char(1 + x % 3)}; }
// Writes the lengths and digits as text, the length of run i+S before digit i, and reads off the runs that are complete, from digit 0 on.
static Row image(const Row& r) { string t; for (size_t i = 0; i + S < r.size(); i++) t += char('0' + r[i + S].count), t += r[i].digit; Row y; size_t i = t[0] == t[1] ? 0 : 1; while (i < t.size()) { size_t j = i; while (j < t.size() && t[j] == t[i]) j++; if (j < t.size()) y.push_back({t[i], char(j - i)}); i = j; } return y; }
static set<Row> frozen; static bool is_frozen(It a) { return frozen.count(Row(a, a + K + 1)); }
struct Core { Row word; vector<U> at; vector<int16_t> h; vector<vector<int16_t>> low; };      // at: where the intervals begin; low: minima of 16, 256, ... lines
static int least(const Core& c, size_t a, size_t b) {                                          // least h of the lines a .. b-1
    int m = 32767; size_t l = 0; auto v = [&](size_t l) -> const vector<int16_t>& { return l ? c.low[l - 1] : c.h; };
    while (a < b) { while (a < b && a % 16) m = min<int>(m, v(l)[a++]); while (a < b && b % 16) m = min<int>(m, v(l)[--b]); if (a < b) { if (l == c.low.size()) { while (a < b) m = min<int>(m, v(l)[a++]); } else a /= 16, b /= 16, l++; } } return m; }
int main(int argc, char** argv) {
    six[0] = 1; for (int i = 1; i <= DIGITS; i++) six[i] = six[i - 1] * 6; FILE* f = argc == 2 ? fopen(argv[1], "r") : nullptr; NEED(f); char side[16]; NEED(fscanf(f, "%d %15s %d %d\n", &S, side, &p, &q) == 4); NEED(string(side) == "right" && S >= 0 && S <= 6 && q > 0); K = S + 1;
    // frozen windows of S+2 runs: the first run stays, nothing new follows it, and they can be continued for ever both ways
    { vector<Row> w{{}}; for (int i = 0; i <= K; i++) { vector<Row> z; for (auto& a : w) for (int x = 0; x < 9; x++) if (a.empty() || a.back().digit != run_of(x).digit) z.push_back(a), z.back().push_back(run_of(x)); w.swap(z); }
      for (auto& a : w) if (image(a) == Row(1, a[0])) frozen.insert(a); for (;;) { set<Row> begin, end, keep; for (auto& a : frozen) begin.insert(Row(a.begin(), a.end() - 1)), end.insert(Row(a.begin() + 1, a.end())); for (auto& a : frozen) if (begin.count(Row(a.begin() + 1, a.end())) && end.count(Row(a.begin(), a.end() - 1))) keep.insert(a); if (keep.size() == frozen.size()) break; frozen.swap(keep); } }
    set<Row> words; for (auto& a : frozen) words.insert(Row(a.begin(), a.end() - 1)); for (int i = 0; i < K; i++) { set<Row> z; for (auto a : words) { a.push_back({}); for (int x = 0; x < 9; x++) { a.back() = run_of(x); if (is_frozen(a.end() - K - 1)) z.insert(a); } } words.swap(z); }
    vector<Core> core; map<Row, int> number; for (auto& a : words) number[a] = core.size(), core.push_back({a, {}, {}, {}}); map<Row, vector<int>> ending; for (size_t c = 0; c < core.size(); c++) for (int i = 0; i < 2 * K; i++) ending[Row(core[c].word.begin() + i, core[c].word.end())].push_back(c);
    long lines = 0, can = 0; int low = 0; static char a[256], b[256]; int h; string last; int c = -1; vector<vector<uint8_t>> len(core.size());
    while (fscanf(f, "%255s %255s %d\n", a, b, &h) == 3) { if (last != a) { last = a; Row w; for (char x : last) { NEED(x >= '0' && x <= '8'); w.push_back(run_of(x - '0')); } NEED(number.count(w)); c = number[w]; } U z = 0; int n = 0; for (char* x = b; *x; x++, n++) { NEED(*x >= '0' && *x <= '5' && n < DIGITS); z += U(*x - '0') * six[DIGITS - 1 - n]; } NEED(h <= 1 && h > -32000); core[c].at.push_back(z); core[c].h.push_back(h); len[c].push_back(n); lines++; low = min(low, h); }
    NEED(feof(f)); fclose(f);
    for (size_t c = 0; c < core.size(); c++) { Core& o = core[c]; size_t n = o.at.size(); NEED(n > 0); vector<uint32_t> s(n); for (size_t i = 0; i < n; i++) s[i] = i; sort(s.begin(), s.end(), [&](uint32_t x, uint32_t y) { return o.at[x] < o.at[y]; }); U next = 0; vector<U> at(n); vector<int16_t> hh(n); vector<uint8_t> l(n); for (size_t i = 0; i < n; i++) { at[i] = o.at[s[i]]; hh[i] = o.h[s[i]]; l[i] = len[c][s[i]]; NEED(at[i] == next); next += six[DIGITS - l[i]]; } NEED(next == six[DIGITS]); o.at.swap(at); o.h.swap(hh); len[c].swap(l);
        const vector<int16_t>* v = &o.h; vector<vector<int16_t>> up; while (v->size() > 16) { vector<int16_t> m((v->size() + 15) / 16, 32767); for (size_t i = 0; i < v->size(); i++) m[i / 16] = min(m[i / 16], (*v)[i]); up.push_back(m); v = &up.back(); } o.low.swap(up); }
    #pragma omp parallel for schedule(dynamic) reduction(+ : can)
    for (size_t c = 0; c < core.size(); c++) { const Core& o = core[c]; Row r, y; for (size_t i = 0; i < o.at.size(); i++) { r = o.word; U z = o.at[i]; for (int j = 0; j < len[c][i]; j++) { int x = int(z / six[DIGITS - 1 - j]); z %= six[DIGITS - 1 - j]; r.push_back({char('1' + (r.back().digit - '1' + 1 + x / 3) % 3), char(1 + x % 3)}); }
            NEED(r.size() > o.word.size()); bool cannot = is_frozen(r.begin() + K); NEED(cannot == (o.h[i] == 1)); if (cannot) continue; can++; y = image(r); for (int j = 0; j < K; j++) NEED(y[j] == r[j]); size_t e = K; for (;; e++) { NEED(e < y.size()); if (!is_frozen(y.begin() + e - K)) break; }      // e runs are left
            NEED(e <= o.word.size()); U from = 0, wide = six[DIGITS]; for (size_t j = e; j < y.size() && j - e < size_t(DIGITS); j++) { int x = (y[j].digit - y[j - 1].digit + 2) % 3 * 3 + y[j].count - 1; NEED(x >= 0 && x < 6); wide = six[DIGITS - 1 - (j - e)]; from += U(x) * wide; }
            auto it = ending.find(Row(y.begin(), y.begin() + e)); NEED(it != ending.end()); int value = q * int(o.word.size() - e) - p; for (int d : it->second) { const Core& t = core[d]; size_t u = upper_bound(t.at.begin(), t.at.end(), from) - t.at.begin() - 1, w = lower_bound(t.at.begin() + u + 1, t.at.end(), from + wide) - t.at.begin(); 
                for (; u < w && t.h[u] == 1; u++) {} if (u == w) continue; NEED(value + least(t, u, w) >= o.h[i]); } } }
    printf("S=%d right: %ld lines checked, %ld can occur. In T steps the right end loses at least (%d T - %d)/%d runs\n", S, lines, can, p, -low, q); }
