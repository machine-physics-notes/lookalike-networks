# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""In which way do the two members of a look-alike pair differ?

For each of the 474 pairs in pairs.json:
  idle wires:   take every wire that carries nothing out of both networks; is what is left the same network?  "Carries nothing" is judged twice: for
                ordinary wires (node equations in fractions), and for wires that change with their load, i = v + v^3 and i = v + v^5, solved numerically.
                Some wires are idle only as long as all wires are ordinary.
                Where the busy parts are the same, a second test proves that the idle wires stay idle for EVERY law that is the same in both directions and in which the
                current always grows with the voltage (see still_idle).
  exchange:     cut network 1 into blocks that hang on two nodes, exchange every two disjoint blocks of equal conductance, either way round;
                does one of the results equal network 2?  And do the two places fulfil the two conditions of the exchange lemma, equal voltage and equal own response?
"The same" means: some renaming of the inner nodes maps wires to wires and ports to ports (the two ports may change places).

usage: python explain_pairs.py      a few seconds, needs numpy
"""
import json
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

import numpy as np


def volts(E, s, t):
    """Node voltages with s at 1 and t at 0, or None if some part hangs loose."""
    inner = sorted({x for e in E for x in e} - {s, t})
    at = {x: i for i, x in enumerate(inner)}
    M = [[F(0)] * (len(inner) + 1) for _ in inner]
    for a, b in E:
        for x, y in ((a, b), (b, a)):
            if x in at:
                M[at[x]][at[x]] += 1
                if y in at:
                    M[at[x]][at[y]] -= 1
                elif y == s:
                    M[at[x]][-1] += 1
    for c in range(len(inner)):
        p = next((r for r in range(c, len(inner)) if M[r][c]), None)
        if p is None:
            return None
        M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(len(inner)):
            if r != c and M[r][c]:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return {s: F(1), t: F(0)} | {x: M[at[x]][-1] for x in inner}


def busy(E, s, t):
    """The wires that carry something, for ordinary wires and for wires whose resistance depends on the load."""
    v = volts(E, s, t)
    plain = [e for e in E if v[e[0]] != v[e[1]]]
    inner = sorted(set(v) - {s, t})
    B = np.array([[(x == a) - (x == b) for x in [s, *inner]] for a, b in E], float)
    warm = np.zeros(len(E), bool)
    for power in (3, 5):
        x = np.array([1.0, *(float(v[k]) for k in inner)])
        for _ in range(60):
            d = B @ x
            step = np.linalg.solve((B[:, 1:].T * (1 + power * d ** (power - 1))) @ B[:, 1:], B[:, 1:].T @ (d + d ** power))
            x[1:] -= step
            if np.abs(step).max() < 1e-15:
                break
        d = np.abs(B @ x)
        assert not ((d > 1e-11) & (d < 1e-7)).any(), 'a wire that is neither clearly idle nor clearly busy'
        warm |= d > 1e-9
    return plain, [e for e, w in zip(E, warm) if w]


def still_idle(E, s, t):
    """Wires that carry nothing under every law that is the same in both directions and grows with the voltage.
    Take the network and its mirror image, in which every voltage u is replaced by 1 - u.  Sort the nodes of both into classes such that all nodes of a class see the other classes in the same
    proportions.  Then one voltage for each class solves the node equations, whatever the law, and the solution is unique because the law grows.  So nodes of one class have the same voltage.
    A class that sees only one other class has the voltage of that class.  A node that shares its class with its own mirror image has the voltage 1/2."""
    near = {}
    for a, b in E:
        near.setdefault(a, []).append(b)
        near.setdefault(b, []).append(a)
    ports = {(s, 0): 's', (t, 1): 's', (t, 0): 't', (s, 1): 't'}
    kind, size = {(x, c): ports.get((x, c), 'inner') for x in near for c in (0, 1)}, 0
    while len(set(kind.values())) > size:
        size, new = len(set(kind.values())), {}
        for (x, c), k in kind.items():
            seen = Counter(kind[y, c] for y in near[x] if kind[y, c] != k)
            new[x, c] = k if (x, c) in ports else (k, tuple(sorted((str(q), F(m, sum(seen.values()))) for q, m in seen.items())))
        names = {q: i for i, q in enumerate(sorted({q for x, q in new.items() if x not in ports}, key=str))}
        kind = {x: q if x in ports else names[q] for x, q in new.items()}
    again = True
    while again:
        again = False
        for k in set(kind.values()) - {'s', 't'}:
            seen = {kind[y, c] for (x, c), q in kind.items() if q == k for y in near[x]} - {k}
            if len(seen) == 1:
                kind, again = {x: seen.copy().pop() if q == k else q for x, q in kind.items()}, True
                break
    half = {x for x in near if kind[x, 0] == kind[x, 1]}
    return {(a, b) for a, b in E if kind[a, 0] == kind[b, 0] or {a, b} <= half}


def strength(E, s, t):
    """Conductance between s and t of the wires E alone."""
    reach, todo = {s}, [s]
    while todo:
        x = todo.pop()
        for a, b in E:
            for p, q in ((a, b), (b, a)):
                if p == x and q not in reach:
                    reach.add(q), todo.append(q)
    E = [e for e in E if e[0] in reach]
    if t not in reach:
        return F(0)
    v = volts(E, s, t)
    return sum((v[s] - v[b if a == s else a] for a, b in E if s in (a, b)), F(0))


def same(E1, p1, E2, p2):
    """A renaming that maps network 1 with its ports onto network 2."""
    if len(E1) != len(E2):
        return False
    N1, N2 = {}, {}
    for E, N in ((E1, N1), (E2, N2)):
        for a, b in E:
            N.setdefault(a, set()).add(b), N.setdefault(b, set()).add(a)
    if len(N1) != len(N2):
        return False
    kind = lambda N, x: (len(N[x]), tuple(sorted(len(N[y]) for y in N[x])))
    if Counter(kind(N1, x) for x in N1) != Counter(kind(N2, x) for x in N2):
        return False
    for q in (p2, p2[::-1]):
        if any(kind(N1, a) != kind(N2, b) for a, b in zip(p1, q)) or (p1[1] in N1[p1[0]]) != (q[1] in N2[q[0]]):
            continue
        order = sorted(set(N1) - set(p1), key=lambda x: -len(N1[x]))

        def go(i, m, used):
            if i == len(order):
                return True
            x = order[i]
            for y in N2:
                if y not in used and kind(N1, x) == kind(N2, y) and all((z in N1[x]) == (m[z] in N2[y]) for z in m):
                    if go(i + 1, m | {x: y}, used | {y}):
                        return True
            return False
        if go(0, dict(zip(p1, q)), set(q)):
            return True
    return False


def blocks(E, ports):
    """Wires that hang on two nodes u, v only: unions of the pieces left when u and v are taken out (no port inside), with or without the wire u-v."""
    nodes = {x for e in E for x in e}
    for u, v in combinations(sorted(nodes), 2):
        left, pieces = nodes - {u, v}, []
        while left:
            part, todo = set(), [min(left)]
            while todo:
                x = todo.pop()
                if x not in part:
                    part.add(x)
                    todo += [y for a, b in E for x2, y in ((a, b), (b, a)) if x2 == x and y in left]
            left -= part
            if not part & set(ports):
                pieces.append(part)
        direct = [e for e in E if set(e) == {u, v}]
        for k in range(len(pieces) + 1):
            for some in combinations(pieces, k):
                inside = set().union(*some)
                W = [e for e in E if set(e) & inside]
                for d in ([], direct) if direct else ([],):
                    if W or d:
                        yield (u, v), inside, frozenset(map(tuple, W + d))


def place(E, ports, ends):
    """The two numbers of the exchange lemma: the voltage over a place, and the voltage that a unit current raises there while the ports are held at zero."""
    (s, t), v = ports, volts(E, *ports)
    joined = [tuple(s if x == t else x for x in e) for e in E]                  # both ports joined into one point
    a, b = (s if x == t else x for x in ends)
    return abs(v[ends[0]] - v[ends[1]]), 1 / strength([e for e in joined if e[0] != e[1]], a, b) if a != b else F(0)


def exchanged(E, ports):
    """All networks that come from exchanging two disjoint blocks of equal conductance, and whether the two places fulfil the conditions of the lemma."""
    B = [(ends, inside, W, strength(list(W), *ends)) for ends, inside, W in blocks(E, ports)]
    seen = set()
    for (e1, i1, W1, g1), (e2, i2, W2, g2) in combinations(B, 2):
        if g1 != g2 or W1 & W2 or i1 & (i2 | set(e2)) or i2 & (i1 | set(e1)):
            continue
        rest = [e for e in E if tuple(e) not in W1 | W2]
        for f1 in (e2, e2[::-1]):
            for f2 in (e1, e1[::-1]):
                m1, m2 = dict(zip(e1, f1)), dict(zip(e2, f2))
                new = rest + [(m1.get(a, a), m1.get(b, b)) for a, b in W1] + [(m2.get(a, a), m2.get(b, b)) for a, b in W2]
                key = frozenset(frozenset(e) for e in new)
                if len(key) == len(E) and key not in seen:
                    seen.add(key)
                    yield [tuple(sorted(e)) for e in key], (e1, e2)


def main():
    pairs = json.loads((Path(__file__).resolve().parent.parent / 'pairs.json').read_text(encoding='utf-8'))
    tally, open_ones, lemma, proved, one_graph = Counter(), [], Counter(), Counter(), 0
    for g in pairs:
        E1, E2 = ([tuple(sorted(e)) for e in g[k]['wires']] for k in ('weaker', 'stronger'))
        p1, p2 = tuple(g['weaker']['ports']), tuple(g['stronger']['ports'])
        assert not same(E1, p1, E2, p2)
        busy1, busy2 = busy(E1, *p1), busy(E2, *p2)
        plain, idle = (same(x, p1, y, p2) for x, y in zip(busy1, busy2))
        if idle:
            proved[all(still_idle(E, *p) == set(E) - set(b[1]) for E, p, b in ((E1, p1, busy1), (E2, p2, busy2)))] += 1
        places = [ends for N, ends in exchanged(E1, p1) if same(N, p1, E2, p2)]
        swap = bool(places)
        if swap:
            lemma[any(place(E1, p1, a) == place(E1, p1, b) for a, b in places)] += 1
        one_graph += any(same(E1, p1, E2, q) for q in combinations(sorted({x for e in E2 for x in e}), 2))
        tally[g['nodes'], 'only idle wires differ' if idle else 'only wires that idle while cold differ' if plain else 'different wires carry current',
              'an exchange of two equal blocks does it' if swap else 'no exchange does it'] += 1
        if not idle and not swap:
            open_ones.append(g)
    for k, n in sorted(tally.items()):
        print(*k, n, sep=' | ')
    print(len(pairs), 'pairs,', len(open_ones), 'of neither kind')
    print(f'exchanges: {lemma[True]} of {sum(lemma.values())} fulfil both conditions of the exchange lemma')
    print(f'pairs with the same busy part: in {proved[True]} of {sum(proved.values())} the idle wires stay idle for every law that grows with the voltage')
    print(f'pairs in which both networks are one and the same graph, measured between different ports: {one_graph}')
    return int(bool(open_ones))


if __name__ == '__main__':
    raise SystemExit(main())
