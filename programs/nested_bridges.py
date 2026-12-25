# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""The theorem for any number of failures at a time (THEOREM.md), checked in fractions.

THE LADDER.  k gates, one behind the other.  Two strong rails, joined by weak rungs:

    S ==H== a_k ==L== a_(k-1) ==L== ... ==L== a_0
    T   =   b_k ==L== b_(k-1) ==L== ... ==L== b_0
    rungs of gate i:   b_i - a_(i-1)   one single wire, the FUSE          a_i - b_(i-1)   one long path of L*L wires
    last rung:         a_0 - b_0       FRAGILE one wire (first network)   ROBUST k+2 paths of k+2 wires (second network); both have resistance 1
A strong line ==J== is J units in a row, and a unit is k+2 paths of k+2 wires side by side: resistance 1, and no k+1 cuts can break it.
Every gate is a balanced bridge (L : 1 = L*L : L), so its inner points a_(i-1), b_(i-1) have the same voltage, and what lies between them cannot be noticed until a wire of this gate is cut.

THEOREM.  (a) Cut any set of up to k wires in one network and the matching wires in the other: the conductances are exactly equal.
          (b) The k fuses and the last wire: at most the share k(H+L)/L^2 is left of the first.  Any k+1 cuts: at least the share (H+L)/(H+2kL+k+2) is left of the second.
          With L = 3 k^2 N^2 and H = 2 k N L these shares are at most 1/N and at least 1 - 1/N, and the networks have fewer than 51 k^5 N^4 wires.
          Smaller pairs: 18 N + 4 or 12 N + 26 wires for k = 1 (part 4 below) and 8 N^3 + 72 N^2 + 96 N + 69 for k = 2 (part 5).
          (c), (d) Lower bounds for the number of wires: see lower_bounds.py.

usage: python nested_bridges.py          about half a minute, plain Python, nothing to install
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product

FRAGILE = [('m', 'n'), ('n', 'x'), ('x', 'y'), ('y', 'n')]                    # one wire, and a triangle that hangs loose at one end: the same numbers of wires and points as
ROBUST = [('m', 'x'), ('x', 'n'), ('m', 'y'), ('y', 'n')]                     # two paths of two wires


def conductance(parts, s, t):
    """Conductance between s and t of a network of conductors (point, point, conductance): the points in between are removed one after the other (star to mesh)."""
    g = {s: {}, t: {}}
    for a, b, c in parts:
        if c:
            g.setdefault(a, {})
            g.setdefault(b, {})
            g[a][b] = g[b][a] = g[a].get(b, F(0)) + c
    for x in sorted((x for x in g if x not in (s, t)), key=lambda x: len(g[x])):
        near = list(g.pop(x).items())
        total = sum(c for _, c in near)
        for y, _ in near:
            del g[y][x]
        for i, (y, c) in enumerate(near):
            for z, d in near[:i]:
                g[y][z] = g[z][y] = g[y].get(z, F(0)) + c * d / total
    return g[s].get(t, F(0))


class Builder(list):
    """A list of wires (point, point) that grows path by path."""
    def path(self, a, b, n):
        stops = [a] + [(a, b, len(self), i) for i in range(1, n)] + [b]
        self.extend(zip(stops, stops[1:]))

    def strong(self, a, b, units, q):
        stops = [a] + [(a, b, i) for i in range(1, units)] + [b]
        for x, y in zip(stops, stops[1:]):
            for _ in range(q):
                self.path(x, y, q)


def small(k, block):
    """The simplest boxes: no front line, one wire in every arm.  4k + 4 wires, 2k + 4 points."""
    name = {'m': 'a0', 'n': 'b0'}
    wires = [(name.get(a, a), name.get(b, b)) for a, b in block]
    for i in range(1, k + 1):
        wires += [(f'a{i}', f'a{i - 1}'), (f'b{i}', f'a{i - 1}'), (f'a{i}', f'b{i - 1}'), (f'b{i}', f'b{i - 1}')]
    return wires


def ladder(k, L, H, robust):
    """The network of the theorem, wire by wire, from S to b_k = T."""
    w, q = Builder(), k + 2
    w.strong('S', f'a{k}', H, q)
    for i in range(k, 0, -1):
        w.strong(f'a{i}', f'a{i - 1}', L, q)
        w.strong(f'b{i}', f'b{i - 1}', L, q)
        w.path(f'b{i}', f'a{i - 1}', 1)
        w.path(f'a{i}', f'b{i - 1}', L * L)
    if robust:
        w.strong('a0', 'b0', 1, q)
    else:                                                                      # one wire, and a bundle that hangs at b0 and leads nowhere
        w.path('a0', 'b0', 1)
        for i in range(q):
            w.path('b0', 'nowhere', q - (i == 0))
    return w


def stations(w, a, b, first, q):
    """Four conductors of resistance 2: two weak ones (a path of two wires) and two strong ones (q paths of 2q wires), in two stations in a row from a to b, two conductors side by side in each.
    First network: the weak ones share a station.  Second: each has a strong partner.  The wires are listed in the same order in both, and that is the match."""
    home, place = {'weak 1': 1, 'weak 2': 1 if first else 2, 'strong 1': 2 if first else 1, 'strong 2': 2}, {1: (a, 'M'), 2: ('M', b)}
    for name, station in home.items():
        for _ in range(q if name[0] == 's' else 1):
            w.path(*place[station], 2 * q if name[0] == 's' else 2)
    return w


def one_failure(H, first):
    """k = 1: the stations behind a strong front line of H units."""
    w = Builder()
    if H:
        w.strong('S', 'A', H, 3)
    return stations(w, 'A' if H else 'S', 'T', first, 3)


def one_failure_smaller(N, first):
    """k = 1 with fewer wires: 2N - 4 bundles of three paths of two wires as front line, and conductors of resistance 4/3.  Weak: one wire, then six paths of two.  Strong: two bundles of three paths of two."""
    w = Builder()
    front = ['S'] + [f'p{i}' for i in range(1, 2 * N - 3)]
    for x, y in zip(front, front[1:]):
        for _ in range(3):
            w.path(x, y, 2)
    place = {1: (front[-1], 'M'), 2: ('M', 'T')}
    for name, station in {'weak 1': 1, 'weak 2': 1 if first else 2, 'strong 1': 2 if first else 1, 'strong 2': 2}.items():
        (x, y), z = place[station], ('middle of', name)
        for u, v, paths, wires in ((x, z, 1, 1), (z, y, 6, 2)) if name[0] == 'w' else ((x, z, 3, 2), (z, y, 3, 2)):
            for _ in range(paths):
                w.path(u, v, wires)
    return w


def two_failures(first):
    """k = 2: the stations inside one gate with a single wire in every arm, the smallest version."""
    w = Builder()
    for a, b in (('S', 'm'), ('T', 'm'), ('S', 'n'), ('T', 'n')):
        w.path(a, b, 1)
    return stations(w, 'm', 'n', first, 2)


def one_gate(P, Q):
    """k = 2: the stations (4 paths in each strong conductor) inside one gate with strong lines P and Q, the fuse and a path of P*Q wires.  All kinds of up to three cuts."""
    def pair(first, w1, w2, s1, s2):                                           # conductance of the pair; w = 1 if the weak conductor is cut, s = number of cut paths of the strong one
        c = {'w1': F(1 - w1, 2), 'w2': F(1 - w2, 2), 's1': F(4 - s1, 8), 's2': F(4 - s2, 8)}
        x, y = (c['w1'] + c['w2'], c['s1'] + c['s2']) if first else (c['w1'] + c['s1'], c['w2'] + c['s2'])
        return x * y / (x + y) if x and y else F(0)
    whole, low, n = F(1 + P) * Q / (1 + Q), [F(1), F(1)], 0
    for p, q, fuse, long, w1, w2, s1, s2 in product(range(4), range(4), (0, 1), (0, 1), (0, 1), (0, 1), range(4), range(4)):
        cuts = p + q + fuse + long + w1 + w2 + s1 + s2
        if cuts > 3:
            continue
        for up, uq in product(splits(p, 2), splits(q, 2)):
            x = [conductance([('S', 'm', 1 / (P + up)), ('T', 'm', F(1 - fuse)), ('S', 'n', F(1 - long, P * Q)), ('T', 'n', 1 / (Q + uq)), ('m', 'n', pair(first, w1, w2, s1, s2))], 'S', 'T') * whole for first in (True, False)]
            assert cuts > 2 or x[0] == x[1]
            low, n = [min(a, b) for a, b in zip(low, x)], n + 1
    return low, 16 * (P + Q) + P * Q + 69, n


def literal(one, two, s, t, most, what):
    """Two lists of equal wires, matched in the given order: really take out every set of up to `most` wires."""
    assert len(one) == len(two) and all(len({frozenset(w) for w in x}) == len(x) and all(a != b for a, b in x) for x in (one, two))          # at most one wire between two points
    points = [len({p for w in x for p in w}) for x in (one, two)]
    counts, low = [], []
    for j in range(most + 1):
        equal = different = 0
        low.append([None, None])
        for cut in combinations(range(len(one)), j):
            c = [conductance([(a, b, F(1)) for i, (a, b) in enumerate(x) if i not in cut], s, t) for x in (one, two)]
            equal, different = equal + (c[0] == c[1]), different + (c[0] != c[1])
            low[-1] = [y if x is None else min(x, y) for x, y in zip(low[-1], c)]
        counts.append((equal, different))
    left = [low[-1][i] / low[0][i] for i in (0, 1)]
    print(f'{what}: {len(one)} wires, {points[0] if points[0] == points[1] else points} points; ' + ', '.join(f'{j} cut{"s" if j != 1 else ""} {e} equal {d} different' for j, (e, d) in enumerate(counts))
          + f'; the worst {most} leave {left[0]} and {left[1]} of the conductance')
    return [d for _, d in counts], left


def size(k, L, H):
    return (k + 2) ** 2 * (H + 2 * k * L + 1) + k * (L * L + 1)


def splits(n, k):
    """All ways to spread n cuts over the units of a strong line, at most k+1 in a unit; the rise of the resistance for each.  A unit that has lost j of its k+2 paths has the resistance 1 + j/(k+2-j)."""
    def go(left, top):
        if left == 0:
            yield F(0)
        for j in range(min(left, top), 0, -1):
            for rest in go(left - j, j):
                yield F(j, k + 2 - j) + rest
    return sorted(set(go(n, k + 1)))


def kinds(k, L, H, cuts):
    """Every kind of set of `cuts` cuts outside the last rung, as lists of conductors.  (A second cut in the same path changes nothing, so it is left out here; it is covered by the smaller numbers of cuts.)"""
    lines = [('S', f'a{k}', H)] * (H > 0) + [(x + str(i), x + str(i - 1), L) for i in range(1, k + 1) for x in 'ab']
    rungs = [(f'b{i}', f'a{i - 1}', 1) for i in range(1, k + 1)] + [(f'a{i}', f'b{i - 1}', L * L) for i in range(1, k + 1)]
    for choice in combinations_with_replacement(range(len(lines) + len(rungs)), cuts):
        n = [choice.count(i) for i in range(len(lines) + len(rungs))]
        if max(n[len(lines):]) > 1:
            continue
        some = [[(a, b, F(1, R)) for (a, b, R), m in zip(rungs, n[len(lines):]) if not m]]
        for (a, b, R), m in zip(lines, n):
            some = [x + [(a, b, 1 / (R + up))] for x in some for up in splits(m, k)]
        yield from some


def left(k, L, H, parts, last):
    """Share of the intact conductance 1/(H + L)."""
    return conductance(parts + [('a0', 'b0', last)], 'S' if H else f'a{k}', f'b{k}') * (H + L)


def theorem(k, L, H):
    robust = [F(k + 2 - j, k + 2) for j in range(k + 2)]                       # the robust rung after j cuts
    assert left(k, L, H, next(kinds(k, L, H, 0)), F(1)) == 1
    n = 0
    for parts in (x for j in range(k) for x in kinds(k, L, H, j)):             # (a): at least one cut in the last rung, so at most k - 1 elsewhere.  (Without a cut there both networks are the same conductors.)
        assert len({left(k, L, H, parts, g) for g in [F(0)] + robust}) == 1
        n += 1
    first = second = F(1)
    for j in range(k + 2):                                                     # (b): k + 1 cuts, j of them in the last rung
        for parts in kinds(k, L, H, k + 1 - j):
            first, second = min(first, left(k, L, H, parts, F(j == 0))), min(second, left(k, L, H, parts, robust[j]))
    top, low = F(k * (H + L), L * L), F(H + L, H + 2 * k * L + k + 2)
    assert first <= top and second >= low and first == fuses(k, L, H)
    print(f'   k = {k}, L = {L}, H = {H}, {size(k, L, H):,} wires: all {n} kinds with a cut in the last rung agree; the worst {k + 1} cuts leave {float(first):.4f} of the first (bound {float(top):.4f}) '
          f'and {float(second):.4f} of the second (bound {float(low):.4f})')
    return first, second


def fuses(k, L, H):
    """What the k fuses and the last wire leave of the first network."""
    parts = next(kinds(k, L, H, 0))
    return left(k, L, H, [p for p in parts if not (p[0][0] == 'b' and p[1][0] == 'a')], F(0))


def shortest(k, one, two):
    """Fewest wires for which formula (b) promises at least the share `two` for the second network and the k + 1 cuts leave at most the share `one` of the first."""
    best = None
    for L in range(2, 10 ** 4):
        if best and k * L * L > best[0]:
            return best
        H = max(0, -(-(two * (2 * k * L + k + 2) - L) // (1 - two)))
        if (best is None or size(k, L, H) < best[0]) and fuses(k, L, H) <= one:
            best = (size(k, L, H), L, H)


def main():
    print('1. The simplest boxes, equal wires, one wire in every arm: every set of cuts is really made')
    for k in (1, 2, 3):
        d, _ = literal(small(k, FRAGILE), small(k, ROBUST), f'a{k}', f'b{k}', k + 1, f'   k = {k}')
        assert not any(d[:-1]) and d[-1]
    print('   control, one arm wire of the outer gate moved in both networks, so that the gate is not balanced:')
    one, two = ([w if w != ('a2', 'a1') else ('a2', 'b2') for w in small(2, x)] for x in (FRAGILE, ROBUST))
    assert literal(one, two, 'a2', 'b2', 2, '   k = 2')[0][2]

    print('2. The smallest pair for k = 2 that stays in one piece after the loss of any point')
    outside = [('A', 'p'), ('A', 'q'), ('B', 'p'), ('B', 'q'), ('p', 'm'), ('p', 'n'), ('q', 'm'), ('q', 'n')]
    one = outside + [('m', 'x'), ('x', 'n'), ('m', 'y'), ('y', 'n'), ('m', 'z'), ('z', 'n')]                   # three paths of two wires
    two = outside + [('m', 'n'), ('m', 'x'), ('x', 'y'), ('y', 'n'), ('x', 'z'), ('z', 'n')]                   # one wire beside (one wire, then two paths of two)
    assert literal(one, two, 'A', 'B', 3, '   nested')[0] == [0, 0, 0, 80]

    print('3. The ladder of the theorem')
    for k, L, H, most in ((1, 2, 1, 2), (2, 1, 1, 2)):                         # k = 2: three cuts at a time would take an hour; the kinds below cover them
        one, two = ladder(k, L, H, False), ladder(k, L, H, True)
        assert len(one) == size(k, L, H)
        d, _ = literal(one, two, 'S', f'b{k}', most, f'   wire by wire, k = {k}, L = {L}, H = {H}')
        assert not any(d[:k + 1]) and (most == k + 1) == (d[-1] > 0)
    for k, N in ((1, 2), (1, 10), (2, 2), (2, 10), (3, 2), (3, 10)):
        L, H = 3 * k * k * N * N, 6 * k ** 3 * N ** 3
        first, second = theorem(k, L, H)
        assert first <= F(1, N) and second >= 1 - F(1, N) and size(k, L, H) < 51 * k ** 5 * N ** 4
    assert all(size(k, 3 * k * k * N * N, 6 * k ** 3 * N ** 3) < 51 * k ** 5 * N ** 4 for k in range(1, 60) for N in range(2, 60))
    print('   shorter ones for at most 10% and at least 90%:')
    for k in (1, 2, 3):
        first, second = theorem(k, *shortest(k, F(1, 10), F(9, 10))[1:])
        assert first <= F(1, 10) and second >= F(9, 10)

    print('4. One failure at a time (k = 1), no bridge: two weak conductors in the same station, or each beside a strong one')
    for N in (2, 3):
        H = 2 * N - 4
        one, two = one_failure(H, True), one_failure(H, False)
        d, share = literal(one, two, 'S', 'T', 2, f'   front line of {H} units')
        assert d[:2] == [0, 0] and share == [0, 1 - F(1, N)] and len(one) == 18 * N + 4
    for N in (2, 3, 4):
        one, two = one_failure_smaller(N, True), one_failure_smaller(N, False)
        d, share = literal(one, two, 'S', 'T', 2, f'   shorter bundles, N = {N}')
        assert d[:2] == [0, 0] and share == [0, 1 - F(1, N)] and len(one) == 12 * N + 26

    print('5. Two failures at a time (k = 2), the same pair inside one gate')
    d, _ = literal(two_failures(True), two_failures(False), 'S', 'T', 3, '   one wire in every arm')
    assert d[:3] == [0, 0, 0] and d[3]
    for N in (2, 3, 10):
        low, n, m = one_gate(4 * N * N + 4 * N, 2 * N)
        assert low[0] == F(1, 2 * N + 1) and low[1] >= 1 - F(1, N) and n == 8 * N ** 3 + 72 * N * N + 96 * N + 69
        print(f'   P = {4 * N * N + 4 * N}, Q = {2 * N}, {n:,} wires: all {m} kinds of up to 3 cuts, equal up to 2; the worst 3 leave {float(low[0]):.4f} of the first and {float(low[1]):.4f} of the second (N = {N})')
    low, n, m = one_gate(393, 16)
    assert low[0] <= F(1, 10) and low[1] >= F(9, 10) and n == 12901
    print(f'   shorter arms P = 393, Q = 16, {n:,} wires: all {m} kinds of up to 3 cuts, equal up to 2; the worst 3 leave {float(low[0]):.4f} of the first and {float(low[1]):.5f} of the second (N = 10)')


if __name__ == '__main__':
    main()
