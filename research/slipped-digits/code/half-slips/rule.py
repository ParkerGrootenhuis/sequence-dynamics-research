"""Slipped look-and-say in which every run x has its own whole-number slip s(x). Needs numpy.

Count x is written at time x and digit x at time x + s(x) + 1/2, in order of time, ties in order of x.
"""
import numpy as np
from fractions import Fraction


def runs(w, circle=False):
    """counts and digits of the runs"""
    w = np.asarray(w, dtype=np.int8)
    n = len(w)
    b = np.flatnonzero(w[1:] != w[:-1]) + 1
    if circle:
        if n > 1 and w[0] != w[-1]:
            b = np.concatenate(([0], b))
        if len(b) == 0:
            return np.array([n]), w[:1]
        return np.diff(np.concatenate((b, [b[0] + n]))), w[b]
    b = np.concatenate(([0], b))
    return np.diff(np.concatenate((b, [n]))), w[b]


def pattern(R, alpha, off=0):
    """the slips floor((x+1) alpha) - floor(x alpha), for x = off, ..., off+R-1"""
    a = Fraction(alpha)
    x = np.arange(off, off + R + 1, dtype=np.int64)
    return np.diff((x * a.numerator) // a.denominator)


def write(c, d, s, circle=False):
    R = len(c)
    x = np.arange(R, dtype=np.int64)
    k = x + s                                    # digit x comes right after the count at time k
    if circle:
        turn = k // R
        k = k - turn * R
        o = np.lexsort((x - turn * R, k))
    else:
        o = np.argsort(k, kind="stable")
    pos = np.arange(R) + np.clip(k[o] + 1, 0, R)
    out = np.empty(2 * R, dtype=np.int8)
    m = np.ones(2 * R, bool)
    m[pos] = False
    out[pos] = d[o]
    out[m] = np.minimum(c, 120)
    return out


def step(w, alpha, circle=False, off=0):
    c, d = runs(w, circle)
    return write(c, d, pattern(len(c), alpha, off), circle)