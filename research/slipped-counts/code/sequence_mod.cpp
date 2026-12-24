// lengths of the dominant component modulo 2^31-1: writes s_t (u32) to a file; states renumbered in
// depth-first order for speed Usage: ./sequence_mod IN TERMS OUT.bin 3   (3 = fastest state ordering; written
// for speed: 2 threads) Written for this repository.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint32_t u;
typedef uint64_t U;
const U P = 2147483647;
int main(int c, char** v) {
    FILE* f = fopen(v[1], "r");
    long T = atol(v[2]);
    int n, m;
    fscanf(f, "%d %d", &n, &m);
    vector<int> a(m), b(m), w(m), st(n + 1, 0);
    for (int i = 0; i < m; i++) {
        fscanf(f, "%d %d %d", &a[i], &b[i], &w[i]);
        st[a[i] + 1]++;
    }
    for (int i = 0; i < n; i++) st[i + 1] += st[i];
    vector<int> E(m), C(m), pos(st.begin(), st.end() - 1);
    for (int i = 0; i < m; i++) {
        E[pos[a[i]]] = b[i];
        C[pos[a[i]]++] = w[i];
    }
    vector<u> W(n);
    for (auto& x : W) fscanf(f, "%u", &x);
    int mode = c > 4 ? atoi(v[4]) : 0;
    vector<int> id(n, -1), ord;
    ord.reserve(n);
    vector<int> sk;
    if (mode == 1) {
        vector<int> q{0};
        id[0] = 0;
        ord.push_back(0);
        for (size_t h = 0; h < ord.size(); h++) {
            int x = ord[h];
            for (int e = st[x]; e < st[x + 1]; e++)
                if (id[E[e]] < 0) {
                    id[E[e]] = ord.size();
                    ord.push_back(E[e]);
                }
        }
    }
    if (mode == 2)
        for (int i = 0; i < n; i++) {
            id[i] = i;
            ord.push_back(i);
        }
    if (mode == 3) {
        vector<vector<int>> R(n);
        for (int i = 0; i < n; i++)
            for (int e = st[i]; e < st[i + 1]; e++) R[E[e]].push_back(i);
        id[0] = 0;
        ord.push_back(0);
        for (size_t h = 0; h < ord.size(); h++) {
            int x = ord[h];
            for (int y : R[x])
                if (id[y] < 0) {
                    id[y] = ord.size();
                    ord.push_back(y);
                }
            for (int e = st[x]; e < st[x + 1]; e++)
                if (id[E[e]] < 0) {
                    id[E[e]] = ord.size();
                    ord.push_back(E[e]);
                }
        }
    }
    for (int r = 0; r < n; r++) {
        sk.push_back(r);
        while (sk.size()) {
            int x = sk.back();
            sk.pop_back();
            if (id[x] >= 0) continue;
            id[x] = ord.size();
            ord.push_back(x);
            for (int e = st[x + 1] - 1; e >= st[x]; e--)
                if (id[E[e]] < 0) sk.push_back(E[e]);
        }
    }
    // runs of consecutive single children (i -> i+1) become block copies; the rest are explicit sums (weights
    // expanded)
    struct Seg {
        int d, s, l;
    };
    vector<Seg> sg;
    vector<int> row, rs{0}, to;
    for (int i = 0; i < n; i++) {
        int x = ord[i];
        if (st[x + 1] - st[x] == 1 && C[st[x]] == 1) {
            int y = id[E[st[x]]];
            if (sg.size() && sg.back().d + sg.back().l == i && sg.back().s + sg.back().l == y)
                sg.back().l++;
            else
                sg.push_back({i, y, 1});
        } else {
            row.push_back(i);
            for (int e = st[x]; e < st[x + 1]; e++)
                for (int q = 0; q < C[e]; q++) to.push_back(id[E[e]]);
            rs.push_back(to.size());
        }
    }
    fprintf(stderr, "n %d copy segments %zu branch states %zu terms %zu\n", n, sg.size(), row.size(),
            to.size());
    vector<u> x(n), y(n);
    for (int i = 0; i < n; i++) x[id[i]] = W[i];
    FILE* g = fopen(v[3], "wb");
    vector<u> buf;
    double t0 = omp_get_wtime();
    int R = row.size(), S = sg.size();
// balance the two threads
#pragma omp parallel
    for (long t = 0; t < T; t++) {
#pragma omp single
        {
            buf.push_back(x[0]);
            if (buf.size() == 4096 || t == T - 1) {
                fwrite(buf.data(), 4, buf.size(), g);
                fflush(g);
                buf.clear();
            }
            if (t == 1000) fprintf(stderr, "%.3f ms per step\n", (omp_get_wtime() - t0));
        }
#pragma omp for schedule(static) nowait
        for (int i = 0; i < S; i++) {
            const Seg& s = sg[i];
            if (s.l < 16)
                for (int k = 0; k < s.l; k++) y[s.d + k] = x[s.s + k];
            else
                memcpy(&y[s.d], &x[s.s], 4 * s.l);
        }
#pragma omp for schedule(static)
        for (int i = 0; i < R; i++) {
            U z = 0;
            for (int e = rs[i]; e < rs[i + 1]; e++) z += x[to[e]];
            z = (z & P) + (z >> 31);
            if (z >= P) z -= P;
            y[row[i]] = z;
        }
#pragma omp single
        x.swap(y);
    }
}
