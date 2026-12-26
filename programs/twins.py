"""Twins (EXCLUSIONS.md, section on Statement 6, "Twins" and "Classes and the core"): two wires with current of which no flow can use one without the other.

For two wires i and j with current the text proves that four things say the same.  This program works each of them out from its own definition and compares:
  (a) the cut of both costs what the cut of either costs alone, K_ij = K_i = K_j   (node equations in exact fractions, net.py);
  (b) every flow has the same size in both: f_j = f_i for every flow f, or f_j = -f_i for every flow f   (on a basis of the flows, found by solving the conservation
      conditions of all points but the terminals in exact fractions);
  (c) the two lie on exactly the same ways   (every way listed by a search);
  (d) with the terminals joined into one point, the network is in more pieces without the two than with them   (pieces counted).
Then it takes the networks with current in every wire in which some wires are twins, and compares three conductances for sets of classes of twins: after one wire of each
class of the set is cut; after every wire of those classes is cut; and of the core after its wires for those classes are cut (the core: one wire for each class, with the
resistances of the class added up, the other wires of the class shrunk to points).  It also asks that the core has no twins and that no wire of it joins a point to itself.
Two things this run does not test (EXCLUSIONS.md says who tested them): in the drawings used here twins always point the same way, so the case f_j = -f_i of (b) does
not come up; and only sets of at least one class are compared, so the conductance of the uncut core is not held against that of the network.

usage: python twins.py [M [ROWS [OUTPUT]]]
       every shape with up to M wires (default 7) in which every wire lies on a way: once with all resistances 1, and ROWS times (default 2) with resistances drawn from
       1, 2 and 3.  The shapes are the list of certificates.built_by_paths, the list of pairs_by_paths.py.  The last line says whether every comparison held.
Written by Claude Fable 5.2 (made by Anthropic), 26 December 2026.  After the second round of referees only this opening comment was changed.
"""
import os
import random
import sys
import time
from fractions import Fraction
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import net                    # noqa: E402
import certificates as cert   # noqa: E402

SEED = 20261226


def ways(edges, n):
    """Every path from point 0 to point 1 that passes no point twice, as the set of its wires."""
    at = [[] for _ in range(n)]
    for k, (u, v) in enumerate(edges):
        at[u].append((v, k))
        at[v].append((u, k))
    found = []

    def go(p, seen, used):
        if p == 1:
            found.append(frozenset(used))
            return
        for q, k in at[p]:
            if q not in seen:
                go(q, seen | {q}, used + [k])

    go(0, {0}, [])
    return found


def pieces(edges, n, without=()):
    """Number of pieces of the network with its two terminals joined into one point, the wires in `without` taken out."""
    head = list(range(n))
    head[1] = 0

    def top(p):
        while head[p] != p:
            head[p] = head[head[p]]
            p = head[p]
        return p

    for k, (u, v) in enumerate(edges):
        if k not in without:
            a, b = top(u), top(v)
            if a != b:
                head[a] = b
    return len({top(p) for p in range(n)})


def flows(edges, n):
    """A basis of the flows: the patterns f with as much coming in as going out at every point but the terminals.  f[k] counts from the first end of wire k to its second."""
    m = len(edges)
    rows = []
    for p in range(2, n):
        row = [Fraction(0)] * m
        for k, (u, v) in enumerate(edges):
            if u == p:
                row[k] += 1
            if v == p:
                row[k] -= 1
        rows.append(row)
    lead = []
    r = 0
    for c in range(m):
        piv = next((x for x in range(r, len(rows)) if rows[x][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        p = rows[r][c]
        rows[r] = [x / p for x in rows[r]]
        for x in range(len(rows)):
            if x != r and rows[x][c] != 0:
                f = rows[x][c]
                rows[x] = [a - f * b for a, b in zip(rows[x], rows[r])]
        lead.append(c)
        r += 1
    basis = []
    for c in range(m):
        if c in lead:
            continue
        f = [Fraction(0)] * m
        f[c] = Fraction(1)
        for x, lc in enumerate(lead):
            f[lc] = -rows[x][c]
        basis.append(f)
    for f in basis:                                               # each one is conserved at every point but the terminals
        for p in range(2, n):
            assert sum(f[k] * ((u == p) - (v == p)) for k, (u, v) in enumerate(edges)) == 0
    return basis


def core_of(edges, n, res, classes):
    """One wire for each class with the summed resistance, the other wires of the class shrunk to points.  Returns its wires, its number of points, its resistances."""
    head = list(range(n))

    def top(p):
        while head[p] != p:
            head[p] = head[head[p]]
            p = head[p]
        return p

    for cl in classes:
        for k in cl[1:]:
            a, b = top(edges[k][0]), top(edges[k][1])
            if a != b:
                head[a] = b
    assert top(0) != top(1), 'the terminals fell together'
    name = {top(0): 0, top(1): 1}
    for p in range(n):
        name.setdefault(top(p), len(name))
    wires = [(name[top(edges[cl[0]][0])], name[top(edges[cl[0]][1])]) for cl in classes]
    return wires, len(name), [sum(res[k] for k in cl) for cl in classes]


def one_network(edges, n, res, rng, tally):
    m = len(edges)
    g = [Fraction(1, r) for r in res]
    memo = {}

    def after(cut):
        cut = frozenset(cut)
        if cut not in memo:
            memo[cut] = net.conductance(edges, g, cut)
        return memo[cut]

    C = after(())
    K = [C - after((k,)) for k in range(m)]
    live = [k for k in range(m) if K[k] != 0]
    W = ways(edges, n)
    on = [frozenset(x for x, w in enumerate(W) if k in w) for k in range(m)]
    basis = flows(edges, n)
    whole = pieces(edges, n)
    twins = []
    for i, j in combinations(live, 2):
        a = K[i] == K[j] and C - after((i, j)) == K[i]
        b = all(f[j] == f[i] for f in basis) or all(f[j] == -f[i] for f in basis)
        c = on[i] == on[j]
        d = pieces(edges, n, (i, j)) > whole
        tally['pairs'] += 1
        if a == b == c == d:
            tally['pairs_agree'] += 1
        else:
            tally['bad'].append(('pair', edges, res, i, j, a, b, c, d))
        if c:
            twins.append((i, j))
            tally['twins'] += 1
    if len(live) < m:
        tally['idle'] += 1
        return
    tally['active'] += 1
    if not twins:
        return
    tally['with_twins'] += 1
    classes = []
    for k in range(m):
        for cl in classes:
            if on[cl[0]] == on[k]:
                cl.append(k)
                break
        else:
            classes.append([k])
    wires, points, core_res = core_of(edges, n, res, classes)
    core_g = [Fraction(1, r) for r in core_res]
    core_ways = ways(wires, points)
    core_on = [frozenset(x for x, w in enumerate(core_ways) if k in w) for k in range(len(wires))]
    plain = all(u != v for u, v in wires) and len(set(core_on)) == len(wires) and len(core_ways) == len(W)
    tally['cores'] += 1
    tally['cores_plain'] += plain
    if not plain:
        tally['bad'].append(('core', edges, res, classes))
    k = len(classes)
    sets = [s for size in (1, 2) for s in combinations(range(k), size)]
    if k <= 5:
        sets += [s for size in range(3, k + 1) for s in combinations(range(k), size)]
    else:
        seen, first = set(sets), len(sets)
        while len(sets) < first + 8:
            s = tuple(sorted(rng.sample(range(k), rng.randint(3, k))))
            if s not in seen:
                seen.add(s)
                sets.append(s)
        tally['sampled'] += 1
    for s in sets:
        one = after([classes[x][0] for x in s])
        every = after([w for x in s for w in classes[x]])
        core = net.conductance(wires, core_g, frozenset(s))
        tally['sets'] += 1
        if one == every == core:
            tally['sets_agree'] += 1
        else:
            tally['bad'].append(('set', edges, res, classes, s, one, every, core))


def main():
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    ROWS = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    out_name = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, 'twins.txt' if (M, ROWS) == (7, 2) else f'twins_{M}_{ROWS}.txt')
    if os.environ.get('LAB_SHORT') != '1':
        cert.low_priority()
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)

    t0 = time.time()
    rng = random.Random(SEED)
    levels = cert.built_by_paths(M)
    names = ('pairs', 'pairs_agree', 'twins', 'idle', 'active', 'with_twins', 'cores', 'cores_plain', 'sets', 'sets_agree', 'sampled')
    total = dict.fromkeys(names, 0)
    total['bad'] = []
    say(f'twins: every shape with up to {M} wires in which every wire lies on a way; all resistances 1, and {ROWS} draws of resistances from 1, 2, 3 for each shape (seed {SEED})')
    for m in range(1, M + 1):
        for kind in ('all resistances 1', 'resistances drawn from 1, 2, 3'):
            tally = dict.fromkeys(names, 0)
            tally['bad'] = total['bad']
            count = 0
            for edges, n in levels[m]:
                rows = [[1] * m] if kind == 'all resistances 1' else [[rng.randint(1, 3) for _ in range(m)] for _ in range(ROWS)]
                for res in rows:
                    count += 1
                    one_network(edges, n, res, rng, tally)
            for key in names:
                total[key] += tally[key]
            say(f'{m} wires, {kind}: {count} networks ({len(levels[m])} shapes), {tally["idle"]} with an idle wire | pairs of wires with current: {tally["pairs"]}, '
                f'twins among them {tally["twins"]}, (a) (b) (c) (d) say the same in {tally["pairs_agree"]} | networks with current in every wire and twins: {tally["with_twins"]}, '
                f'core without twins, without a wire from a point to itself and with as many ways in {tally["cores_plain"]} | sets of classes compared: {tally["sets"]}, '
                f'the three conductances equal in {tally["sets_agree"]} ({tally["sampled"]} networks with more than 5 classes: sets of one and two classes and 8 drawn larger sets)')
    say(f'together: pairs {total["pairs"]}, twins {total["twins"]}, agreeing {total["pairs_agree"]} | cores {total["cores"]}, as they should be {total["cores_plain"]} | '
        f'sets {total["sets"]}, equal {total["sets_agree"]}')
    for bad in total['bad'][:10]:
        say('FAILED: ' + repr(bad))
    say(f'run time {time.time() - t0:.0f} s')
    good = (not total['bad'] and total['pairs'] == total['pairs_agree'] > 0 and total['twins'] > 0 and total['cores'] == total['cores_plain'] > 0
            and total['sets'] == total['sets_agree'] > 0)
    say(f'ALL COMPARISONS HOLD: {good}')
    with open(out_name, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
