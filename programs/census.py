# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""Look-alike resistor networks: same number of wires, same conductance between the ports, same list of single-wire losses.
Can their worst two-wire losses differ?  All two-connected (or all connected) graphs on n nodes with m unit wires, every pair of ports.
The definitions are in definitions.txt.

Whole numbers only.  With t(X) the number of spanning trees of X, G the graph and H the graph with its two ports joined:
    conductance = t(G) / t(H),   after cutting e: t(G-e) / t(H-e),   after cutting e and f: t(G-e-f) / t(H-e-f).
All of these come from one integer inverse per graph:  t(G-e-f) = (a_e a_f - T_ef^2) / t(G), and the same for H, where every division is exact.

usage: python census.py NODES [WIRES]             two-connected graphs.  NODES 5 to 10; ten nodes need one number of wires at a time (10 to 45) and up to 6 GB
       python census.py NODES WIRES connected     all connected graphs, WIRES 0 for any number.  Needs numpy and numba
prints the counts and writes census_NODES_WIRES.json with up to 200 pairs of every kind
"""
import json
import sys
import time
from fractions import Fraction
from math import comb

import numpy as np
from numba import njit, prange

U = np.uint64
K1, K2, K3, K4 = U(0x9E3779B97F4A7C15), U(0xBF58476D1CE4E5B9), U(0x94D049BB133111EB), U(0xD6E8FEB86659FD93)


# ---- numbers to fingerprints ----
@njit(cache=True, inline='always')
def scramble(x):
    x = (x ^ (x >> U(30))) * K2
    x = (x ^ (x >> U(27))) * K3
    return x ^ (x >> U(31))


@njit(cache=True, inline='always')
def mix(a, b, salt):
    """Fingerprint of an ordered pair of whole numbers."""
    return scramble(scramble(U(a) * K1 + salt) ^ (U(b) * K4 + salt))


@njit(cache=True, inline='always')
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# ---- graphs, one per isomorphism class ----
@njit(cache=True)
def canonical(adj, n):
    """Largest row-by-row code over all labellings that respect refined vertex colours."""
    c = np.zeros(n, U)
    for v in range(n):
        for w in range(n):
            c[v] += U(adj[v] >> w & 1)
    d = np.zeros(n, U)
    for _ in range(4):
        for v in range(n):
            s = U(0)
            for w in range(n):
                if adj[v] >> w & 1:
                    s += scramble(c[w] + K1)
            d[v] = scramble(c[v] * K3 ^ s)
        c[:] = d
    cell = np.sort(c)
    best = np.full(n, -1, np.int64)
    place, nxt = np.zeros(n, np.int64), np.zeros(n + 1, np.int64)
    used, pos = 0, 0
    while pos >= 0:
        if pos == n:
            pos -= 1
            used ^= 1 << place[pos]
            continue
        v, hit = nxt[pos], False
        while v < n:
            if not used >> v & 1 and c[v] == cell[pos]:
                row = 0
                for q in range(pos):
                    row = 2 * row + (adj[v] >> place[q] & 1)
                if row > best[pos]:
                    best[pos] = row
                    best[pos + 1:] = -1
                    hit = True
                elif row == best[pos]:
                    hit = True
                if hit:
                    break
            v += 1
        if hit:
            place[pos], nxt[pos] = v, v + 1
            used |= 1 << v
            pos += 1
            nxt[pos] = 0
        else:
            pos -= 1
            if pos >= 0:
                used ^= 1 << place[pos]
    x = 0
    for p in range(1, n):
        x = x << p | best[p]
    return x


@njit(cache=True)
def unpack(x, n, adj):
    adj[:] = 0
    for p in range(n - 1, 0, -1):
        for q in range(p - 1, -1, -1):
            if x & 1:
                adj[p] |= 1 << q
                adj[q] |= 1 << p
            x >>= 1


@njit(cache=True)
def bits(x):
    k = 0
    while x:
        x &= x - 1
        k += 1
    return k


@njit(cache=True)
def whole(adj, allowed):
    """Is the graph on the allowed vertices in one piece?"""
    seen = allowed & -allowed
    while True:
        new = seen
        for v in range(len(adj)):
            if seen >> v & 1:
                new |= adj[v] & allowed
        if new == seen:
            return seen == allowed
        seen = new


@njit(cache=True)
def kind(adj, n):
    """0 in pieces, 1 connected, 2 two-connected."""
    full = (1 << n) - 1
    if not whole(adj, full):
        return 0
    for v in range(n):
        if not whole(adj, full ^ 1 << v):
            return 1
    return 2


@njit(parallel=True, cache=True)
def grow(codes, n, wires, least, out, count):
    """Add vertex n - 1 with a neighbourhood as small as the smallest degree of the new graph (every graph has such a vertex).
    wires < 0: any number.  least: 0 keep all graphs, 2 keep two-connected ones.  First call with an empty `out` counts, the second fills."""
    fill = len(out) > 0
    start = np.zeros(len(codes) + 1, np.int64)
    if fill:
        for g in range(len(codes)):
            start[g + 1] = start[g] + count[g]
    for g in prange(len(codes)):
        adj, new = np.zeros(n, np.int64), np.zeros(n, np.int64)
        unpack(codes[g], n - 1, adj)
        have, k = 0, 0
        for v in range(n - 1):
            have += bits(adj[v])
        have //= 2
        for s in range(1 << (n - 1)):
            d = bits(s)
            if d < least or (wires >= 0 and have + d != wires):
                continue
            ok = True
            for v in range(n - 1):
                if bits(adj[v]) + (s >> v & 1) < d:
                    ok = False
                    break
            if not ok:
                continue
            for v in range(n - 1):
                new[v] = adj[v] | (s >> v & 1) << (n - 1)
            new[n - 1] = s
            if least and kind(new, n) < least:
                continue
            if fill:
                out[start[g] + k] = canonical(new, n)
            k += 1
        count[g] = k


def next_size(codes, n, wires=-1, least=0):
    count, none = np.zeros(len(codes), np.int64), np.zeros(0, np.int64)
    grow(codes, n, wires, least, none, count)
    out = np.zeros(max(1, int(count.sum())), np.int64)
    if count.sum() == 0:
        return none
    grow(codes, n, wires, least, out, count)
    return np.unique(out)


# ---- one graph, all pairs of ports ----
@njit(cache=True)
def adjugate(adj, n, A):
    """A = t(G) times the inverse of the Laplacian with node n - 1 held at zero; returns t(G).  Fraction-free elimination, every division exact."""
    m = n - 1
    M = np.zeros((m, 2 * m), np.int64)
    for i in range(m):
        for j in range(m):
            if adj[i] >> j & 1:
                M[i, j] = -1
        M[i, i], M[i, m + i] = bits(adj[i]), 1
    prev = 1
    for k in range(m):
        p = M[k, k]
        for i in range(m):
            if i != k:
                f = M[i, k]
                for j in range(2 * m):
                    M[i, j] = (p * M[i, j] - f * M[k, j]) // prev
        prev = p
    A[:] = 0
    for i in range(m):
        for j in range(m):
            A[i, j] = M[i, m + j]
    return prev


@njit(cache=True)
def powers(adj, n, S, T, base):
    """Fingerprint of the baseline: degree list, traces of the powers of the Laplacian, port blocks (the two ports may change places)."""
    L, Q = np.zeros((n, n), np.int64), np.zeros((n, n), np.int64)
    h = U(0)
    for i in range(n):
        for j in range(n):
            if adj[i] >> j & 1:
                L[i, j] = -1
        L[i, i], Q[i, i] = bits(adj[i]), 1
        h += mix(L[i, i], 1, K2)
    P = len(S)
    side = np.zeros((P, 3), U)
    for k in range(1, n + 1):
        R = np.zeros((n, n), np.int64)
        for i in range(n):
            for l in range(n):
                x = Q[i, l]
                if x:
                    for j in range(n):
                        R[i, j] += x * L[l, j]
        Q = R
        tr = 0
        for i in range(n):
            tr += Q[i, i]
        h = scramble(h + mix(tr, k, K3))
        for p in range(P):
            side[p, 0] = scramble(side[p, 0] + U(Q[S[p], S[p]]) * K1 + U(k))
            side[p, 1] = scramble(side[p, 1] + U(Q[T[p], T[p]]) * K1 + U(k))
            side[p, 2] = scramble(side[p, 2] + U(Q[S[p], T[p]]) * K1 + U(k))
    for p in range(P):
        base[p] = scramble(h ^ (scramble(side[p, 0]) + scramble(side[p, 1])) * K3 ^ scramble(side[p, 2] + K4))


@njit(cache=True)
def one_graph(code, n, S, T, h1, h2, wd, base, two):
    """For every pair of ports: two fingerprints of (C, list of single losses), the smallest conductance after two cuts (num << 32 | den, 0 = apart),
    and the same if the first cut must be a wire with the largest single loss (`two`).  Returns the misses of that two-step test among placements
    that survive any two cuts and among the others, for each the largest difference in units of C, and where."""
    adj = np.zeros(n, np.int64)
    unpack(code, n, adj)
    A = np.zeros((n, n), np.int64)
    t = adjugate(adj, n, A)
    m = 0
    eu, ev = np.zeros(45, np.int64), np.zeros(45, np.int64)
    for i in range(n):
        for j in range(i):
            if adj[i] >> j & 1:
                eu[m], ev[m] = i, j
                m += 1
    B, X, D = np.zeros((m, n), np.int64), np.zeros((m, m), np.int64), np.zeros((m, m), np.int64)
    a, aH, v = np.zeros(m, np.int64), np.zeros(m, np.int64), np.zeros(m, np.int64)
    b, bH = np.zeros(m, np.int64), np.zeros(m, np.int64)          # after one cut; a wire that only holds a piece without ports leaves C as it was
    for e in range(m):
        for j in range(n):
            B[e, j] = A[eu[e], j] - A[ev[e], j]
        for f in range(m):
            X[e, f] = B[e, eu[f]] - B[e, ev[f]]
        a[e] = t - X[e, e]
    for e in range(m):
        for f in range(e):
            D[e, f] = (a[e] * a[f] - X[e, f] * X[e, f]) // t
    powers(adj, n, S, T, base)
    miss = np.zeros((2, 3))                                        # rows: survives any two cuts, the others; columns: misses, largest difference, where
    for p in range(len(S)):
        s, q = S[p], T[p]
        r = A[s, s] + A[q, q] - 2 * A[s, q]                        # t(H)
        g = gcd(t, r)
        x1, x2 = mix(t // g, r // g, K1), mix(t // g, r // g, K4)
        for e in range(m):
            v[e] = B[e, s] - B[e, q]
            aH[e] = (r * a[e] + v[e] * v[e]) // t
            b[e], bH[e] = (a[e], aH[e]) if a[e] or aH[e] else (t, r)
            g = gcd(b[e], bH[e])
            x1 += mix(b[e] // g, bH[e] // g, K2)
            x2 += mix(b[e] // g, bH[e] // g, K3)
        top = 0
        for e in range(1, m):
            if b[e] * bH[top] < b[top] * bH[e]:
                top = e
        num, den, num2, den2 = t, r, t, r                          # smallest conductance so far, by any two cuts and by the two-step test
        for e in range(m):
            first = b[e] * bH[top] == b[top] * bH[e]
            for f in range(e):
                d = D[e, f]
                y = (r * X[e, f] - v[e] * v[f]) // t
                dH = (aH[e] * aH[f] - y * y) // r
                if d == 0 and dH == 0:                             # the two cuts free a piece without ports: the same as one cut
                    d, dH = (b[e], bH[e]) if a[e] or aH[e] else (b[f], bH[f])
                if d * den < num * dH:
                    num, den = d, dH
                if d * den2 < num2 * dH and (first or b[f] * bH[top] == b[top] * bH[f]):
                    num2, den2 = d, dH
        g = gcd(num, den)
        h1[p], h2[p] = x1, x2
        wd[p] = 0 if num == 0 else (num // g) << 32 | (den // g)
        g = gcd(num2, den2)
        two[p] = 0 if num2 == 0 else (num2 // g) << 32 | (den2 // g)
        if two[p] != wd[p]:
            z = miss[0 if num else 1]
            z[0] += 1
            gap = (num2 / den2 - num / den) * r / t
            if gap > z[1]:
                z[1], z[2] = gap, p
    return miss


@njit(parallel=True, cache=True)
def measure(codes, n, S, T, h1, h2, wd, base, digest, miss):
    P = len(S)
    for g in prange(len(codes)):
        lo, hi = g * P, (g + 1) * P
        two = np.zeros(P, np.int64)
        miss[g] = one_graph(codes[g], n, S, T, h1[lo:hi], h2[lo:hi], wd[lo:hi], base[lo:hi], two)
        s = U(0)
        for i in range(lo, hi):
            s += scramble((h1[i] ^ scramble(h2[i] + U(wd[i]))) + base[i] * K4) + scramble(U(two[i - lo]) + K2)
        digest[g] = s


# ---- groups ----
@njit(cache=True)
def below(x, y):
    """Is conductance x smaller than conductance y (both packed)?"""
    if x == 0 or y == 0:
        return x == 0 and y != 0
    return (x >> 32) * (y & 0xFFFFFFFF) < (y >> 32) * (x & 0xFFFFFFFF)


@njit(cache=True)
def scan(order, key, second, wd, P, only_uncut, out):
    """Runs of equal keys.  out rows: member with the smallest, with the largest conductance after two cuts, size, graphs differ.
    returns groups with two or more members, of these on two or more graphs, with different worst double, collisions of the fingerprint"""
    n, i, many, graphs, mixed, clash = len(order), 0, 0, 0, 0, 0
    while i < n:
        j, lo, hi, size, g0, two = i, -1, -1, 0, -1, False
        while j < n and key[order[j]] == key[order[i]]:
            c = order[j]
            if second[c] != second[order[i]]:
                clash += 1
            if not only_uncut or wd[c]:
                size += 1
                if g0 < 0:
                    g0 = c // P
                elif c // P != g0:
                    two = True
                if lo < 0 or below(wd[c], wd[lo]):
                    lo = c
                if hi < 0 or below(wd[hi], wd[c]):
                    hi = c
            j += 1
        if size > 1:
            many += 1
            graphs += two
            if wd[lo] != wd[hi]:
                if mixed < len(out):
                    out[mixed, 0], out[mixed, 1], out[mixed, 2], out[mixed, 3] = lo, hi, size, two
                mixed += 1
        i = j
    return many, graphs, mixed, clash


def known(n, least):
    """Number of two-connected graphs (OEIS A002218) or of connected graphs (OEIS A001349)."""
    return {2: {5: 10, 6: 56, 7: 468, 8: 7123, 9: 194066, 10: 9743542}, 1: {5: 21, 6: 112, 7: 853, 8: 11117, 9: 261080, 10: 11716571}}[least][n]


def main():
    t0 = time.time()
    n, wires, least = int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 0, 1 if 'connected' in sys.argv else 2
    if n > 9 and not wires:
        sys.exit('ten nodes: give one number of wires, 10 to 45')
    codes = np.zeros(1, np.int64)
    for k in range(2, n):
        codes = next_size(codes, k)
    parents = len(codes)
    codes = next_size(codes, n, wires or -1, least)
    if not wires and len(codes) != known(n, least):
        sys.exit('the list of graphs is not complete')
    t1 = time.time()
    P = comb(n, 2)
    S, T = np.array([j for i in range(n) for j in range(i)]), np.array([i for i in range(n) for j in range(i)])
    N = len(codes) * P
    h1, h2, base, digest = np.zeros(N, U), np.zeros(N, U), np.zeros(N, U), np.zeros(len(codes), U)
    wd = np.zeros(N, np.int64)
    miss = np.zeros((len(codes), 2, 3))
    measure(codes, n, S, T, h1, h2, wd, base, digest, miss)
    t2 = time.time()

    def side(i):
        """One configuration in plain numbers.  C and the single losses are recomputed by the check, not taken from here."""
        adj = np.zeros(n, np.int64)
        unpack(codes[i // P], n, adj)
        w = int(wd[i])
        return {'edges': [[a, b] for b in range(n) for a in range(b) if adj[b] >> a & 1], 'ports': [int(S[i % P]), int(T[i % P])], 'C_after_worst_two': str(Fraction(w >> 32, w & 0xFFFFFFFF)) if w else '0'}

    def value(w):
        w = int(w)
        return Fraction(w >> 32, w & 0xFFFFFFFF) if w else Fraction(0)

    answers, strongest = {}, {}
    for name, extra in (('what an inspector sees', None), ('same baseline as well', base)):
        key = h1 if extra is None else h1 ^ (extra * K1)
        key = key.view(np.int64)
        order = np.argsort(key, kind='stable')
        second = h2 if extra is None else h2 ^ (extra * K3)
        for stratum, uncut in (('no cut', True), ('all', False)):
            out = np.zeros((2_000_000, 4), np.int64)
            many, graphs, mixed, clash = scan(order, key, second, wd, P, uncut, out)
            answers[f'{name}/{stratum}'] = {'groups of two or more': int(many), 'of these on two or more graphs': int(graphs), 'different worst double': int(mixed), 'fingerprint collisions': int(clash)}
            out = out[:min(mixed, len(out))]
            if len(out):
                gap = [float(value(wd[b]) - value(wd[a])) for a, b in out[:, :2]] if len(out) <= 200_000 else None
                first = np.argsort(-np.array(gap), kind='stable')[:200] if gap else np.arange(200)
                strongest[f'{name}/{stratum}'] = [{'size': int(out[i, 2]), 'low': side(out[i, 0]), 'high': side(out[i, 1])} for i in first]
        del order
    step, uncut = {}, int((wd != 0).sum())
    for i, (name, size) in enumerate((('no cut', uncut), ('two cuts separate the ports', N - uncut))):
        worst, missed = int(miss[:, i, 1].argmax()), int(miss[:, i, 0].sum())
        step[name] = {'configurations': size, 'misses the worst double': missed, 'largest difference in units of C': round(float(miss[worst, i, 1]), 9),
                      'there': side(worst * P + int(miss[worst, i, 2])) if missed else None}
    res = {'n': n, 'wires': wires, 'graphs': len(codes), 'known_total': known(n, least), 'parents': parents, 'configurations': N, 'configurations no cut': uncut,
           'answers': answers, 'two-step test': step, 'strongest': strongest,
           'seconds': {'graphs': round(t1 - t0, 1), 'losses': round(t2 - t1, 1), 'all': round(time.time() - t0, 1)}}
    json.dump(res, open(f'census_{n}_{wires or "all"}{"" if least == 2 else "_connected"}.json', 'w', encoding='utf-8'), separators=(',', ':'))
    print(f'{n} nodes, {wires or "any number of"} wires: {len(codes)} {"two-" if least == 2 else ""}connected graphs, {N} port placements, {uncut} of them survive any two cuts')
    for name, a in answers.items():
        print('  ', name, a)
    for name, a in step.items():
        print('   cutting the worst wire, then the worst of the rest;', name + ':', {k: v for k, v in a.items() if k != 'there'})


if __name__ == '__main__':
    main()
