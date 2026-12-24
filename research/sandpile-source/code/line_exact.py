#!/usr/bin/env python3
"""Exact arrival times on a line: whole-number checks for LINE_EXACT.md. Standard library only, a few seconds.

sign_lemma(511) is part of the proof. Everything else is a test. Based on the script in issue 66.
"""
from decimal import Decimal, getcontext
from math import isqrt, log


def nearest(p):                                     # nearest whole number to p / sqrt(2)
    return (isqrt(2 * p * p) + 1) // 2


def gap(n):
    p = 2 * n - 1
    k = nearest(p)
    if n > 1 and abs(p * p - 2 * k * k) == 1:
        return 2 * (p - k)
    return 2 * (p - isqrt(p * p // 2)) - 1


def sign_lemma(limit):
    a = 0
    for n in range(1, limit + 1):
        a += gap(n)
        p = 2 * n + 1
        below = isqrt(p * p // 2)
        for m in (below, below + 1):
            f = a - n * (n - 1) // 2 - (m - n) * (m - n + 1) // 2
            h = p * p - 2 * m * m
            assert f == 0 if abs(h) == 1 else f * h > 0, (n, m)
    print("sign lemma holds for n up to", limit)


def race(limit):
    left = right = b = 0
    for n in range(1, limit):
        while right + n - 1 - left - 2 * b > 0:
            left += 2 * b + 2
            b += 1
        old = right
        if right + n - 1 - left - 2 * b == 0:
            left += 2 * b + 1
            right += 2 * (n - b)
        else:
            right += 2 * (n - b) + 1
            b -= 1
        assert right - old == gap(n + 1), n
    print("race agrees with the formula up to distance", limit, "- arrival at step", right + 1)


def bit_by_bit(limit):
    """Grains, walkers and the description of part 2, compared at every step."""
    height, bit = [0] * (limit + 3), [0] * (limit + 3)
    x, y, reach, t, last = 0, 1, 0, 0, 0
    left = right = b = 0
    target = 1
    while reach < limit:
        top = [1] + [int(z >= 2) for z in height[1:]]
        assert all(top[i] == (i <= x or (i < y and (i - x) % 2 == 0)) for i in range(1, len(height)))
        assert bit[1:] == [z % 2 for z in height[1:]]
        while t >= min(left + b + 1, right + target - b):
            u, v = left + b + 1, right + target - b
            if u < v:
                left, b = left + 2 * b + 2, b + 1
            elif u > v:
                right, b, target = right + 2 * (target - b) + 1, b - 1, target + 1
            else:
                left, right, target = left + 2 * b + 1, right + 2 * (target - b), target + 1
        assert (x, y) == (abs(t - left), target - abs(t - right)) and x <= b < y
        for i in range(1, limit + 2):
            one = x < i <= b or (i == x and t >= left) or (i == y and t < right) or y < i <= target - (t <= right)
            assert one == bool(bit[i])
        moves = [i + 1 if i == 0 or bit[i] else i - 1 for i in (x, y)]
        for i in (x, y):
            if i:
                bit[i] ^= 1
        x, y = sorted(moves)
        height = [0] + [height[i] + top[i - 1] + top[i + 1] - 2 * top[i] for i in range(1, len(height) - 1)] + [0]
        t += 1
        if height[reach + 1]:
            reach += 1
            assert t - last == gap(reach)
            last = t
    print("grains, walkers and bits agree up to distance", limit)


def stacks(steps, size=120):
    """Durand-Lose's pile: one grain a step on the first stack. Its height differences are our grains."""
    stack, grains = [0] * (size + 2), [0] * (size + 2)
    for _ in range(steps):
        f = [1] + [int(stack[i] - stack[i + 1] >= 2) for i in range(1, size + 1)]
        g = [1] + [int(grains[i] >= 2) for i in range(1, size + 1)] + [0]
        for i in range(1, size + 1):
            stack[i] += f[i - 1] - f[i]
        grains = [0] + [grains[i] + g[i - 1] - 2 * g[i] + g[i + 1] for i in range(1, size + 1)] + [0]
        assert all(stack[i] - stack[i + 1] == grains[i] for i in range(1, size))
    print("sorted stacks and grains are the same system for", steps, "steps")


def z(i):                                           # floor(alpha i + beta)
    p = 2 * i - 1
    return isqrt(p * p // 2) + 1 - i


TIES = []
_p, _q = 3, 2
while _p < 10**60:
    TIES.append((_p + 1) // 2)
    _p, _q = _p + 2 * _q, _p + _q


def parity(n):
    return sum(h <= n for h in TIES) % 2


def arrival(n):
    """a(n) by reciprocity, in about log n steps."""
    total, sign = 0, 1
    while n:
        u = z(n)
        total += sign * (n * n - 2 * n * u + 3 * u * u + parity(n) + parity(u))
        n, sign = u, -sign
    return total


def errors():
    getcontext().prec = 130
    root2 = Decimal(2).sqrt()
    a = 0
    half_sum = Decimal(0)
    for n in range(1, 20001):
        a += gap(n)
        assert a == arrival(n)
        p = 2 * n - 1
        half_sum += p / root2 - isqrt(p * p // 2) - Decimal("0.5")
        assert abs(a - (2 - root2) * n * n - 2 * half_sum - parity(n)) < Decimal(10) ** -100
        assert abs(a - (2 - root2) * n * n) <= 4 * (1 + log(n, 2))
    print("reciprocity and the sum of fractional parts agree with the formula up to 20000")
    n, limit = 10, 1 / (4 * log(1 + 2**0.5))
    for i in range(130):
        if i in (1, 2, 128, 129):
            e = float(arrival(n) - (2 - root2) * n * n)
            print(f"  part 5, i = {i}: n has {len(str(n))} digits, error {e:.4f}, error / ln n {e / log(n):.5f}")
            if i > 100:
                assert abs(abs(e) / log(n) - limit) < 0.013 and (e > 0) == (i % 2 == 1)
        bigger = 2 * n + z(n) + (1 if i % 2 == 0 else 0)
        assert z(bigger) == n
        n = bigger
    print(f"  limit {limit:.5f};  a(10^18) = {arrival(10**18)}")


if __name__ == "__main__":
    sign_lemma(511)
    sign_lemma(20000)
    race(200000)
    bit_by_bit(60)
    stacks(3000)
    errors()
    print("PASSED")
