"""Statement 5 of EXCLUSIONS.md held against networks: the changed wires as one closed path in both networks.

Statement 5 says: if two networks with current in every wire have the same conductance uncut and after every single cut, and the
wires in whose rows the two tables h differ are the wires of one closed path in the first network and of one closed path in the
second, then for every two wires whose entry of h differs the cut of both costs different amounts in the two networks.  So two
networks that agree up to two cuts cannot have their changed wires on one closed path each.

Part 1.  The table with the extra wire.  For random networks with current in every wire the closed currents of the network with
         one more wire, from the second terminal back to the first, are found from the points and wires alone (exact linear
         algebra on the node equations; the conductance and the currents come from the table function, h is not used), and (9)
         is compared with them, entry by entry:   j_ik = h_ik - 1/(1+C),   j_i0 = 1/(1+C),   j_00 = C/(1+C).
Part 2.  Networks drawn at random by a recipe made for the proof: a closed path of 2H wires with pieces between opposite points,
         the terminals inside one of the pieces.  For each one in which every wire carries current, steps 4 to 6 of the proof are
         compared with the table h (function structure): every piece has two points on the closed path, opposite ones; G and w
         are positive and G_xx w_x' > G_x'x w_x for different arcs (function step6); the wires of one half run along their
         currents and those of the other half against; the current in a wire of arc x is c w_x; the common part rho, taken from
         the table h alone, has rho_ii - rho_il positive for different arcs and zero for the same, which is (16); rho is
         (inverse of M)_xx' / (c^2 w_x w_x'), which is (14); and the printed formulas (15) and that for the inverse of M hold.
Part 3.  Real pairs.  Every two shapes with up to M wires and current in every wire, a shape with itself included, under every
         matching of the wires that keeps the conductance uncut and after every single cut (functions level and tally).  The
         tables of every shape are first held against the node equations (exact.py): the conductance, what every single cut
         costs and what every pair of cuts costs.  Counted: the matchings; those under which the tables differ; the entries of h
         that differ, and how many of them have the same cost for the cut of both wires.  The matchings that agree after every
         pair of cuts as well are those with equal tables (the costs are functions of the table) and those with different tables
         in which every entry that differs has the same cost; their number must be that of pairs_by_paths.py, which finds them by
         another route.  For the matchings under which the changed wires are one closed path in both networks (function
         one_path_case): the steps of Part 2 in both networks, the same currents in the changed wires, (12), and different costs
         for every changed pair.

Controls.  Every check is also run on something wrong that it has to turn down, and the function that judges a line of Part 3
is run on counts that are spoiled in eight ways.  The first lines of the output list them.  one_path_faults.py plants faults in
copies of this program and reports which of them the last line notices.

The numbers that the last line asks for in Part 3: the matchings, the matchings with different tables and the matchings with one
closed path on both sides, for each number of wires, are those in the output files of a referee's separate program (Claude
Opus 5.6); they were written into this program before its first run.  That program is not in this repository and shares nothing
with this one.  The other numbers asked for (in OWN, TOTAL, PART1 and PART2 below) are this program's own counts from earlier
runs: they guard the output against a later change of the program, not against a mistake that was there from the start.

usage: python one_path.py [M, from 4 to 8, default 8] [file for the output, default one_path.txt beside the folder of the programs]
       (exit 0 only if everything holds; about two minutes with 8.  Above 8 there are no numbers of a referee to hold against.)
Written by Claude Fable 5.2 (by Anthropic), an AI model.  The statement and its proof are GPT-6's (by OpenAI).  The controls were
added after a referee session (Claude Opus 5.6) had planted 39 faults in the first version of this program, of which 20 left its
last line at True.
"""
import itertools
import random
import sys
import time
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

from certificates import built_by_paths, inverse, low_priority, seven_wires, table
from exact import solve
from pairs_by_paths import EXPECTED, losses

HERE = Path(__file__).resolve().parent
REFEREE = {            # wires: (matchings that agree uncut and after single cuts, of these with different tables, of these with one closed path of changed wires in both)
    1: (1, 0, 0),
    2: (4, 0, 0),
    3: (16, 0, 0),
    4: (132, 32, 16),
    5: (670, 112, 32),
    6: (7942, 3720, 1160),
    7: (53498, 22516, 3432),
    8: (731952, 458802, 73184),
}
OWN = {                # wires: (entries of h that differ, changed pairs on the closed paths, independent closed paths in the two networks, wires on the closed paths, arcs in a half)
    1: (0, 0, {}, {}, {}),
    2: (0, 0, {}, {}, {}),
    3: (0, 0, {}, {}, {}),
    4: (128, 64, {(1, 1): 16, (2, 2): 16}, {4: 16}, {(1, 1): 16}),
    5: (448, 128, {(1, 1): 32, (2, 2): 80}, {4: 32}, {(1, 1): 32}),
    6: (22400, 7232, {(1, 1): 1160, (2, 2): 1368, (3, 3): 544, (4, 4): 648}, {4: 512, 6: 648}, {(1, 1): 1160}),
    7: (167008, 19072, {(1, 1): 3432, (2, 2): 7892, (3, 3): 7856, (4, 4): 3336}, {4: 2096, 6: 1336}, {(1, 1): 3392, (2, 2): 40}),
    8: (4502416, 731648, {(1, 1): 73184, (2, 2): 142202, (3, 3): 96856, (4, 4): 62240, (5, 5): 45152, (6, 6): 39168}, {4: 23360, 6: 10656, 8: 39168}, {(1, 1): 72896, (2, 2): 240, (3, 3): 48}),
}
TOTAL = ({4: 26016, 6: 12640, 8: 39168}, {(1, 1): 77496, (2, 2): 280, (3, 3): 48})        # up to 8 wires: wires on the closed paths, arcs in a half
PART1 = 9049           # entries between two wires of the network that Part 1 compares
PART2 = (404, 104, {1: 148, 2: 91, 3: 61}, 253, (2, 16))        # drawn, with an idle wire, by arcs, resistance of the piece of wire 0 other than 1, fewest and most wires on the closed path


def closed_currents(edges, n):
    """The projector onto the closed currents of the network with the extra wire (number m, from point 1 back to point 0), from the
    node equations alone.  Rows and columns in the order of the wires as written, the extra wire last."""
    wires = list(edges) + [(1, 0)]
    m = len(wires)
    N = [[F(0)] * m for _ in range(n - 1)]                          # point n-1 is left out: the network is in one piece
    for k, (a, b) in enumerate(wires):
        if a != n - 1:
            N[a][k] += 1
        if b != n - 1:
            N[b][k] -= 1
    NN = [[sum(N[p][k] * N[q][k] for k in range(m)) for q in range(n - 1)] for p in range(n - 1)]
    inv = inverse(NN)
    assert inv is not None
    half = [[sum(inv[p][q] * N[q][k] for q in range(n - 1)) for k in range(m)] for p in range(n - 1)]
    return [[F(int(a == b)) - sum(N[p][a] * half[p][b] for p in range(n - 1)) for b in range(m)] for a in range(m)]


def extra_wire(edges, n, C, d, h, shift=None):
    """(9) for one network.  Returns (entries between two wires of the network, entries with the extra wire, how many of the first
    fail, how many of the second).  shift: what is taken from h_ik, which is 1/(1 + C) in (9)."""
    m = len(edges)
    shift = 1 / (1 + C) if shift is None else shift
    Q = closed_currents(edges, n)
    cur = [abs(x) for x in d] + [F(1)]
    sgn = [1 if x > 0 else -1 for x in d] + [1]
    bad = [0, 0]
    for a in range(m + 1):
        for b in range(a + 1):
            j = Q[a][b] * sgn[a] * sgn[b] / (cur[a] * cur[b])
            want = C / (1 + C) if b == m else 1 / (1 + C) if a == m else h[a][b] - shift
            bad[a == m] += j != want
    return m * (m + 1) // 2, m + 1, bad[0], bad[1]


def node_equations(edges, C, K, two):
    """Whether C, every K_i and every K_ij of the tables are what the node equations give."""
    m = len(edges)
    if solve(edges)[0] != C or any(C - solve(edges, frozenset((a,)))[0] != K[a] for a in range(m)):
        return False
    return all(C - solve(edges, frozenset((a, b)))[0] == two[a][b] == two[b][a] for a in range(m) for b in range(a))


def walk(edges, S):
    """The wires of S as one closed path: [(wire, from, to), ...] in the order of the path, or None if they are not one closed path."""
    at = {}
    for k in S:
        a, b = edges[k]
        if a == b:
            return None
        at.setdefault(a, []).append(k)
        at.setdefault(b, []).append(k)
    if not at or any(len(v) != 2 for v in at.values()):
        return None
    first = min(S)
    k, p = first, edges[first][0]
    out = []
    while True:
        a, b = edges[k]
        q = b if p == a else a
        out.append((k, p, q))
        k = next(x for x in at[q] if x != k)
        p = q
        if k == first:
            break
    return out if len(out) == len(at) else None


def rank(edges, S):
    """The number of independent closed paths among the wires of S."""
    parent = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    r = 0
    for k in S:
        a, b = (find(p) for p in edges[k])
        if a == b:
            r += 1
        else:
            parent[a] = b
    return r


def pieces(edges, n, path):
    """The pieces beside the closed path, the extra wire included: the wires that are not on the path, joined wherever they share a
    point.  Returns [(wires of the piece, its places on the path), ...]; the extra wire has the number len(edges)."""
    on = {k for k, _, _ in path}
    rest = [(k, a, b) for k, (a, b) in enumerate(edges) if k not in on] + [(len(edges), 1, 0)]
    parent = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for _, a, b in rest:
        parent[find(a)] = find(b)
    place = {p: t for t, (_, p, _) in enumerate(path)}
    groups = {}
    for k, a, b in rest:
        groups.setdefault(find(a), []).append(k)
    out = []
    for ks in groups.values():
        pts = {p for k in ks for p in ((1, 0) if k == len(edges) else edges[k])}
        out.append((ks, sorted(place[p] for p in pts if p in place)))
    return out


def resistance(edges, ks, a, b):
    """The resistance between the points a and b of the piece made of the wires ks (the extra wire, number len(edges), joins 1 and 0)."""
    name = {a: 0, b: 1}
    wires = []
    for k in ks:
        p, q = (1, 0) if k == len(edges) else edges[k]
        wires.append((name.setdefault(p, len(name)), name.setdefault(q, len(name))))
    return 1 / solve(wires)[0]


def step6(T, ends):
    """Step 6 of the proof for the table T and the list ends: ('ok' or the first of its statements that fails, G, w)."""
    D = len(T)
    G = inverse(T)
    w = [sum(G[x][y] * ends[y] for y in range(D)) for x in range(D)]
    if not all(g > 0 for row in G for g in row):
        return 'G is not positive', G, w
    if not all(x > 0 for x in w):
        return 'w is not positive', G, w
    if not all(G[x][x] * w[y] > G[y][x] * w[x] for x in range(D) for y in range(D) if x != y):
        return '(b) of step 6 fails', G, w
    return 'ok', G, w


def structure(edges, n, C, d, h, S, wrong=0, misprint=None):
    """Steps 4 to 6 of the proof for one network and one set S of its wires.  Returns (word, facts): word is 'ok' or names the first
    statement that fails.  For controls: wrong is added to the resistance of the piece with the extra wire; misprint, '(15)' or
    'inverse of M', puts a wrong formula in the place of the printed one."""
    path = walk(edges, S)
    if path is None:
        return 'not one closed path', None
    size = len(path)
    beside = pieces(edges, n, path)
    for ks, contacts in beside:
        if len(contacts) > 2:
            return 'a piece has more than two points on the closed path', None
        if len(contacts) < 2:
            return 'a piece has fewer than two points on the closed path', None
        if 2 * (contacts[1] - contacts[0]) != size:
            return 'a piece joins points that are not opposite', None
    H = size // 2
    zero = [x for x in beside if len(edges) in x[0]]
    assert len(zero) == 1
    point = [p for _, p, _ in path]                                 # point[t]: where wire t of the path starts
    start = zero[0][1][0]
    r0 = resistance(edges, zero[0][0], point[zero[0][1][0]], point[zero[0][1][1]]) + wrong
    inner = {}                                                      # place on the first half, counted from start: resistance of the piece there
    for ks, contacts in beside:
        if len(edges) not in ks:
            inner[min((c - start) % size for c in contacts)] = resistance(edges, ks, point[contacts[0]], point[contacts[1]])
    path = path[start:] + path[:start]                              # the path now starts at a point of the piece with the extra wire
    marks = [0] + sorted(inner) + [H]
    lengths = [marks[x + 1] - marks[x] for x in range(len(marks) - 1)]
    D = len(lengths)
    arc = [max(x for x in range(D) if marks[x] <= t % H) for t in range(size)]
    T = [[F(0)] * D for _ in range(D)]
    for x in range(D):
        T[x][x] += 2 * lengths[x]
    for x in range(D - 1):
        r = inner[marks[x + 1]]
        T[x][x] += r
        T[x + 1][x + 1] += r
        T[x][x + 1] -= r
        T[x + 1][x] -= r
    ends = [F(0)] * D
    ends[0] += 1
    ends[D - 1] += 1
    word, G, w = step6(T, ends)
    if word != 'ok':
        return word, None
    Mi = inverse([[T[x][y] + r0 * ends[x] * ends[y] for y in range(D)] for x in range(D)])
    v = {k: abs(d[k]) for k, _, _ in path}
    s = {k: (1 if (d[k] > 0) == (edges[k][0] == p) else -1) for k, p, _ in path}        # +1: the path runs through the wire along its current
    if len({s[k] * (1 if t < H else -1) for t, (k, _, _) in enumerate(path)}) != 1:
        return 'the halves do not run one along and one against the currents', None
    c = {v[k] / w[arc[t]] for t, (k, _, _) in enumerate(path)}
    if len(c) != 1:
        return 'the currents on the closed path are not c w_x', None
    c = c.pop()
    where = {k: arc[t] for t, (k, _, _) in enumerate(path)}
    rho = {(i, l): h[i][l] - 1 / (1 + C) - F(s[i] * s[l], size) / (v[i] * v[l]) for i in where for l in where}     # from the table alone, by (9) and (11)
    for (i, l), x in rho.items():
        diff = rho[i, i] - x
        if diff < 0 or (diff == 0) != (where[i] == where[l]):
            return '(16) fails', None
    for (i, l), x in rho.items():
        if x != Mi[where[i]][where[l]] / (c * c * w[where[i]] * w[where[l]]):
            return '(14) fails', None
    for (i, l), x in rho.items():
        a, b = where[i], where[l]
        if rho[i, i] - x != (G[a][a] * w[b] - G[a][b] * (w[b] if misprint == '(15)' else w[a])) / (c * c * w[a] * w[a] * w[b]):
            return '(15) fails', None
    total = w[0] * w[D - 1] if misprint == 'inverse of M' else sum(ends[x] * w[x] for x in range(D))       # the sum is w_1 + w_D
    if any(Mi[x][y] != G[x][y] - r0 * w[x] * w[y] / (1 + r0 * total) for x in range(D) for y in range(D)):
        return 'the formula for the inverse of M fails', None
    return 'ok', {'wires': size, 'arcs': D, 'lengths': lengths, 'r0': r0, 's': s, 'v': v, 'rho': rho, 'arc': where}


def one_path_case(A, B, f, SA, SB, cache):
    """One matching f under which the wires SA of A and SB of B are to be one closed path in each: (the statements that fail,
    facts of A, facts of B)."""
    out = []
    for X, SX in ((A, SA), (B, SB)):
        key = (id(X), SX)
        if key not in cache:
            cache[key] = structure(X['edges'], X['n'], X['C'], X['d'], X['h'], SX)
        if cache[key][0] != 'ok':
            out.append(cache[key][0])
    fa, fb = cache[(id(A), SA)][1], cache[(id(B), SB)][1]
    if fa and fb:
        if any(fa['v'][i] != fb['v'][f[i]] for i in SA):
            out.append('the currents in the changed wires differ')
        k = len(SA)
        if any(B['h'][f[i]][f[l]] - A['h'][i][l] != F(fb['s'][f[i]] * fb['s'][f[l]] - fa['s'][i] * fa['s'][l], k) / (fa['v'][i] * fa['v'][l]) for i in SA for l in SA if i != l):
            out.append('(12) fails')
    return out, fa, fb


def same_cost_entries(hA, twoA, hB, twoB, f):
    """(entries of h that differ under the matching f, of these with the same cost for the cut of both wires, wires in changed entries)."""
    m = len(f)
    changed = same = 0
    S = set()
    for a in range(m):
        ra, ta, fa = hA[a], twoA[a], f[a]
        rb, tb = hB[fa], twoB[fa]
        for b in range(a):
            fb = f[b]
            if ra[b] != rb[fb]:
                changed += 1
                same += ta[b] == tb[fb]
                S.add(a)
                S.add(b)
    return changed, same, S


def coded(x, book):
    """Fractions as small whole numbers, the same number for the same fraction, so that comparing is quick."""
    return [[book.setdefault(y, len(book)) for y in row] for row in x]


def net(edges, n):
    """A network with its tables, or None if a wire is idle."""
    got = table(edges, n)
    if got is None or got[2] is None:
        return None
    C, d, h = got
    K, two, _ = losses(C, h)
    return {'edges': edges, 'n': n, 'C': C, 'd': d, 'h': h, 'K': K, 'two': two}


def tally(group, m, count, ranks, fails, sizes, arcs, cache):
    """Every two networks of a group with the same C and the same K_i up to order, a network with itself included, under every
    matching of the wires that keeps every K_i.  Each network brings its table h and its table of the costs of two cuts as fractions."""
    book = {}
    for X in group:
        X['hid'], X['twoid'] = coded(X['h'], book), coded(X['two'], book)
    for A in group:
        kinds = sorted(set(A['K']))
        mine = [[i for i in range(m) if A['K'][i] == x] for x in kinds]
        for B in group:
            theirs = [[i for i in range(m) if B['K'][i] == x] for x in kinds]
            f = [0] * m
            for choice in itertools.product(*(itertools.permutations(t) for t in theirs)):
                for part, image in zip(mine, choice):
                    for i, x in zip(part, image):
                        f[i] = x
                count['matchings'] += 1
                changed, same, S = same_cost_entries(A['hid'], A['twoid'], B['hid'], B['twoid'], f)
                if not changed:
                    continue
                count['different tables'] += 1
                count['entries that differ'] += changed
                count['of these with the same cost'] += same
                count['different tables and the same cost for every two cuts'] += same == changed
                if A['edges'] is None:                      # tables that belong to no network (a control): there is nothing to draw
                    continue
                SA = frozenset(S)
                SB = frozenset(f[i] for i in S)
                ra, rb = rank(A['edges'], SA), rank(B['edges'], SB)
                ranks[(ra, rb)] += 1
                if ra != 1 or rb != 1:
                    continue
                count['one closed path in both'] += 1
                count['changed pairs on such paths'] += changed
                if same:
                    fails['a changed pair with the same cost'] += 1
                words, fa, fb = one_path_case(A, B, f, SA, SB, cache)
                for word in words:
                    fails[word] += 1
                if fa and fb:
                    sizes[len(SA)] += 1
                    arcs[(fa['arcs'], fb['arcs'])] += 1


def level(m, shapes):
    """Part 3 for the shapes with m wires: (shapes with current in every wire, how many of them have the tables of the node
    equations, count, ranks, fails, sizes, arcs)."""
    groups = {}
    equations = 0
    for edges, n in shapes:
        one = net(edges, n)
        if one is None:
            continue
        equations += node_equations(edges, one['C'], one['K'], one['two'])
        groups.setdefault((one['C'], tuple(sorted(one['K']))), []).append(one)
    count, ranks, fails, sizes, arcs = Counter(), Counter(), Counter(), Counter(), Counter()
    cache = {}
    for group in groups.values():
        tally(group, m, count, ranks, fails, sizes, arcs, cache)
    return sum(len(g) for g in groups.values()), equations, count, ranks, fails, sizes, arcs


def line_verdict(m, shapes, equations, count, ranks, fails, sizes, arcs):
    """What is asked of the counts for the networks with m wires.  Returns the reasons to turn them down (none: as asked)."""
    got = (count['matchings'], count['different tables'], count['one closed path in both'])
    two_cuts = count['matchings'] - count['different tables'] + count['different tables and the same cost for every two cuts']
    no = []
    if fails:
        no.append('a step of the proof fails')
    if equations != shapes:
        no.append('a table is not that of the node equations')
    if count['of these with the same cost']:
        no.append('an entry that differs with the same cost')
    if got != REFEREE.get(m):
        no.append("not the counts of the referee's program")
    if m not in EXPECTED or two_cuts != EXPECTED[m][4]:
        no.append('not the count of pairs_by_paths.py')
    if any(a != b for a, b in ranks):
        no.append('not as many independent closed paths in the one network as in the other')
    own = (count['entries that differ'], count['changed pairs on such paths'], dict(ranks), dict(sizes), dict(arcs))
    if m not in OWN or own != OWN[m]:
        no.append("not this program's earlier counts")
    if sum(sizes.values()) != got[2] or sum(arcs.values()) != got[2] or sum(ranks.values()) != got[1]:
        no.append('matchings left out')
    return no


def made(rng):
    """A network for Part 2: (edges, n, wires of the closed path).  Points 0 and 1 are the terminals."""
    D = rng.choice((1, 1, 2, 2, 3))
    lengths = [rng.choice((1, 1, 2, 3)) for _ in range(D)]
    H = sum(lengths)
    names = itertools.count(2)
    ring = [next(names) for _ in range(2 * H)]
    edges = [(ring[t], ring[(t + 1) % (2 * H)]) for t in range(2 * H)]
    S = list(range(2 * H))

    def chain(a, b, length):
        way = [a] + [next(names) for _ in range(length - 1)] + [b]
        return [(way[k], way[k + 1]) for k in range(length)]

    def piece(a, b):
        kind = rng.choice(('wire', 'path', 'two paths', 'bridge'))
        if kind == 'wire':
            return chain(a, b, 1)
        if kind == 'path':
            return chain(a, b, rng.choice((2, 3)))
        if kind == 'two paths':
            return chain(a, b, rng.choice((1, 2))) + chain(a, b, rng.choice((2, 3)))
        x, y = next(names), next(names)
        return [(a, x), (a, y), (x, y), (x, b), (y, b)] + (chain(x, b, 2) if rng.random() < 0.5 else [])
    # the piece with the terminals: from ring[0] to terminal 0, from terminal 1 to ring[H], and perhaps more wires beside them
    before, after = rng.choice((0, 0, 1, 2)), rng.choice((0, 0, 1, 2))
    rename = {}
    if before == 0:
        rename[ring[0]] = 0
    else:
        edges += chain(ring[0], 0, before)
    if after == 0:
        rename[ring[H]] = 1
    else:
        edges += chain(1, ring[H], after)
    if rng.random() < 0.5:
        edges += piece(ring[0], ring[H])
    if before and rng.random() < 0.3:
        edges += chain(ring[0], 0, rng.choice((1, 2)))
    at = 0
    for k in range(D - 1):
        at += lengths[k]
        edges += piece(ring[at], ring[at + H])
    edges = [(rename.get(a, a), rename.get(b, b)) for a, b in edges]
    used = sorted({p for e in edges for p in e} | {0, 1})
    to = {p: k for k, p in enumerate(used)}
    return [(to[a], to[b]) for a, b in edges], len(used), S


def controls(say):
    """Everything that has to be turned down.  Returns True if every control comes out as asked."""
    good = True

    def asked(text, got, want):
        nonlocal good
        good = good and got == want
        say(f'  {text}: {got}' + (' (as asked)' if got == want else f'   <<< ASKED FOR: {want}'))

    def fresh():
        return Counter(), Counter(), Counter(), Counter(), Counter()

    # tally on tables that belong to no network
    C7, _, h7, _ = seven_wires()
    seven = []
    for key in ('A', 'B'):
        K, two, _ = losses(C7, h7[key])
        seven.append({'edges': None, 'K': K, 'h': h7[key], 'two': two})
    count, ranks, fails, sizes, arcs = fresh()
    tally(seven, 7, count, ranks, fails, sizes, arcs, {})
    asked('tally on the two tables for seven wires that belong to no network and agree up to two cuts: the same K_i, matchings, with different tables, entries that differ, of these '
          'with the same cost, matchings with different tables and the same cost for every two cuts',
          (sorted(seven[0]['K']) == sorted(seven[1]['K']), count['matchings'], count['different tables'], count['entries that differ'], count['of these with the same cost'],
           count['different tables and the same cost for every two cuts']), (True, 16, 8, 32, 32, 8))
    dressed = [dict(x, edges=[(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 1)], n=8) for x in seven]
    count, ranks, fails, sizes, arcs = fresh()
    tally(dressed, 7, count, ranks, fails, sizes, arcs, {})
    asked('  the same two tables, each with a drawing put beside it (seven wires in a row, which is not their network): entries that differ, of these with the same cost, independent '
          'closed paths', (count['entries that differ'], count['of these with the same cost'], dict(ranks)), (32, 32, {(0, 0): 8}))
    # tally on a network, on a copy with one current turned round, and on a copy drawn as an open path
    four = net([(0, 2), (2, 1), (0, 3), (3, 1)], 4)
    count, ranks, fails, sizes, arcs = fresh()
    tally([four], 4, count, ranks, fails, sizes, arcs, {})
    asked('tally on the four wires 02, 21, 03, 31 with themselves: matchings, with different tables, one closed path in both, independent closed paths, failures of a step',
          (count['matchings'], count['different tables'], count['one closed path in both'], dict(ranks), dict(fails)), (24, 16, 16, {(1, 1): 16}, {}))
    turned = dict(four, d=[-four['d'][0]] + list(four['d'][1:]))
    count, ranks, fails, sizes, arcs = fresh()
    tally([four, turned], 4, count, ranks, fails, sizes, arcs, {})
    asked('  the same with a copy in which one current is turned round: one closed path in both, failures of a step (16 for each side of a pair on which the copy stands)',
          (count['one closed path in both'], dict(fails)), (64, {'the halves do not run one along and one against the currents': 64}))
    flat = dict(four, edges=[(0, 2), (2, 3), (3, 4), (4, 1)], n=5)
    count, ranks, fails, sizes, arcs = fresh()
    tally([four, flat], 4, count, ranks, fails, sizes, arcs, {})
    asked('  the same with a copy whose wires are drawn as an open path: independent closed paths (first network, second network), one closed path in both',
          (dict(sorted(ranks.items())), count['one closed path in both']), ({(0, 0): 16, (0, 1): 16, (1, 0): 16, (1, 1): 16}, 16))
    # the function that judges a line of Part 3, on the real counts for four wires and on spoiled ones
    real = level(4, built_by_paths(4)[4])
    spoiled = []
    for aim, spoil in (('a step of the proof fails', lambda x: x[4].update({'made up': 1})),
                       ('a table is not that of the node equations', lambda x: x.__setitem__(1, x[1] - 1)),
                       ('an entry that differs with the same cost', lambda x: x[2].update({'of these with the same cost': 1})),
                       ("not the counts of the referee's program", lambda x: x[2].update({'matchings': 1})),
                       ('not the count of pairs_by_paths.py', lambda x: x[2].update({'different tables and the same cost for every two cuts': 1})),
                       ('not as many independent closed paths in the one network as in the other', lambda x: x[3].update({(1, 2): 1})),
                       ("not this program's earlier counts", lambda x: x[2].update({'entries that differ': 1})),
                       ('matchings left out', lambda x: x[5].subtract({4: 1}))):
        copy = [real[0], real[1]] + [Counter(x) for x in real[2:]]
        spoil(copy)
        spoiled.append(aim in line_verdict(4, *copy))
    asked('the judgment of a line of Part 3 on the counts for four wires: reasons to turn them down as they are; turned down for the reason aimed at when spoiled in eight ways',
          (line_verdict(4, *real), spoiled), ([], [True] * 8))
    # the node equations
    two = [row[:] for row in four['two']]
    two[2][1] = two[1][2] = two[1][2] + 1
    asked('the node equations for the four wires: with the tables as they are, with one cost of two cuts changed, with one cost of one cut changed',
          (node_equations(four['edges'], four['C'], four['K'], four['two']), node_equations(four['edges'], four['C'], four['K'], two),
           node_equations(four['edges'], four['C'], [four['K'][0] + 1] + four['K'][1:], four['two'])), (True, False, False))
    # (9)
    ring = [(0, 2), (2, 3), (3, 1), (1, 4), (4, 5), (5, 0)]
    plain = ring + [(0, 1)]
    Cp, dp, hp = table(plain, 6)
    hq = [row[:] for row in hp]
    hq[2][0] += 1
    hq[0][2] += 1
    asked('(9) for a closed path of six wires with a wire between opposite points (entries between two wires, entries with the extra wire, failing of the first, of the second): '
          'as it is; with 1/C in place of 1/(1+C); with one entry of h changed',
          (extra_wire(plain, 6, Cp, dp, hp), extra_wire(plain, 6, Cp, dp, hp, shift=1 / Cp), extra_wire(plain, 6, Cp, dp, hq)), ((28, 8, 0, 0), (28, 8, 28, 0), (28, 8, 1, 0)))
    # sets of wires that are no closed path
    eight = [(0, 2), (2, 3), (3, 0), (0, 4), (4, 5), (5, 0)]
    apart = [(0, 2), (2, 0), (1, 3), (3, 1)]
    asked('walk (number of wires of the closed path, or None): a closed path of six wires, two wires side by side, an open path, two closed paths that share a point, two closed '
          'paths apart, no wire',
          (len(walk(ring, range(6)) or ()), len(walk([(0, 1), (0, 1)], range(2)) or ()), walk(ring, range(5)), walk(eight, range(6)), walk(apart, range(4)), walk(ring, ())),
          (6, 2, None, None, None, None))
    asked('rank on the first five of them', (rank(ring, range(6)), rank([(0, 1), (0, 1)], range(2)), rank(ring, range(5)), rank(eight, range(6)), rank(apart, range(4))), (1, 1, 0, 2, 2))
    # pieces
    asked('structure on the closed path of six wires with a wire between opposite points', structure(plain, 6, Cp, dp, hp, range(6))[0], 'ok')
    asked('  with one more wire beside a wire of the path', structure(plain + [(2, 3)], 6, Cp, dp, hp, range(6))[0], 'a piece joins points that are not opposite')
    asked('  with a point joined to three points of the path', structure(plain + [(6, 2), (6, 3), (6, 4)], 7, Cp, dp, hp, range(6))[0], 'a piece has more than two points on the closed path')
    asked('  with a wire that hangs on the path', structure(plain + [(2, 6)], 7, Cp, dp, hp, range(6))[0], 'a piece has fewer than two points on the closed path')
    asked('  with a wrong resistance for the piece of wire 0', structure(plain, 6, Cp, dp, hp, range(6), wrong=1)[0], '(14) fails')
    asked('structure on a closed path of four wires with the terminals on a wire that touches it at one point',
          structure([(2, 3), (3, 4), (4, 5), (5, 2), (0, 2), (0, 1)], 6, Cp, dp, hp, range(4))[0], 'a piece has fewer than two points on the closed path')
    Ct, dt, ht = table([(0, 1), (1, 2), (2, 0)], 3)
    asked('structure on a closed path of three wires', structure([(0, 1), (1, 2), (2, 0)], 3, Ct, dt, ht, range(3))[0], 'a piece joins points that are not opposite')
    # a closed path of eight wires, the first terminal at the end of a wire, one more piece: two arcs in a half
    base = [(2, 3), (3, 4), (4, 5), (5, 1), (1, 6), (6, 7), (7, 8), (8, 2), (0, 2), (3, 6)]
    Cb, db, hb = table(base, 9)
    word, facts = structure(base, 9, Cb, db, hb, range(8))
    asked('structure on a closed path of eight wires with a wire to the first terminal and a wire across: word, arcs in a half, wires in them, resistance of the piece of wire 0',
          (word, facts and facts['arcs'], facts and facts['lengths'], facts and facts['r0']), ('ok', 2, [1, 3], F(2)))
    asked('  with one current turned round', structure(base, 9, Cb, [-db[0]] + list(db[1:]), hb, range(8))[0], 'the halves do not run one along and one against the currents')
    asked('  with one current doubled', structure(base, 9, Cb, [2 * db[0]] + list(db[1:]), hb, range(8))[0], 'the currents on the closed path are not c w_x')
    if facts:
        i, l = next((i, l) for i in range(8) for l in range(8) if facts['arc'][i] != facts['arc'][l])
        little = min(facts['rho'][i, i] - facts['rho'][i, l], facts['rho'][l, l] - facts['rho'][l, i]) / 2
        for text, by, want in (('a little', little, '(14) fails'), ('much', 1000000, '(16) fails')):
            hc = [row[:] for row in hb]
            hc[i][l] += by
            hc[l][i] += by
            asked(f'  with one entry of h changed {text}', structure(base, 9, Cb, db, hc, range(8))[0], want)
    asked('  with a misprint in (15), and with the product of w_1 and w_D in the formula for the inverse of M',
          (structure(base, 9, Cb, db, hb, range(8), misprint='(15)')[0], structure(base, 9, Cb, db, hb, range(8), misprint='inverse of M')[0]),
          ('(15) fails', 'the formula for the inverse of M fails'))
    asked('step6: a table with a positive number beside the diagonal; the list ends with a negative number; the list ends with its 1 in the middle',
          (step6([[F(2), F(1)], [F(1), F(2)]], [F(1), F(1)])[0], step6([[F(2), F(-1)], [F(-1), F(2)]], [F(1), F(-3)])[0],
           step6([[F(3), F(-1), F(0)], [F(-1), F(4), F(-1)], [F(0), F(-1), F(3)]], [F(0), F(1), F(0)])[0]), ('G is not positive', 'w is not positive', '(b) of step 6 fails'))
    # pairs that are no pair of the statement
    with_wire = net([(0, 2), (2, 1), (0, 3), (3, 1), (0, 1)], 4)                        # the four wires and a wire between the terminals
    behind = net([(4, 2), (2, 1), (4, 3), (3, 1), (0, 4)], 5)                            # the four wires behind a wire
    beside = net([(0, 1), (1, 2), (2, 3), (3, 0)], 4)                                    # four wires in a ring, the terminals next to each other
    three = net(ring + [(2, 4), (3, 5)], 6)                                              # the closed path of six wires with two wires across: three arcs in a half
    S4, S6 = frozenset(range(4)), frozenset(range(6))
    word, facts = structure(three['edges'], 6, three['C'], three['d'], three['h'], S6)
    asked('structure on the closed path of six wires with two wires across: word, arcs in a half, the same current in the first and the third arc',
          (word, facts and facts['arcs'], facts and facts['v'][0] == facts['v'][2] != facts['v'][1]), ('ok', 3, True))
    asked('one_path_case: the four wires with a wire between the terminals, against themselves', one_path_case(with_wire, with_wire, list(range(5)), S4, S4, {})[0], [])
    asked('  against the four wires behind a wire', one_path_case(with_wire, behind, list(range(5)), S4, S4, {})[0], ['the currents in the changed wires differ', '(12) fails'])
    asked('  against four wires in a ring with the terminals next to each other', one_path_case(with_wire, beside, list(range(5)), S4, S4, {})[0], ['a piece joins points that are not opposite'])
    asked('one_path_case: the six wires with two wires across against themselves, a wire of the first arc matched to one of the third (the same current, another place)',
          one_path_case(three, three, [2, 1, 0, 3, 4, 5, 6, 7], S6, S6, {})[0], ['(12) fails'])
    return good


def main():
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    assert 4 <= M <= 8, 'M from 4 to 8'
    target = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent / 'one_path.txt'
    low_priority()
    lines = []
    checks = []

    def say(text):
        print(text, flush=True)
        lines.append(text)

    began = time.time()
    say('Controls (what is tried: what comes out):')
    checks.append(('the controls', controls(say)))

    # Part 1
    rng = random.Random(20261226)
    tested, between, extra, bad, wrong = 0, 0, 0, 0, 0
    while tested < 200:
        n = rng.randint(4, 8)
        m = rng.randint(n, n + 5)
        edges = [tuple(rng.sample(range(n), 2)) for _ in range(m)]
        got = table(edges, n)
        if got is None or got[2] is None:
            continue
        C, d, h = got
        a, b, x, y = extra_wire(edges, n, C, d, h)
        tested += 1
        between += a
        extra += b
        bad += x + y
        wrong += extra_wire(edges, n, C, d, h, shift=1 / C)[2:] == (a, 0)
    say(f'Part 1: {tested} random networks with current in every wire (4 to 8 points, up to 13 wires, seed 20261226): {between} entries between two wires of the network and {extra} '
        f'with the extra wire, (9) fails in {bad} of them | with 1/C in place of 1/(1+C) it fails in every entry between two wires and in no other for {wrong} of the networks')
    checks.append(('Part 1', bad == 0 and wrong == tested and between == PART1))

    # Part 2
    rng = random.Random(20261227)
    words, shapes, idle, drawn, lists = Counter(), Counter(), 0, 0, set()
    while sum(words.values()) < 300:
        edges, n, S = made(rng)
        drawn += 1
        got = table(edges, n)
        if got is None or got[2] is None:
            idle += 1
            continue
        C, d, h = got
        word, facts = structure(edges, n, C, d, h, S)
        words[word] += 1
        lists.add(tuple(edges))
        if facts:
            shapes[(facts['wires'], facts['arcs'], facts['r0'] == 1)] += 1
    by_arcs = {a: sum(v for k, v in shapes.items() if k[1] == a) for a in sorted({k[1] for k in shapes})}
    other = sum(v for k, v in shapes.items() if not k[2])
    span = (min(k[0] for k in shapes), max(k[0] for k in shapes)) if shapes else None
    say(f'Part 2: {drawn} networks drawn (seed 20261227), {idle} of them with an idle wire and left out; of the other {sum(words.values())} ({len(lists)} different lists of wires): '
        f'{dict(words)} | closed paths of {span and span[0]} to {span and span[1]} wires; arcs in a half: ' + ', '.join(f'{a}: {v}' for a, v in by_arcs.items())
        + f' | piece of wire 0 with a resistance other than 1: {other}')
    checks.append(('Part 2', set(words) == {'ok'} and (drawn, idle, by_arcs, other, span) == PART2))

    # Part 3
    levels = built_by_paths(M)
    total, all_sizes, all_arcs = Counter(), Counter(), Counter()
    for m in range(1, M + 1):
        start = time.time()
        shapes, equations, count, ranks, fails, sizes, arcs = level(m, levels[m])
        no = line_verdict(m, shapes, equations, count, ranks, fails, sizes, arcs)
        checks.append((f'Part 3 with {m} wires', not no))
        total.update(count)
        all_sizes.update(sizes)
        all_arcs.update(arcs)
        asked = REFEREE.get(m, ('none',) * 3)
        two_cuts = count['matchings'] - count['different tables'] + count['different tables and the same cost for every two cuts']
        say(f'm = {m}: shapes {shapes}, tables equal to the node equations for no cut, one cut and two cuts in {equations} | matchings that agree uncut and after single cuts '
            f'{count["matchings"]}, of these with different tables {count["different tables"]} (a referee\'s program: {asked[0]} and {asked[1]}) | entries of h that differ '
            f'{count["entries that differ"]}, of these with the same cost for the cut of both wires {count["of these with the same cost"]} | matchings that agree after every pair of '
            f'cuts as well {two_cuts} (pairs_by_paths.py: {EXPECTED[m][4] if m in EXPECTED else "none"}), {count["different tables and the same cost for every two cuts"]} of them with '
            f'different tables | independent closed paths among the changed wires (first network and second network): '
            + (', '.join(f'{a} and {b}: {v}' for (a, b), v in sorted(ranks.items())) or 'none')
            + f' | one closed path in both {count["one closed path in both"]} (the referee\'s program: {asked[2]}), with '
            + (', '.join(f'{k} wires: {v}' for k, v in sorted(sizes.items())) or 'none') + '; arcs in a half (first network and second network): '
            + (', '.join(f'{a} and {b}: {v}' for (a, b), v in sorted(arcs.items())) or 'none')
            + f'; changed pairs of wires on them {count["changed pairs on such paths"]}, failures of a step {dict(fails) if fails else 0} | as asked: '
            + ('True' if not no else 'False (' + '; '.join(no) + ')') + f' | {time.time() - start:.0f} s')
    say(f'in all, up to {M} wires: matchings {total["matchings"]}, with different tables {total["different tables"]}, entries that differ {total["entries that differ"]}, of these '
        f'with the same cost for the cut of both wires {total["of these with the same cost"]} | one closed path in both {total["one closed path in both"]}, changed pairs on them '
        f'{total["changed pairs on such paths"]} | wires on the closed path: ' + ', '.join(f'{k}: {v}' for k, v in sorted(all_sizes.items()))
        + ' | arcs in a half (first network and second network): ' + ', '.join(f'{a} and {b}: {v}' for (a, b), v in sorted(all_arcs.items())))
    if M == 8:
        checks.append(('the sums of Part 3', (dict(all_sizes), dict(all_arcs)) == TOTAL))
    say('asked for: every control as stated | Part 1: (9) in every entry, the wrong formula failing in every entry between two wires and in no other, the number of entries as written '
        'into the program | Part 2: every network with current in every wire passes every step, and the numbers of the line as written in | Part 3, for every number of wires: the '
        'tables of every shape equal to the node equations; the three counts equal to those of the referee\'s program; the matchings that agree after every pair of cuts as many as '
        'pairs_by_paths.py finds, so none of them with different tables; no entry that differs with the same cost for the cut of both wires; as many independent closed paths among '
        'the changed wires in the one network as in the other; no step of the proof failing where they are one closed path in both, and none of these matchings left out; and the '
        'other numbers of the line as written into the program')
    failed = [name for name, fine in checks if not fine]
    say(f'networks with up to {M} wires | not as asked: {", ".join(failed) if failed else "nothing"} | run time {time.time() - began:.0f} s')
    say(f'ALL CHECKS HOLD: {not failed}')
    target.write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    return 0 if not failed else 1


if __name__ == '__main__':
    sys.exit(main())
