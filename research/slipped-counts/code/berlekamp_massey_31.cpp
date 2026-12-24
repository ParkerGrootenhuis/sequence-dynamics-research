// Berlekamp-Massey modulo 2^31-1 with AVX2; reads u32 terms; stops after the length has been stable for
// `margin` terms with 2L+margin seen Usage: ./berlekamp_massey_31 TERMS.bin MARGIN   (waits for more terms if
// the file is still growing; writes TERMS.bin.poly) Written for this repository.
#include <bits/stdc++.h>
#include <immintrin.h>
#include <unistd.h>
using namespace std;
typedef uint32_t u;
typedef uint64_t U;
const U P = 2147483647;
static U rd(U x) {
    x = (x & P) + (x >> 31);
    x = (x & P) + (x >> 31);
    return x >= P ? x - P : x;
}
static U pw(U a, U e) {
    U r = 1;
    for (; e; e >>= 1, a = rd(a * a))
        if (e & 1) r = rd(r * a);
    return r;
}
static U dot(const u* a, const u* b, long n) {
    __m256i s = _mm256_setzero_si256(), lo = _mm256_set1_epi64x(0xffffffff), hs = s;
    long i = 0;
    for (; i + 8 <= n; i += 8) {
        __m256i x = _mm256_loadu_si256((const __m256i*)(a + i)),
                y = _mm256_loadu_si256((const __m256i*)(b + i));
        __m256i p = _mm256_mul_epu32(x, y),
                q = _mm256_mul_epu32(_mm256_srli_epi64(x, 32), _mm256_srli_epi64(y, 32));
        s = _mm256_add_epi64(s, _mm256_add_epi64(_mm256_and_si256(p, lo), _mm256_and_si256(q, lo)));
        hs = _mm256_add_epi64(hs, _mm256_add_epi64(_mm256_srli_epi64(p, 32), _mm256_srli_epi64(q, 32)));
    }
    U A[4], B[4];
    _mm256_storeu_si256((__m256i*)A, s);
    _mm256_storeu_si256((__m256i*)B, hs);
    U r = 0;
    for (int k = 0; k < 4; k++) {
        r += rd(A[k]);
        r += rd(rd(B[k]) * 2);
    }
    for (; i < n; i++) r += rd((U)a[i] * b[i]);
    return rd(r);
}
static void axpy(u* c, const u* b, u f, long n) {
    __m256i F = _mm256_set1_epi64x(f), M = _mm256_set1_epi64x(P);
    auto R = [&](__m256i z) {
        z = _mm256_add_epi64(_mm256_and_si256(z, M), _mm256_srli_epi64(z, 31));
        z = _mm256_add_epi64(_mm256_and_si256(z, M), _mm256_srli_epi64(z, 31));
        return z;
    };
    __m256i L = _mm256_set1_epi64x(0xffffffff);
    long i = 0;
    for (; i + 8 <= n; i += 8) {
        __m256i x = _mm256_loadu_si256((__m256i*)(c + i)), y = _mm256_loadu_si256((const __m256i*)(b + i));
        __m256i e = R(_mm256_add_epi64(_mm256_mul_epu32(y, F), _mm256_and_si256(x, L))),
                o = R(_mm256_add_epi64(_mm256_mul_epu32(_mm256_srli_epi64(y, 32), F),
                                       _mm256_srli_epi64(x, 32)));
        _mm256_storeu_si256((__m256i*)(c + i), _mm256_or_si256(e, _mm256_slli_epi64(o, 32)));
    }
    for (; i < n; i++) c[i] = rd((U)b[i] * f + c[i]);
}
int main(int c, char** v) {
    long margin = atol(v[2]);
    FILE* f = fopen(v[1], "rb");
    long cap = 4000000;
    vector<u> r(cap + 8); /* reversed terms: r[cap-1-i]=s_i */
    long have = 0;
    vector<u> C(cap / 2 + 8, 0), B(cap / 2 + 8, 0), T;
    C[0] = B[0] = 1;
    long L = 0, m = 1, Lb = 0, last = 0;
    U b = 1;
    double t0 = time(0);
    for (long i = 0; i < cap; i++) {
        while (have <= i) {
            u z;
            if (fread(&z, 4, 1, f) == 1) {
                r[cap - 1 - have] = z;
                have++;
            } else {
                clearerr(f);
                if (c > 3 && access(v[3], F_OK) == 0) {
                    fprintf(stderr, "ran out of terms at %ld, L=%ld\n", i, L);
                    return 1;
                }
                usleep(200000);
            }
        }
        U d = dot(&C[0], &r[cap - 1 - i], L + 1);
        if (!d) {
            m++;
            if (i - last > margin && i > 2 * L + margin) {
                printf("degree %ld (stable for %ld terms, %ld used)\n", L, i - last, i);
                ofstream o(string(v[1]) + ".poly");
                o << P << " " << L;
                for (long k = 0; k <= L; k++) o << " " << C[k] % P;
                o << "\n";
                return 0;
            }
            continue;
        }
        last = i;
        U q = rd(d * pw(b, P - 2));
        q = (P - q) % P;
        if (2 * L <= i) {
            T.assign(C.begin(), C.begin() + L + 1);
            axpy(&C[m], &B[0], q, Lb + 1);
            long nL = i + 1 - L;
            Lb = L;
            copy(T.begin(), T.end(), B.begin());
            L = nL;
            b = d;
            m = 1;
        } else {
            axpy(&C[m], &B[0], q, Lb + 1);
            m++;
        }
        if (i % 100000 == 0) {
            fprintf(stderr, "term %ld L %ld  %.0fs\n", i, L, time(0) - t0);
        }
    }
}
