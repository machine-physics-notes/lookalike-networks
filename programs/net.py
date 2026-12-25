"""Exact conductance of a two-terminal resistor network by node equations (fractions, no rounding).  Terminals are nodes 0 and 1."""
from fractions import Fraction


def conductance(edges, g, removed=frozenset()):
    """edges: list of (u, v) node pairs; g: conductance of each wire; removed: indices of cut wires.
    Returns the conductance between node 0 and node 1 as a Fraction, 0 if they are not connected."""
    adj = {}
    for k, (u, v) in enumerate(edges):
        if k in removed or g[k] == 0:
            continue
        adj.setdefault(u, []).append((v, g[k]))
        adj.setdefault(v, []).append((u, g[k]))
    if 0 not in adj or 1 not in adj:
        return Fraction(0)
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v, _ in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    if 1 not in seen:
        return Fraction(0)
    unknown = sorted(seen - {0, 1})
    idx = {u: i for i, u in enumerate(unknown)}
    n = len(unknown)
    a = [[Fraction(0)] * (n + 1) for _ in range(n)]
    for u in unknown:
        i = idx[u]
        for v, c in adj[u]:
            a[i][i] += c
            if v == 0:
                a[i][n] += c          # the first terminal is held at potential 1
            elif v != 1:              # the second terminal is held at potential 0
                a[i][idx[v]] -= c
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
    return sum(c * (1 - volt[v]) for v, c in adj[0])


def connected(edges, removed=frozenset()):
    """True if node 0 and node 1 are joined by wires that are not cut."""
    adj = {}
    for k, (u, v) in enumerate(edges):
        if k in removed:
            continue
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in adj.get(u, ()):
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return 1 in seen
