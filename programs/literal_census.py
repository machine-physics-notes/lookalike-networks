# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""The same census once more, straight from the definitions and with nothing shared with census.py: up to eight nodes, all connected graphs and
the two-connected ones among them.

Every wire and every pair of wires is really taken out, and every resistance comes from the node equations.  The equations are solved in ordinary
floating point, but every answer is a fraction whose denominator is known (a product of numbers of spanning trees), so it is rounded to that fraction
and the program stops if the rounding is not clear.  The list of graphs: add a vertex to every smaller graph in every way and keep one graph per
fingerprint.  If there are as many fingerprints as graphs in OEIS A000088, no two different graphs share one and none is missing.

usage: python literal_census.py [NODES]        counts from 3 nodes up to NODES, at most 8, default 7 (8 takes about a minute).  Needs numpy
"""
import sys
from collections import defaultdict

import numpy as np

ALL_GRAPHS = {2: 2, 3: 4, 4: 11, 5: 34, 6: 156, 7: 1044, 8: 12346}
U = np.uint64


def scramble(x):
    x = (x ^ (x >> U(29))) * U(0x9FB21C651E98DF25)
    x = (x ^ (x >> U(32))) * U(0xD6E8FEB86659FD93)
    return x ^ (x >> U(29))


def fingerprints(A):
    """One number per graph that does not depend on the names of the vertices: mark each vertex in turn, let every vertex collect what its
    neighbours look like, five times, and add up."""
    B, n, _ = A.shape
    total = np.zeros(B, U)
    W = A.astype(U)
    for mark in range(n):
        c = np.ones((B, n), U)
        c[:, mark] = 2
        for _ in range(5):
            c = scramble(c * U(3) + np.einsum('bij,bj->bi', W, scramble(c)))
        total += scramble(scramble(c).sum(1) + c[:, mark])
    return total


def graphs(n):
    """All graphs on n vertices, one of each kind, as adjacency matrices."""
    A = np.zeros((1, 1, 1), np.int64)
    for k in range(2, n + 1):
        s = np.arange(1 << (k - 1))
        rows = (s[:, None] >> np.arange(k - 1)) & 1
        new = np.zeros((len(A), len(s), k, k), np.int64)
        new[:, :, :-1, :-1] = A[:, None]
        new[:, :, -1, :-1] = rows
        new[:, :, :-1, -1] = rows
        new = new.reshape(-1, k, k)
        _, first = np.unique(fingerprints(new), return_index=True)
        A = new[first]
        assert len(A) == ALL_GRAPHS[k], (k, len(A))
    return A


def reach(A):
    """Which vertices hang together?  Works on a stack of matrices."""
    n = A.shape[-1]
    R = (A + np.eye(n, dtype=np.int64)) > 0
    for _ in range(3):
        R = (R.astype(np.int64) @ R.astype(np.int64)) > 0
    return R


def one(A):
    """All port pairs of one graph: conductance intact, after each cut, smallest after two cuts, each as (numerator, denominator)."""
    n = len(A)
    E = [(i, j) for i in range(n) for j in range(i) if A[i, j]]
    m = len(E)
    first, second = np.triu_indices(m, 1)
    cuts = np.zeros((1 + m + len(first), m), bool)
    cuts[1 + np.arange(m), np.arange(m)] = True
    cuts[1 + m + np.arange(len(first)), first] = True
    cuts[1 + m + np.arange(len(first)), second] = True
    M = np.repeat(A[None], len(cuts), 0)
    for e, (i, j) in enumerate(E):
        M[cuts[:, e], i, j] = 0
        M[cuts[:, e], j, i] = 0
    hang = reach(M)
    size = hang.sum(2)
    L = -M.astype(float)
    L[:, np.arange(n), np.arange(n)] = M.sum(2)
    L += hang / size[:, :, None]                              # makes every piece solvable without changing any resistance inside it
    den = np.linalg.det(L)
    D = np.rint(den)
    G = np.linalg.inv(L)
    d = np.einsum('bii->bi', G)
    s, t = np.triu_indices(n, 1)
    r = (d[:, s] + d[:, t] - 2 * G[:, s, t]) * D[:, None]     # resistance times D, a whole number
    N = np.rint(r)
    joined = hang[:, s, t]
    assert abs(den - D).max() < 1e-4 and abs(r - N)[joined].max() < 1e-4
    num, dn = np.where(joined, D[:, None], 0).astype(np.int64), np.where(joined, N, 1).astype(np.int64)
    g = np.gcd(num, dn)
    num, dn = num // g, dn // g
    worst = np.argmin(num[1 + m:] / dn[1 + m:], 0) + 1 + m
    return s, t, num, dn, worst, m


def main():
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    for n in range(3, top + 1):
        A = graphs(n)
        A = A[reach(A).all((1, 2))]
        two = np.ones(len(A), bool)
        for v in range(n):
            keep = [w for w in range(n) if w != v]
            two &= reach(A[:, keep][:, :, keep]).all((1, 2))
        seen, same = defaultdict(list), defaultdict(list)     # what an inspector sees; the same baseline as well
        survive = np.zeros((2, 2), int)
        for g, a in enumerate(A):
            s, t, num, dn, worst, m = one(a)
            L = np.diag(a.sum(1)) - a
            powers = [np.eye(n, dtype=np.int64)]
            for _ in range(n):
                powers.append(powers[-1] @ L)
            whole = tuple(sorted(a.sum(1))) + tuple(np.trace(q) for q in powers[1:])
            for p in range(len(s)):
                losses = sorted(zip(num[1:1 + m, p].tolist(), dn[1:1 + m, p].tolist()))
                key = (num[0, p], dn[0, p], tuple(losses))
                x, y = tuple(q[s[p], s[p]] for q in powers[1:]), tuple(q[t[p], t[p]] for q in powers[1:])
                side = (min(x, y), max(x, y), tuple(q[s[p], t[p]] for q in powers[1:]))
                w = (int(num[worst[p], p]), int(dn[worst[p], p]))
                seen[key].append((g, w))
                same[key, whole, side].append((g, w))
                survive[0] += (1, w[0] > 0)
                survive[1] += (two[g], two[g] and w[0] > 0)
        for name, allowed, tally in (('connected', np.ones(len(A), bool), survive[0]), ('two-connected', two, survive[1])):
            print(f'{n} nodes: {allowed.sum()} {name} graphs, {tally[0]} port placements, {tally[1]} of them survive any two cuts')
            for title, groups in (('what an inspector sees', seen), ('same baseline as well', same)):
                for stratum in ('no cut', 'all'):
                    count = [0, 0, 0]
                    for members in groups.values():
                        q = [(g, w) for g, w in members if allowed[g] and (stratum == 'all' or w[0])]
                        if len(q) > 1:
                            count[0] += 1
                            count[1] += len({g for g, _ in q}) > 1
                            count[2] += len({w for _, w in q}) > 1
                    print(f"   {title}/{stratum} {{'groups of two or more': {count[0]}, 'of these on two or more graphs': {count[1]}, 'different worst double': {count[2]}}}")


if __name__ == '__main__':
    main()
