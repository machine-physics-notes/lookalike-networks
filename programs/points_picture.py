"""The cost of a set of cuts as a distance (the picture at the end of "What is still open" in EXCLUSIONS.md).

For a network of equal wires with terminals 0 and 1 and current in every wire take the lists u_i = p_i / v_i of the section on Statement 4 as points (p_i is the projection of
the unit list of wire i onto the lists perpendicular to W, v_i the current in wire i).  Tested here in exact fractions, with a solver written for this
file only (it shares nothing with the other programs):
  (a) <u_i, v> = 1 for every wire: the points lie in one hyperplane, at squared distance 1/C from the origin;
  (b) for every set S of wires, C - C_S = 1 / (squared distance from the origin to the flat through the u_i with i in S);
  (c) h_ij = <u_i, u_j> is the larger root of (4) exactly when the two points lie on the same side of the foot of the perpendicular from the
      origin to their line, and the cut of i reverses the current in j exactly when u_i lies strictly between that foot and u_j.
Domain: the network with 9 wires of that section with every set of 1 to 4 wires, and 300 random networks with 3 to 8 points and up to 14 wires,
each with every set of one wire and at most 60 sets each of 2, 3 and 4 wires, drawn with a fixed seed.  A failure stops the program with an error.

usage: python points_picture.py [file for the output]
"""
import sys
from pathlib import Path
import itertools
import random
from fractions import Fraction as F


def solve(A, b):
    """Gauss elimination in fractions; returns one solution of A x = b (A square, regular)."""
    n = len(A)
    M = [row[:] + [b[k]] for k, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                M[r] = [x - M[r][c] * y for x, y in zip(M[r], M[c])]
    return [M[r][n] for r in range(n)]


def potentials(edges, n, gone=()):
    """Potentials with 1 at node 0 and 0 at node 1; None for nodes cut off from both terminals.  Returns (C, drops) with 0 at cut wires."""
    live = [e for k, e in enumerate(edges) if k not in gone]
    adj = {x: set() for x in range(n)}
    for a, b in live:
        adj[a].add(b)
        adj[b].add(a)
    reach = set()
    for start in (0, 1):                                   # nodes joined to a terminal
        stack = [start]
        while stack:
            x = stack.pop()
            if x not in reach:
                reach.add(x)
                stack += adj[x]
    inner = sorted(x for x in reach if x > 1)
    pos = {x: k for k, x in enumerate(inner)}
    A = [[F(0)] * len(inner) for _ in inner]
    rhs = [F(0)] * len(inner)
    for a, b in live:
        for x, y in ((a, b), (b, a)):
            if x in pos:
                A[pos[x]][pos[x]] += 1
                if y in pos:
                    A[pos[x]][pos[y]] -= 1
                elif y == 0:
                    rhs[pos[x]] += 1
    # a piece that hangs on one terminal only, or on none, makes A singular only if it touches no terminal; such nodes are not in reach
    sol = solve(A, rhs) if inner else []
    phi = {0: F(1), 1: F(0)}
    phi.update({x: sol[pos[x]] for x in inner})
    drops = [F(0) if k in gone or a not in phi or b not in phi else phi[a] - phi[b] for k, (a, b) in enumerate(edges)]
    return sum(d * d for d in drops), drops


def projections(edges, n):
    """p_i: the unit list of wire i minus its projection onto W, the drop lists of potentials that vanish at both terminals."""
    m = len(edges)
    inner = list(range(2, n))
    Bt = [[F((a == x) - (b == x)) for (a, b) in edges] for x in inner]          # rows: the drop list of the potential that is 1 at x
    L = [[sum(r[k] * s[k] for k in range(m)) for s in Bt] for r in Bt]
    P = []
    for i in range(m):
        coef = solve(L, [r[i] for r in Bt]) if inner else []
        w = [sum(coef[a] * Bt[a][k] for a in range(len(inner))) for k in range(m)]
        P.append([F(k == i) - w[k] for k in range(m)])
    return P


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def dist2_to_flat(Q):
    """Squared distance from the origin to the flat through the points Q: least |sum a_k u_k|^2 with sum a_k = 1, by Lagrange on an independent subset."""
    base = []
    for q in Q:                                                                  # keep an affinely independent subset
        trial = base + [q]
        G = [[dot(x, y) for y in trial] for x in trial]
        k = len(trial)
        # affinely independent iff the bordered Gram matrix is regular
        Bm = [G[r] + [F(1)] for r in range(k)] + [[F(1)] * k + [F(0)]]
        if det(Bm) != 0:
            base = trial
    k = len(base)
    G = [[dot(x, y) for y in base] for x in base]
    sol = solve([G[r] + [F(1)] for r in range(k)] + [[F(1)] * k + [F(0)]], [F(0)] * k + [F(1)])
    a = sol[:k]
    x = [sum(a[r] * base[r][c] for r in range(k)) for c in range(len(base[0]))]
    return dot(x, x)


def det(M):
    M = [row[:] for row in M]
    n, d = len(M), F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return F(0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            if M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return d


def test(edges, n, sizes=(1, 2, 3), limit=400, rng=None):
    m = len(edges)
    C, v = potentials(edges, n)
    assert all(x != 0 for x in v), 'a wire without current'
    P = projections(edges, n)
    assert all(dot(P[i], v) == v[i] for i in range(m))
    Q = [[x / v[i] for x in P[i]] for i in range(m)]
    count = {'sets': 0, 'pairs': 0, 'larger root': 0, 'reversals': 0}
    assert all(dot(q, v) == 1 for q in Q), '(a) fails'
    for size in sizes:
        sets = list(itertools.combinations(range(m), size))
        if len(sets) > limit:
            sets = (rng or random.Random(1)).sample(sets, limit)
        for S in sets:
            CS, drops = potentials(edges, n, S)
            assert C - CS == 1 / dist2_to_flat([Q[i] for i in S]), ('(b) fails', edges, S)
            count['sets'] += 1
    for i in range(m):
        for j in range(m):
            if i == j:
                continue
            h, a2, b2 = dot(Q[i], Q[j]), dot(Q[i], Q[i]), dot(Q[j], Q[j])
            if Q[i] == Q[j]:
                continue                                                         # the same point: no line (wires in series)
            d2 = dist2_to_flat([Q[i], Q[j]])
            # along the line: u_i = f + a t, u_j = f + b t, a b = h - d2, a^2 = a2 - d2, b^2 = b2 - d2
            ab, aa, bb = h - d2, a2 - d2, b2 - d2
            between = ab < 0                                                     # the foot strictly between the two points
            K = 1 / d2
            larger = K * h > 1
            assert larger == (ab > 0), '(c) larger root'
            assert not (larger and between)
            _, after = potentials(edges, n, (i,))
            reversed_j = after[j] * v[j] < 0
            assert reversed_j == (ab > 0 and bb > aa), ('(c) reversal', edges, i, j)
            if i < j:
                count['pairs'] += 1
                count['larger root'] += larger
            count['reversals'] += reversed_j
    return count


def random_network(rng, n, m):
    """A connected multigraph on n nodes with m wires, terminals 0 and 1, current in every wire; None if the draw fails."""
    edges = []
    order = list(range(n))
    rng.shuffle(order)
    for k in range(1, n):
        edges.append(tuple(sorted((order[k], order[rng.randrange(k)]))))
    while len(edges) < m:
        a, b = rng.sample(range(n), 2)
        edges.append((min(a, b), max(a, b)))
    try:
        C, v = potentials(edges, n)
    except StopIteration:
        return None
    return edges if all(x != 0 for x in v) else None


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / 'points_picture_out.txt'
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)
        out.write_text('\n'.join(lines) + '\n', encoding='utf-8')

    BRIDGE = [(0, 2), (2, 3), (3, 4), (4, 1), (0, 5), (5, 1), (0, 5), (0, 5), (4, 5)]
    C, v = potentials(BRIDGE, 6)
    P = projections(BRIDGE, 6)
    Q = [[x / v[i] for x in P[i]] for i in range(9)]
    got = (C, dot(Q[3], Q[3]), dot(Q[8], Q[8]), dot(Q[2], Q[2]), dist2_to_flat([Q[3], Q[8]]), dist2_to_flat([Q[3], Q[2]]), dot(Q[3], Q[8]), dot(Q[3], Q[2]))
    want = (F(9, 8), F(136, 49), F(8), F(8), F(8, 3), F(8, 3), F(24, 7), F(40, 21))            # by hand, from the numbers in EXCLUSIONS.md
    say('the network with 9 wires: C | squared distance from the origin to the points of the wires 41, 45 and a wire of the chain | to the lines 41-45 and 41-chain | '
        f'h for these two pairs: {" ".join(str(x) for x in got)} ' + ('(as worked out by hand)' if got == want else f'ASKED FOR {want}'))
    assert got == want
    say(f'the network with 9 wires, every set of 1 to 4 wires: {test(BRIDGE, 6, sizes=(1, 2, 3, 4), limit=10 ** 6)}')
    rng = random.Random(20261226)
    total, nets = {'sets': 0, 'pairs': 0, 'larger root': 0, 'reversals': 0}, 0
    while nets < 300:
        n = rng.randint(3, 8)
        m = rng.randint(n, n + 6)
        e = random_network(rng, n, m)
        if e is None:
            continue
        got = test(e, n, sizes=(1, 2, 3, 4), limit=60, rng=rng)
        nets += 1
        for k in total:
            total[k] += got[k]
    say(f'random networks with current in every wire: {nets} | sets of wires for (b), pairs of wires with two different points, of these with the larger root, '
        f'cuts that reverse another current: {total}')
    say('ALL CHECKS HOLD: True')
