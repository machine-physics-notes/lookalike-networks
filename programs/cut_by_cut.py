"""A second program for the question of the page: do the costs of one and two cuts of two wires fix the entry h_ij of the table?

It shares with the other programs here only the list of shapes (certificates.built_by_paths: every network of equal wires with two
terminals in which every wire carries current, one drawing of each).  Everything else is done here from the definitions, with fractions:
potentials by elimination, on the network as it is and without one or two wires.  From these come

    C, K_i = C - C_i, K_ij = C - C_ij,
    the current in every wire after the cut of another one (so: which cut reverses which wire),
    h_ij = (1 - current in j after the cut of i / current in j before) / K_i     (the share of its current that j loses, per unit of cost).

Checked on the way, for every shape: h_ij = h_ji; h_ii = 1/K_i by definition; equation (4) of the page,
K_ij h^2 - 2 h + h_ii + h_jj - K_ij h_ii h_jj = 0; and "h_ij is the larger root exactly if one of the two cuts reverses the other wire".

Three statements are tested inside every group of shapes with the same C and the same list of K_i (a matching that keeps every K_i exists
exactly inside such a group):
    (G)   h_ij is fixed by K_i, K_j and K_ij;
    (R1)  h_ij is fixed by these and the costs of all cuts of two wires that contain i (with the K of the other wire), or the same for j;
    (R)   h_ij is fixed by these and the costs of all cuts of two wires that contain i or j.
For (G) the number of entries "that differ with the same cost" over all matchings is foretold from the clashes, to be held against the
count of every_matching.py, which lists every matching.

Run: python cut_by_cut.py [M, default 9] [output file]      (about 46 solutions of the node equations per shape with 9 wires)
"""
import math
import sys
import time
from collections import defaultdict
from fractions import Fraction

import certificates

ONE = Fraction(1)


def solve(n, wires, cut=()):
    """Terminal 0 at potential 1, terminal 1 at 0.  Returns the conductance and the current in every wire, counted from its first end to its second (0 in a cut wire)."""
    left = [k for k in range(len(wires)) if k not in cut]
    near = defaultdict(list)
    for k in left:
        a, b = wires[k]
        near[a].append(b)
        near[b].append(a)
    reached, todo = {0, 1}, [0, 1]
    while todo:
        x = todo.pop()
        for y in near[x]:
            if y not in reached:
                reached.add(y)
                todo.append(y)
    free = sorted(reached - {0, 1})
    at = {p: k for k, p in enumerate(free)}
    size = len(free)
    rows = [[Fraction(0)] * (size + 1) for _ in range(size)]
    for p in free:
        r = rows[at[p]]
        for q in near[p]:
            r[at[p]] += 1
            if q == 0:
                r[size] += 1
            elif q != 1:
                r[at[q]] -= 1
    for c in range(size):
        pivot = next(r for r in range(c, size) if rows[r][c] != 0)
        rows[c], rows[pivot] = rows[pivot], rows[c]
        head = rows[c][c]
        rows[c] = [x / head for x in rows[c]]
        for r in range(size):
            if r != c and rows[r][c] != 0:
                factor = rows[r][c]
                rows[r] = [x - factor * y for x, y in zip(rows[r], rows[c])]
    pot = {0: ONE, 1: Fraction(0)}
    for p in free:
        pot[p] = rows[at[p]][size]
    current = [Fraction(0)] * len(wires)
    for k in left:
        a, b = wires[k]
        if a in pot:
            current[k] = pot[a] - pot[b]
    C = sum((current[k] if wires[k][0] == 0 else -current[k]) for k in left if 0 in wires[k])
    return C, current


def measure(wires, n):
    """Everything about one network, from cuts."""
    m = len(wires)
    C, v = solve(n, wires)
    if any(x == 0 for x in v):
        return None                                           # a wire without current: not one of the networks in question
    K, h, rev = [None] * m, [[None] * m for _ in range(m)], [[False] * m for _ in range(m)]
    for i in range(m):
        Ci, w = solve(n, wires, (i,))
        K[i] = C - Ci
        assert K[i] > 0
        for j in range(m):
            if j == i:
                h[i][i] = 1 / K[i]
            else:
                ratio = w[j] / v[j]
                rev[i][j] = ratio < 0
                h[i][j] = (1 - ratio) / K[i]
    two = [[None] * m for _ in range(m)]
    for i in range(m):
        for j in range(i):
            two[i][j] = two[j][i] = C - solve(n, wires, (i, j))[0]
    return {'wires': wires, 'n': n, 'C': C, 'K': K, 'h': h, 'rev': rev, 'two': two}


def self_checks(net):
    """Symmetry, equation (4), and the rule for the larger root.  Returns the number of failures of each."""
    m, K, h, two, rev = len(net['K']), net['K'], net['h'], net['two'], net['rev']
    bad = [0, 0, 0]
    larger = 0
    for i in range(m):
        for j in range(i):
            bad[0] += h[i][j] != h[j][i]
            L, a, b, x = two[i][j], h[i][i], h[j][j], h[i][j]
            bad[1] += L * x * x - 2 * x + a + b - L * a * b != 0
            reversal = rev[i][j] or rev[j][i]
            # the two roots are (1 -+ s)/L with s^2 = (L a - 1)(L b - 1); x is the larger one exactly if L x - 1 > 0
            is_larger = L * x - 1 > 0
            bad[2] += is_larger != reversal
            larger += is_larger
    return bad, larger


def ways(sizes, fixed):
    """Number of one-to-one maps that keep K, when the wires in `fixed` (a list of K values, one per wire already placed) are placed."""
    used = defaultdict(int)
    for x in fixed:
        used[x] += 1
    return math.prod(math.factorial(sizes[x] - used[x]) for x in sizes)


def level(m, shapes, say):
    start = time.time()
    groups = defaultdict(list)
    bad, larger_all, with_larger = [0, 0, 0], 0, 0
    live = 0
    for wires, n in shapes:
        net = measure(wires, n)
        if net is None:
            continue
        live += 1
        b, larger = self_checks(net)
        bad = [x + y for x, y in zip(bad, b)]
        larger_all += larger
        with_larger += larger > 0
        groups[(net['C'], tuple(sorted(net['K'])))].append(net)
    clashes = {'G': [], 'R1': [], 'R': []}
    entries = 0
    for (C, Ks), group in groups.items():
        sizes = defaultdict(int)
        for x in Ks:
            sizes[x] += 1
        seen = {'G': defaultdict(dict), 'R1': defaultdict(dict), 'R': defaultdict(dict)}
        for s, net in enumerate(group):
            K, h, two = net['K'], net['h'], net['two']
            for i in range(m):
                for j in range(i):
                    x = h[i][j]
                    hi, lo = (i, j) if (K[i], i) >= (K[j], j) else (j, i)
                    g = (K[hi], K[lo], two[i][j])
                    seen['G'][g].setdefault(x, []).append((s, i, j))
                    row = {}
                    for a, other in ((i, j), (j, i)):
                        row[a] = tuple(sorted((K[k], two[a][k]) for k in range(m) if k != i and k != j))
                        seen['R1'][(K[a], K[other], two[i][j], row[a])].setdefault(x, []).append((s, a, other))
                    both = [tuple(sorted((K[k], two[a][k], two[b][k]) for k in range(m) if k != i and k != j)) for a, b in ((hi, lo), (lo, hi))]
                    r = (g, both[0] if K[hi] != K[lo] else min(both))
                    seen['R'][r].setdefault(x, []).append((s, i, j))
        for name in seen:
            for key, values in seen[name].items():
                if len(values) > 1:
                    clashes[name].append((C, Ks, key, values, group))
        for g, values in seen['G'].items():                      # the entries that every_matching.py must count: ordered pairs of shapes, pairs of wires i > j of the first
            if len(values) > 1:
                same_K = g[0] == g[1]
                fixed = ways(sizes, [g[0], g[1]]) * (2 if same_K else 1)
                places = [len(v) for v in values.values()]
                entries += fixed * (sum(places) ** 2 - sum(p * p for p in places))
    ok = bad == [0, 0, 0]
    say(f'{m} wires: shapes with current in every wire {live}, groups {len(groups)} | pairs of wires with the larger root {larger_all} in {with_larger} shapes | '
        f'h not symmetric {bad[0]}, equation (4) fails {bad[1]}, larger root without a reversal or the reverse {bad[2]} | '
        f'clashes (lists of costs with more than one h): (G) {len(clashes["G"])}, (R1) {len(clashes["R1"])}, (R) {len(clashes["R"])} | '
        f'entries that differ with the same cost, over all matchings, foretold: {entries} | {time.time() - start:.0f} s')
    for name in ('G', 'R1', 'R'):
        for C, Ks, key, values, group in clashes[name][:6]:
            say(f'   ({name}) C = {C}, K list {[str(x) for x in Ks]}')
            say(f'       costs {[str(x) if isinstance(x, Fraction) else [tuple(str(z) for z in y) for y in x] for x in key][:3]}')
            for x, where in values.items():
                s, i, j = where[0]
                net = group[s]
                say(f'       h = {x} at {len(where)} pair(s) of wires, e.g. wires {i} and {j} of {net["wires"]}: reversal {net["rev"][i][j] or net["rev"][j][i]}')
    return ok, clashes, entries, live, len(groups)


def main():
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    out = open(sys.argv[2], 'w', encoding='utf-8') if len(sys.argv) > 2 else None

    def say(text):
        print(text, flush=True)
        if out:
            out.write(text + '\n')
            out.flush()

    certificates.low_priority()
    # controls, with values worked out by hand in the comments
    bridge = [(0, 2), (2, 3), (3, 4), (4, 1), (0, 5), (5, 1), (0, 5), (0, 5), (4, 5)]
    net = measure(bridge, 6)
    # by hand: potentials 7/16 at point 4 and 11/16 at point 5; C = 9/8; cut of a wire of the chain, of one of the three side by side, or of the bridge leaves 1: K = 1/8;
    # cut of 4-1 leaves 13/17, cut of 5-1 leaves 13/25; without 4-1 and the bridge, or without 4-1 and a wire of the chain, only 0-5-1 is left: 3/4.
    want = (Fraction(9, 8), [Fraction(1, 8)] * 3 + [Fraction(9, 8) - Fraction(13, 17), Fraction(1, 8), Fraction(9, 8) - Fraction(13, 25)] + [Fraction(1, 8)] * 3)
    ok = (net['C'], net['K']) == want
    say(f'control: the bridge with arms 1/3, 3, 1, 1 conducts {net["C"]}, the cuts cost {[str(x) for x in net["K"]]} ({"as worked out by hand" if ok else "NOT AS WORKED OUT BY HAND"})')
    got = (net['two'][3][8], net['two'][3][2], net['h'][3][8], net['h'][3][2], net['rev'][3][8], net['rev'][3][2], net['rev'][2][3], net['rev'][8][3])
    want = (Fraction(3, 8), Fraction(3, 8), Fraction(24, 7), Fraction(40, 21), True, False, False, False)
    ok &= got == want
    say(f'control: wires 3 and 8 against wires 3 and 2: cost of both cuts {got[0]} and {got[1]}, h {got[2]} and {got[3]}, the cut of 3 reverses 8: {got[4]}, reverses 2: {got[5]} '
        f'({"as worked out by hand" if got == want else "NOT AS WORKED OUT BY HAND"})')
    # a network cut in two: the path 0-2-1 without its first wire conducts nothing and carries nothing
    got = solve(3, [(0, 2), (2, 1)], (0,))
    ok &= got == (0, [0, 0])
    say(f'control: a path of two wires without the first conducts {got[0]} ({"as asked" if got == (0, [0, 0]) else "NOT AS ASKED"})')
    # two wires side by side and one after them: C = 2/3; currents 1/3, 1/3, 2/3
    got = solve(3, [(0, 2), (0, 2), (2, 1)])
    want = (Fraction(2, 3), [Fraction(1, 3), Fraction(1, 3), Fraction(2, 3)])
    ok &= got == want
    say(f'control: two wires side by side and one after them: {got[0]}, currents {[str(x) for x in got[1]]} ({"as asked" if got == want else "NOT AS ASKED"})')
    # ways: classes of 7, 1 and 1 wires with one wire of the class of 7 and the single wire placed: 6! = 720
    got = ways({'a': 7, 'b': 1, 'c': 1}, ['a', 'b'])
    ok &= got == 720
    say(f'control: matchings that carry one given pair into another, classes of 7, 1, 1: {got} ({"as asked" if got == 720 else "NOT AS ASKED"})')
    levels = certificates.built_by_paths(M)
    # shapes with current in every wire (pairs_by_paths.py) and groups by C and the list of K_i (every_matching.py up to 9 wires, rows_rule.py for 10; none is asked for 11).
    # The groups of pairs_by_paths.py are another thing, groups by the costs of one and two cuts: the same numbers up to 9 wires, 8,535 against 8,529 with 10.
    shapes_want = {2: (2, 2), 3: (4, 4), 4: (11, 10), 5: (30, 24), 6: (100, 68), 7: (349, 198), 8: (1353, 643), 9: (5543, 2252), 10: (24030, 8529), 11: (108831, None)}
    first = {}
    for m in range(2, M + 1):
        good, clashes, entries, live, groups = level(m, levels[m], say)
        ok &= good and live == shapes_want[m][0] and shapes_want[m][1] in (None, groups)
        first[m] = (len(clashes['G']), len(clashes['R1']), len(clashes['R']), entries)
    say('clashes by number of wires, (G), (R1), (R), and the entries foretold: ' + ', '.join(f'{m}: {first[m]}' for m in first))
    say(f'ALL CHECKS HOLD: {bool(ok)}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
