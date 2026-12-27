// FEW_INSERTIONS.md: candidates for a pair of rows with few insertions.   g++ -O3 -fopenmp -std=c++20
//   ./few_insertions V0 G FROM TO     (also V0 G S, for one slip)
// Rows A and B make each other, have the digit V0 at place 0 and the same lengths at the places 1 to S, and insert a run behind
// place 0.  The first S lengths force the rest.  All choices with at most G lone counts in the groups 1 to 3S of both texts
// together are followed.  Does one get to place 3S without a group of length 3 that starts at a digit?
// A choice is dropped early if the groups S + 1, S + 2, ... , whose lengths are known by then, already break this.  Their kind
// (starts at a count, or at a digit) depends on where the group S + 1 starts, so both are tried and compared at the end.
#include <omp.h>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <memory>
#include <set>
#include <vector>
const int M = 16000;

struct Search {
  int S, G;
  signed char v[2][M], c[2][M];  // digits of row x; c[x][i] = length of row x at place S + i, the count before digit i
  int slot[2], next[2], lone;    // text of row x: next slot (2i-2: count i, 2i-1: digit i) and next group
  long candidates, reach;
  int furthest;
  bool crossing;

  // cut the next group of the text of row x, with length L.  It is the run at that place in the other row.
  bool cut(int x, int L) {
    int p = next[x], s = slot[x], i = s / 2 + 1, d;
    if (s & 1) {
      if (L == 3) return false;
      d = v[x][i];
      if (L == 2) c[x][i + 1] = d;
    } else if (L == 1) {
      d = 6 - v[x][i - 1] - v[x][i];
      c[x][i] = d;
      lone++;
    } else {
      d = v[x][i];
      c[x][i] = d;
      if (L == 3) c[x][i + 1] = d;
    }
    v[1 - x][p] = d;
    slot[x] = s + L;
    next[x] = p + 1;
    return true;
  }

  void follow() {  // the groups 1 to S are cut; go on to place 3S
    candidates++;
    int s0 = slot[0], s1 = slot[1], l0 = lone;
    for (;;) {
      if (lone > G) break;  // before the place is counted (found by ChatGPT)
      int done = std::min(next[0], next[1]) - 1;
      furthest = std::max(furthest, done);
      if (done >= 3 * S) { reach++; break; }
      int x = next[0] <= next[1] ? 0 : 1;
      bool moved = false, broken = false;
      for (int z = 0; z < 2 && !moved; z++) {
        int y = x ^ z;
        if (next[y] > 3 * S) continue;
        int L = c[1 - y][next[y] - S];
        if (!L || !v[y][slot[y] / 2 + 1]) continue;
        moved = true;
        broken = !cut(y, L);
      }
      if (broken) break;
      if (!moved) { crossing = true; break; }
    }
    for (int x = 0; x < 2; x++) {  // clean up
      int s = x ? s1 : s0;
      for (int i = s / 2 + 1 + (s & 1); i <= slot[x] / 2 + 3; i++) c[x][i] = 0;
      for (int p = S + 1; p < next[x]; p++) v[1 - x][p] = 0;
    }
    slot[0] = s0, slot[1] = s1, next[0] = next[1] = S + 1, lone = l0;
  }

  // start: kind of the group S + 1.  kA, kB: kind of the group S + used + 1.  further: lone counts there so far
  void choose(int start, int kA, int kB, int used, int further) {
    int p = next[0], known = (slot[0] + 1) / 2;
    while (used < known) {
      used++;
      int a = c[1][used], b = c[0][used];
      if ((a == 3 && kA) || (b == 3 && kB)) return;
      further += (a == 1 && !kA) + (b == 1 && !kB);
      kA ^= a & 1, kB ^= b & 1;
    }
    if (lone + further > G) return;
    if (p > S) {
      if ((slot[0] & 1) == start) follow();
      return;
    }
    int s0 = slot[0], s1 = slot[1], l0 = lone, a = s0 / 2 + 1, b = s1 / 2 + 1;
    signed char old[4] = {c[0][a], c[0][a + 1], c[1][b], c[1][b + 1]};
    for (int L = 1; L <= 3; L++) {
      if (cut(0, L) && cut(1, L)) choose(start, kA, kB, used, further);
      slot[0] = s0, slot[1] = s1, next[0] = next[1] = p, lone = l0;
      c[0][a] = old[0], c[0][a + 1] = old[1], c[1][b] = old[2], c[1][b + 1] = old[3];
      v[0][p] = v[1][p] = 0;
    }
  }

  void run(int v0, int slip, int cap) {
    memset(this, 0, sizeof *this);
    S = slip, G = cap;
    int a = v0 == 1 ? 2 : 1, b = 6 - v0 - a;
    v[0][0] = v[1][0] = v0;
    c[0][1] = v[1][1] = a, c[1][1] = v[0][1] = b;  // the first count stands alone in both texts
    slot[0] = slot[1] = 1, next[0] = next[1] = 2, lone = 2;
    choose(0, 0, 0, 0, 0);
    choose(1, 1, 1, 0, 0);
  }
};

int main(int n, char** w) {
  int v0 = atoi(w[1]), G = atoi(w[2]), from = atoi(w[3]), to = n > 4 ? atoi(w[4]) : from;
  if (3 * to + 100 > M) return 1;
  long candidates = 0, reach = 0, crossings = 0;
  int last = 0;
  std::map<int, std::set<int>> past;  // S mod 6 -> furthest place minus 2S
#pragma omp parallel
  {
    auto t = std::make_unique<Search>();
#pragma omp for schedule(dynamic, 1)
    for (int S = to; S >= from; S--) {
      t->run(v0, S, G);
#pragma omp critical
      {
        candidates += t->candidates, reach += t->reach, crossings += t->crossing;
        past[S % 6].insert(t->furthest - 2 * S);
        last = t->furthest;
      }
    }
  }
  if (from == to) {
    printf("digit %d, cap %d, S = %d: furthest place %d, %ld get to 3S\n", v0, G, from, last, reach);
  } else {
    printf("digit %d, cap %d, S = %d to %d: %ld candidates, %ld get to 3S, %ld crossings\n", v0, G, from, to, candidates, reach, crossings);
    printf("   furthest place, minus 2S, for S mod 6 =");
    for (auto& e : past) {
      printf(" %d:", e.first);
      for (int d : e.second) printf(" %d", d);
      printf(e.first < 5 ? "," : "\n");
    }
  }
  return crossings > 0;
}
