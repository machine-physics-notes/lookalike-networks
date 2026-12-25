"""Exact solution of a two-terminal network of equal wires by the node equations (fractions, no rounding): conductance and currents.

Point 0 is held at potential 1, point 1 at potential 0.  Several wires may join the same two points.
Used by the programs that test Statement 3 of EXCLUSIONS.md.  It knows nothing of the proof of that statement: no projections, only
Kirchhoff's node equations.  (net.py, used by the older programs, gives conductances only.)
Written by Claude Fable 5.2 (by Anthropic), an AI model.
"""
from fractions import Fraction


def solve(edges, removed=frozenset()):
    """Returns (C, drops).  C: conductance between the terminals.  drops[k]: potential at edges[k][0] minus potential at edges[k][1]
    for every wire that is not cut, None for a cut wire.  A piece of the network that does not join the two terminals carries no
    current, so all its drops are 0 (that is the state of least heat)."""
    m = len(edges)
    adj = {}
    for k, (u, v) in enumerate(edges):
        if k in removed:
            continue
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for w in adj.get(u, ()):
            if w not in seen:
                seen.add(w)
                stack.append(w)
    if 1 not in seen:
        return Fraction(0), [None if k in removed else Fraction(0) for k in range(m)]
    unknown = sorted(seen - {0, 1})
    idx = {u: i for i, u in enumerate(unknown)}
    n = len(unknown)
    a = [[Fraction(0)] * (n + 1) for _ in range(n)]
    for u in unknown:
        i = idx[u]
        for w in adj[u]:
            a[i][i] += 1
            if w == 0:
                a[i][n] += 1
            elif w != 1:
                a[i][idx[w]] -= 1
    for col in range(n):
        piv = next(r for r in range(col, n) if a[r][col] != 0)
        a[col], a[piv] = a[piv], a[col]
        p = a[col][col]
        for r in range(col + 1, n):
            if a[r][col] != 0:
                f = a[r][col] / p
                for c2 in range(col, n + 1):
                    a[r][c2] -= f * a[col][c2]
    volt = {0: Fraction(1), 1: Fraction(0)}
    for i in reversed(range(n)):
        s = a[i][n] - sum(a[i][j] * volt[unknown[j]] for j in range(i + 1, n))
        volt[unknown[i]] = s / a[i][i]
    drops = []
    for k, (u, v) in enumerate(edges):
        if k in removed:
            drops.append(None)
        elif u in volt and v in volt:
            drops.append(volt[u] - volt[v])
        else:
            drops.append(Fraction(0))
    return sum(1 - volt[w] for w in adj[0]), drops


def reversals(edges):
    """What single cuts do to the directions of the currents.
    Returns (idle, strict, zero): idle = wires without current in the uncut network; strict = list of (i, j): cutting wire i strictly
    reverses the current in wire j; zero = number of (i, j) where cutting i stops the current in j (j had current before)."""
    _, v = solve(edges)
    idle = [k for k, x in enumerate(v) if x == 0]
    strict, zero = [], 0
    for i in range(len(edges)):
        _, w = solve(edges, frozenset([i]))
        for j in range(len(edges)):
            if j == i or v[j] == 0:
                continue
            s = w[j] * v[j]
            if s < 0:
                strict.append((i, j))
            elif s == 0:
                zero += 1
    return idle, strict, zero


def is_series_parallel(edges):
    """True if the network reduces to one wire between the terminals by merging wires side by side and wires in a row."""
    es = [tuple(sorted(e)) for e in edges]
    while True:
        es = sorted(set(es))                                    # wires side by side become one
        deg = {}
        for u, v in es:
            deg[u] = deg.get(u, 0) + 1
            deg[v] = deg.get(v, 0) + 1
        mid = next((x for x, d in deg.items() if x > 1 and d == 2), None)
        if mid is None:
            return es == [(0, 1)]
        ends = [u if v == mid else v for u, v in es if mid in (u, v)]   # two different points: wires side by side were merged above
        es = [e for e in es if mid not in e] + [tuple(sorted(ends))]    # two wires in a row become one
