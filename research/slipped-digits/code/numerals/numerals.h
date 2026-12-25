// Ways to write a count n >= 1, as symbols 0, 1, 2, ...
#pragma once
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
typedef std::vector<int> Digits;
inline Digits numeral(const std::string& s, int n) {
    Digits d;  // least important symbol first, turned round at the end
    auto positional = [&](int b) {  // b may be negative
        for (int x = n; x;) {
            int r = x % b;
            x /= b;
            if (r < 0) r += std::abs(b), x += 1;
            d.push_back(r);
        }
    };
    if (s == "decimal") positional(10);
    else if (s == "binary") positional(2);
    else if (s == "ternary") positional(3);
    else if (s == "negabinary") positional(-2);
    else if (s == "negaternary") positional(-3);
    else if (s == "backwards2" || s == "backwards3") { positional(s.back() - '0'); return d; }
    else if (s == "gray") { n ^= n >> 1; positional(2); }
    else if (s == "bijective2") for (int x = n; x;) { int r = x % 2 ? 1 : 2; d.push_back(r); x = (x - r) / 2; }
    else if (s == "balanced3") for (int x = n; x;) { int r = x % 3; d.push_back(r); x = (x + 1) / 3; }  // 2 stands for -1
    else if (s == "factorial") for (int x = n, k = 2; x; k++) d.push_back(x % k), x /= k;
    else if (s == "fibonacci") {
        std::vector<int> f{1, 2};
        while (f.back() <= n) f.push_back(f[f.size() - 1] + f[f.size() - 2]);
        bool on = false;
        for (int i = f.size() - 1; i >= 0; i--) {
            if (f[i] <= n) n -= f[i], on = true, d.push_back(1);
            else if (on) d.push_back(0);
        }
        return d;
    } else if (s == "doubled") { positional(10); std::reverse(d.begin(), d.end()); Digits e = d; e.insert(e.end(), d.begin(), d.end()); return e; }
    else { puts("unknown numeral system"); exit(2); }
    std::reverse(d.begin(), d.end());
    return d;
}
inline Digits start_word(const std::string& s, int slip) {
    if (s == "bijective2") return slip % 2 ? Digits{1, 2, 2} : Digits{1, 2};
    if (s == "binary" || s == "negabinary" || s == "backwards2" || s == "gray" || s == "fibonacci") return {1, 0, 0};
    return {1, 0, 2};
}