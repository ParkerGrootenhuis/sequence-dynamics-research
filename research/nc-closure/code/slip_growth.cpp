// Growth rate of look-and-say with the count slipped S runs ahead, on a circle (no ends).  [Empirical]
//
// Usage: ./slip_growth S SEED MAXLENGTH
// Starts from 3,000 random symbols and prints S and the growth per step measured over the last 12 and
// the last 24 steps. S = -1 instead shuffles all counts at random at every step.
// data/slip_growth.txt was made with SEED = 1 and 2 and MAXLENGTH = 60000000. Written for this repository.
#include <bits/stdc++.h>
using namespace std;
typedef vector<unsigned char> V;
// circular word; count = 1 + length of the run S ahead; S = -1: counts shuffled at random (the "infinitely
// far" model)
int main(int c, char** v) {
    int S = atoi(v[1]);
    mt19937_64 g(atoi(v[2]));
    V a(3000);
    for (auto& x : a) x = 2 + g() % 3;
    vector<double> L;
    double big = atof(v[3]);
    while (a.size() < big) {
        L.push_back(a.size());
        V val, len;
        for (size_t i = 0; i < a.size();) {
            size_t j = i;
            while (j < a.size() && a[j] == a[i]) j++;
            val.push_back(a[i]);
            len.push_back(j - i);
            i = j;
        }
        if (val.size() > 1 && val[0] == val.back()) {
            len[0] += len.back();
            val.pop_back();
            len.pop_back();
        }
        size_t n = val.size();
        if (S < 0) shuffle(len.begin(), len.end(), g);
        V o(2 * n);
        for (size_t i = 0; i < n; i++) {
            o[2 * i] = 1 + len[S < 0 ? i : (i + S) % n];
            o[2 * i + 1] = val[i];
        }
        a.swap(o);
    }
    int t = L.size() - 1;
    printf("%d %.5f %.5f\n", S, pow(L[t] / L[t - 12], 1 / 12.), pow(L[t] / L[t - 24], 1 / 24.));
}
