"""The shortest recurrence of a long list of word lengths, on a graphics card. Made for slip 3 on a circle.

Usage: python3 circle_recurrence_gpu.py PACKED.npz [TERMS]     (needs torch and numpy; TERMS defaults to 1,240,500)
PACKED is written by pack_graph.py. Part 1 computes the lengths modulo a prime, leaving out the first 400 steps; part 2 finds
the shortest recurrence. TERMS must be more than twice its degree. Part 1 saves its progress beside PACKED, so it can be
stopped and started again. Written for this repository.
"""
import os
import sys
import time

import numpy as np
import torch

source = sys.argv[1]
TERMS = int(sys.argv[2]) if len(sys.argv) > 2 else 1_240_500
P = int(np.load(source)["prime"]) if "prime" in np.load(source) else 2147483647
SKIP = 400                                   # leave out the first steps, before the word has settled
tag = os.path.splitext(source)[0]
dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("running on", torch.cuda.get_device_name(0) if dev.type == "cuda" else "the processor", flush=True)
if dev.type == "cpu" and TERMS > 100_000:
    print("(no graphics card found: this will be slow)", flush=True)


def lengths():
    z = np.load(source)
    sizes = z["sizes"].tolist()
    cut = np.r_[0, np.cumsum(sizes)]
    child, weight = z["child"], z["weight"]
    n = sizes[0]
    LEVELS = min(4, len(sizes))              # first four children by plain look-up, the rest as a list
    idx = [torch.tensor(child[cut[j]:cut[j + 1]].astype(np.int64), device=dev) for j in range(LEVELS)]
    rows, extra = [], []
    for j in range(len(sizes)):
        c, w = child[cut[j]:cut[j + 1]], weight[cut[j]:cut[j + 1]]
        r = np.arange(len(c))
        if j >= LEVELS:
            rows.append(r); extra.append(c)
        for k in range(2, int(w.max(initial=1)) + 1):   # a child that occurs twice is listed again
            rows.append(r[w >= k]); extra.append(c[w >= k])
    rows = torch.tensor(np.concatenate(rows).astype(np.int64), device=dev)
    extra = torch.tensor(np.concatenate(extra).astype(np.int64), device=dev)
    start, check = int(z["start"]), torch.tensor(z["check"].astype(np.int64))
    x = torch.tensor(z["length"].astype(np.int64), device=dev)
    s = torch.zeros(TERMS, dtype=torch.int64, device=dev)
    begin, saved = 0, tag + "_progress.pt"
    if os.path.exists(saved):
        d = torch.load(saved, map_location=dev)
        if d["s"].numel() == TERMS:
            x, s, begin = d["x"], d["s"], d["t"]
            print("continuing at step", begin, flush=True)
    t0 = time.time()
    for t in range(begin, TERMS):
        s[t] = x[start]
        y = x[idx[0]]
        for j in range(1, LEVELS):
            y[:sizes[j]] += x[idx[j]]
        y.index_add_(0, rows, x[extra])
        x = (y & P) + (y >> 31) if P == 2147483647 else y % P
        if t + 1 == len(check):
            ok = bool(((s[:len(check)] % P).cpu() == check % P).all())
            print("first", len(check), "lengths agree with the separate program:", ok, flush=True)
            if not ok:
                sys.exit("STOP: they should agree. ")
        if (t + 1) % 50_000 == 0:
            if dev.type == "cuda":
                torch.cuda.synchronize()
            left = (time.time() - t0) / (t + 1 - begin) * (TERMS - t - 1) / 60
            print(f"  part 1: {t + 1:,} of {TERMS:,} steps, about {left:.0f} min left", flush=True)
            torch.save({"x": x, "s": s, "t": t + 1}, saved)
    return s % P


def shortest_recurrence(s):
    """Berlekamp-Massey. Returns its length L, its coefficients, and how many further terms confirmed it."""
    N = s.numel()
    r = torch.flip(s, [0])                   # so that s[t], s[t-1], ... are neighbours
    C = torch.zeros(N // 2 + 5000, dtype=torch.int64, device=dev); C[0] = 1
    B, lb = C.clone(), 1                     # lb: how many entries of B are in use
    L, m, b, last, t0 = 0, 1, 1, 0, time.time()
    for t in range(N):
        a = N - 1 - t
        d = int((C[:L + 1] * r[a:a + L + 1] % P).sum() % P)
        if (t + 1) % 50_000 == 0:
            share = ((t + 1) / N) ** 2
            print(f"  part 2: {t + 1:,} of {N:,} terms, recurrence length {L:,}, at most {(time.time() - t0) * (1 / share - 1) / 60:.0f} min left", flush=True)
        if d == 0:
            m += 1
            continue
        last = t
        q = P - d * pow(b, -1, P) % P
        if m + lb > C.numel():
            return L, C[:L + 1], 0           # no short recurrence
        if 2 * L <= t:
            old, used = C.clone(), L + 1
            C[m:m + lb] = (C[m:m + lb] + q * B[:lb]) % P
            B, lb, b, L, m = old, used, d, t + 1 - L, 1
        else:
            C[m:m + lb] = (C[m:m + lb] + q * B[:lb]) % P
            m += 1
    return L, C[:L + 1], N - 1 - last


def cyclotomic_factors(c):
    """Orders up to 400 whose cyclotomic polynomial divides the recurrence polynomial."""
    phi, found = {}, []
    for n in range(1, 401):
        p = [-1] + [0] * (n - 1) + [1]
        for d in range(1, n):
            if n % d == 0:
                q = [0] * (len(p) - len(phi[d]) + 1)
                for i in range(len(q) - 1, -1, -1):
                    q[i] = p[i + len(phi[d]) - 1]
                    for j, v in enumerate(phi[d]):
                        p[i + j] -= q[i] * v
                p = q
        phi[n] = p
        f = np.concatenate([c, np.zeros(-len(c) % n, dtype=np.int64)]).reshape(-1, n)
        f = [int(v) for v in (f.sum(axis=0) % P)]
        k = len(p) - 1
        for i in range(n - 1, k - 1, -1):
            v = f[i]
            if v:
                for j in range(k + 1):
                    f[i - k + j] = (f[i - k + j] - v * p[j]) % P
        if not any(f[:k]):
            found.append(n)
    return found


s = lengths()
L, C, margin = shortest_recurrence(s[SKIP:])
c = C.cpu().numpy()
np.savez_compressed(tag + "_recurrence.npz", recurrence=c.astype(np.uint32))
print()
print("RESULT: recurrence degree", L, "for", os.path.basename(source), "modulo", P)
print("        confirmed by", margin, "further terms (0 or a few would mean: not found)")
print("        last coefficient is not zero:", bool(c[-1] % P))
print("        cyclotomic factors of order up to 400:", cyclotomic_factors(c) or "none")
