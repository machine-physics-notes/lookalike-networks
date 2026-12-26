"""Does the table h of two networks differ only where the cost of two cuts differs?  It does up to 8 wires and not with 9.

THE STATEMENT TESTED.  A and B are networks of equal wires with two terminals and current in every wire, with the same conductance
C, and their wires are matched one to one by f so that every K_i agrees (K_i: what the cut of wire i takes from C).  Then for every
two wires i, j
        h^A_ij != h^B_f(i)f(j)   implies   K^A_ij != K^B_f(i)f(j),
where h is the table of EXCLUSIONS.md, Statement 4, and K_ij is what the cut of both wires takes.  If this held for all such
networks, two of them that agree up to two cuts would have the same table h and so agree after every set of cuts.

WHAT WAS FOUND.  The plan below was written before the first run with 9 wires, and that run asked for no exception.  It found
4,320 entries with different h and the same cost, all of them in one network matched with itself: the bridge BRIDGE below, in which
the wire across and the wires of the chain cost the same alone and together with wire 3, while the cut of wire 3 reverses the current
in the wire across only.  cut_by_cut.py finds the same network with a solver of its own and foretells the 4,320 from it.  This
version of the program asks for exactly that with 9 wires, and for no such entry with fewer; so its last line says True when the
exception is found as described, not when there is none.

THE PLAN, written before the first run with 9 wires.
  Domain: every two shapes with at most M wires and current in every wire, one network of each shape (certificates.built_by_paths),
    a shape with itself included, under every matching of the wires that keeps C and every K_i.  Two different shapes are taken in
    both orders, as (A, B) and as (B, A).
  A counterexample: one entry (pair of networks, matching, i, j) with different h and the same cost.  All are counted; the first
    five are printed in full.
  The last line says True only if: C, every K_i and every K_ij of every shape are what the node equations give when the network is
    solved with those wires cut (exact.py); for up to 8 wires the numbers of matchings, of matchings with different tables, of
    entries that differ and of matchings that agree after two cuts are those of one_path.py; for 9 and 10 wires the number of shapes
    and of matchings that agree after two cuts are those of pairs_by_paths.py; and the controls come out as asked.
    (Changed after the first run with 9 wires, see above: up to 8 wires no entry with the same cost; with 9 wires 4,320, all in
    BRIDGE with itself; and no matching in which every changed entry has the same cost.)
  The run is finite, so there is no stopping rule.  A crash, a missing line or a count that is not as asked is inconclusive.
  Recorded besides, not part of the verdict: for every matching with different tables, how many independent closed paths there
    are among the changed wires in A and in B.

HOW IT COUNTS.  The tables are exact fractions (certificates.table; K_ij from h by equation (4), pairs_by_paths.losses), turned
into whole numbers, the same number for the same fraction.  The matchings of a pair of networks are numbered and worked through
in blocks with numpy.  For up to 6 wires every pair is also counted one matching at a time in plain Python (the second count).

usage: python every_matching.py [M, default 9] [file for the output]      (the stored run with 9 took about two minutes on one process;
       an earlier run on a busy machine took 18; nearly all of it is the 6,363,726 matchings with 9 wires)
"""
import itertools
import math
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

from certificates import built_by_paths, low_priority, seven_wires, table
from exact import solve
from pairs_by_paths import EXPECTED as PAIRS, losses

# from the stored output of one_path.py: matchings, with different tables, entries that differ
ONE_PATH = {1: (1, 0, 0), 2: (4, 0, 0), 3: (16, 0, 0), 4: (132, 32, 128), 5: (670, 112, 448), 6: (7942, 3720, 22400),
            7: (53498, 22516, 167008), 8: (731952, 458802, 4502416)}
RANKS8 = {(1, 1): 73184, (2, 2): 142202, (3, 3): 96856, (4, 4): 62240, (5, 5): 45152, (6, 6): 39168}
BLOCK = 30000
# the one network with 9 wires in which an entry differs at the same cost: terminals 0 and 1; a chain 0-2-3-4, three wires 0-5 side by side, 4-1, 5-1, and 4-5 across
BRIDGE = [(0, 2), (2, 3), (3, 4), (4, 1), (0, 5), (5, 1), (0, 5), (0, 5), (4, 5)]
SAME_COST = {9: 4320}                           # entries that differ with the same cost, foretold by cut_by_cut.py
_perms = {}


def perms(s):
    if s not in _perms:
        _perms[s] = np.array(list(itertools.permutations(range(s))), dtype=np.intp).reshape(-1, s)
    return _perms[s]


def net(edges, n):
    """A network with its tables as fractions, or None if a wire is idle."""
    got = table(edges, n)
    if got is None or got[2] is None:
        return None
    C, d, h = got
    K, two, _ = losses(C, h)
    return {'edges': edges, 'n': n, 'C': C, 'h': h, 'K': K, 'two': two, 'rank': {}}


def node_check(edges, C, K, two):
    """C, every K_i and every K_ij against the node equations with those wires cut."""
    m = len(edges)
    if solve(edges)[0] != C:
        return False
    for i in range(m):
        if C - solve(edges, frozenset([i]))[0] != K[i]:
            return False
        for j in range(i):
            cost = C - solve(edges, frozenset([i, j]))[0]
            if cost != two[i][j] or cost != two[j][i]:
                return False
    return True


def code(group):
    book = {}
    for X in group:
        X['hid'] = np.array([[book.setdefault(('h', y), len(book)) for y in row] for row in X['h']], dtype=np.int32)
        X['twoid'] = np.array([[book.setdefault(('k', y), len(book)) for y in row] for row in X['two']], dtype=np.int32)


def rank(X, bits):
    """The number of independent closed paths among the wires whose bits are set."""
    if bits not in X['rank']:
        parent, r = {}, 0

        def find(x):
            while parent.setdefault(x, x) != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for k, (p, q) in enumerate(X['edges']):
            if bits >> k & 1:
                a, b = find(p), find(q)
                if a == b:
                    r += 1
                else:
                    parent[a] = b
        X['rank'][bits] = r
    return X['rank'][bits]


def classes(A, B, m):
    kinds = sorted(set(A['K']))
    mine = [np.array([i for i in range(m) if A['K'][i] == x], dtype=np.intp) for x in kinds]
    theirs = [np.array([i for i in range(m) if B['K'][i] == x], dtype=np.intp) for x in kinds]
    return mine, theirs


def count_pair(A, B, m, tot, ranks, found):
    """All matchings of A with B that keep every K_i, in blocks."""
    mine, theirs = classes(A, B, m)
    N = math.prod(math.factorial(len(t)) for t in theirs)
    hA, tA, hB, tB = A['hid'], A['twoid'], B['hid'], B['twoid']
    up = np.triu(np.ones((m, m), dtype=bool), 1)
    weights = 1 << np.arange(m, dtype=np.int64)
    for start in range(0, N, BLOCK):
        rest = np.arange(start, min(N, start + BLOCK), dtype=np.int64)
        f = np.empty((len(rest), m), dtype=np.intp)
        for part, image in zip(mine, theirs):
            fact = math.factorial(len(part))
            f[:, part] = image[perms(len(part))[rest % fact]]
            rest = rest // fact
        differ = hB[f[:, :, None], f[:, None, :]] != hA[None]
        same_cost = tB[f[:, :, None], f[:, None, :]] == tA[None]
        changed = (differ & up).sum(axis=(1, 2))
        same = (differ & same_cost & up).sum(axis=(1, 2))
        tot['matchings'] += len(f)
        tot['agree after two cuts'] += int((same_cost | ~up).all(axis=(1, 2)).sum())
        hit = changed > 0
        tot['different tables'] += int(hit.sum())
        tot['entries that differ'] += int(changed.sum())
        tot['of these with the same cost'] += int(same.sum())
        tot['different tables and the same cost for every two cuts'] += int((hit & (same == changed)).sum())
        if same.any() and len(found) < 5:
            for r in np.nonzero(same)[0][:5 - len(found)]:
                i, j = (int(x) for x in np.argwhere(differ[r] & same_cost[r] & up)[0])
                found.append({'A': A['edges'], 'B': B['edges'], 'matching': [int(x) for x in f[r]], 'wires': (i, j),
                              'h in A': str(A['h'][i][j]), 'h in B': str(B['h'][int(f[r][i])][int(f[r][j])]), 'cost': str(A['two'][i][j])})
        if hit.any() and A['edges'] is not None:
            rows = differ[hit].any(axis=2)
            bits_a = (rows * weights).sum(axis=1)
            bits_b = (rows * (1 << f[hit].astype(np.int64))).sum(axis=1)
            both, n = np.unique(bits_a * (1 << m) + bits_b, return_counts=True)
            for c, k in zip(both.tolist(), n.tolist()):
                ranks[(rank(A, c >> m), rank(B, c & ((1 << m) - 1)))] += k


def slow_pair(A, B, m, tot):
    """The same count, one matching at a time, with the fractions themselves."""
    kinds = sorted(set(A['K']))
    mine = [[i for i in range(m) if A['K'][i] == x] for x in kinds]
    theirs = [[i for i in range(m) if B['K'][i] == x] for x in kinds]
    f = [0] * m
    for choice in itertools.product(*(itertools.permutations(t) for t in theirs)):
        for part, image in zip(mine, choice):
            for i, x in zip(part, image):
                f[i] = x
        changed = same = other = 0
        for a in range(m):
            for b in range(a):
                dh = A['h'][a][b] != B['h'][f[a]][f[b]]
                dk = A['two'][a][b] != B['two'][f[a]][f[b]]
                changed += dh
                same += dh and not dk
                other += dk
        tot['matchings'] += 1
        tot['agree after two cuts'] += other == 0
        tot['different tables'] += changed > 0
        tot['entries that differ'] += changed
        tot['of these with the same cost'] += same
        tot['different tables and the same cost for every two cuts'] += changed > 0 and same == changed


def level(m, shapes, second=False):
    groups, good, shapes_in = {}, 0, 0
    for edges, n in shapes:
        one = net(edges, n)
        if one is None:
            continue
        shapes_in += 1
        good += node_check(edges, one['C'], one['K'], one['two'])
        groups.setdefault((one['C'], tuple(sorted(one['K']))), []).append(one)
    tot, ranks, found, tot2, where = Counter(), Counter(), [], Counter(), Counter()
    for group in groups.values():
        code(group)
        for A in group:
            for B in group:
                before = tot['of these with the same cost']
                count_pair(A, B, m, tot, ranks, found)
                if tot['of these with the same cost'] > before:
                    where[(tuple(A['edges']), tuple(B['edges']))] += tot['of these with the same cost'] - before
                if second:
                    slow_pair(A, B, m, tot2)
    return shapes_in, good, len(groups), tot, ranks, found, tot2, where


def controls(say):
    ok = True

    def asked(text, got, want):
        nonlocal ok
        ok = ok and got == want
        say(f'control: {text}: {got} ' + ('(as asked)' if got == want else f'ASKED FOR {want}'))

    C, drops, tables, fine = seven_wires()
    pair = []
    for name in 'AB':
        K, two, _ = losses(C, tables[name])
        pair.append({'edges': None, 'C': C, 'h': tables[name], 'K': K, 'two': two, 'rank': {}})
    code(pair)
    tot, tot2 = Counter(), Counter()
    for A in pair:                                   # the group of the two tables, every ordered pair, as a level does it
        for B in pair:
            count_pair(A, B, 7, tot, Counter(), [])
            slow_pair(A, B, 7, tot2)
    want = (16, 8, 32, 32, 8)
    keys = ('matchings', 'different tables', 'entries that differ', 'of these with the same cost', 'different tables and the same cost for every two cuts')
    asked('the two tables for seven wires, which agree up to two cuts and differ: matchings, with different tables, entries that differ, of these with the same cost, matchings with the same cost throughout',
          tuple(tot[k] for k in keys), want)
    asked('the same by the second count', tuple(tot2[k] for k in keys), want)
    shapes = built_by_paths(5)[5]
    first = next(x for x in (net(e, n) for e, n in shapes) if x is not None)
    asked('the node equations on the tables of a network', node_check(first['edges'], first['C'], first['K'], first['two']), True)
    spoiled = [row[:] for row in first['two']]
    spoiled[1][0] = spoiled[0][1] = spoiled[0][1] + 1
    asked('the node equations with one cost of two cuts changed', node_check(first['edges'], first['C'], first['K'], spoiled), False)
    asked('the node equations with another C', node_check(first['edges'], first['C'] + 1, first['K'], first['two']), False)
    ring = {'edges': [(0, 2), (2, 1), (0, 3), (3, 1)], 'rank': {}}
    asked('independent closed paths among the four wires of a ring, among three of them, and among two wires side by side',
          (rank(ring, 0b1111), rank(ring, 0b0111), rank({'edges': [(0, 1), (0, 1)], 'rank': {}}, 0b11)), (1, 0, 1))
    asked('the matchings of a class of four wires are 24 different lists', len({tuple(p) for p in perms(4).tolist()}), 24)
    return ok


def main():
    low_priority()
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent / f'every_matching_{M}.txt'
    lines, t0 = [], time.time()

    def say(text):
        print(text, flush=True)
        lines.append(text)

    ok = controls(say)
    levels = built_by_paths(M)
    say(f'shapes built up to {M} wires after {time.time() - t0:.0f} s')
    total, bad, same_by_m = Counter(), [], {}
    for m in range(1, M + 1):
        t1 = time.time()
        shapes_in, good, groups, tot, ranks, found, tot2, where = level(m, levels[m], second=m <= 6)
        same_by_m[m] = tot['of these with the same cost']
        total.update(tot)
        why = []
        if good != shapes_in:
            why.append('a table is not that of the node equations')
        if tot['different tables and the same cost for every two cuts']:
            why.append('A MATCHING IN WHICH EVERY CHANGED ENTRY HAS THE SAME COST')
        if m in SAME_COST:
            if dict(where) != {(tuple(BRIDGE), tuple(BRIDGE)): SAME_COST[m]}:
                why.append('not the entries with the same cost that cut_by_cut.py foretells, all in the bridge with itself')
        elif m <= 8 and tot['of these with the same cost']:
            why.append('an entry that differs with the same cost, with at most 8 wires')
        elif tot['of these with the same cost']:
            why.append('entries that differ with the same cost (recorded, nothing is asked beyond 9 wires)')
        if any(a != b for a, b in ranks):
            why.append('not as many independent closed paths in the one network as in the other (recorded, not part of the verdict)')
        if m in ONE_PATH and (tot['matchings'], tot['different tables'], tot['entries that differ']) != ONE_PATH[m]:
            why.append('not the counts of one_path.py')
        if m == 8 and dict(ranks) != RANKS8:
            why.append('not the closed paths of one_path.py')
        if m in PAIRS and (shapes_in, tot['agree after two cuts']) != (PAIRS[m][0], PAIRS[m][4]):
            why.append('not the shapes or the matchings that agree after two cuts of pairs_by_paths.py')
        if m <= 6 and tot2 != tot:
            why.append('the second count differs')
        if sum(ranks.values()) != tot['different tables']:
            why.append('matchings with different tables left out of the closed paths')
        hard = [w for w in why if 'recorded' not in w]
        bad += [f'{m} wires: {w}' for w in hard]
        say(f'{m} wires: shapes with current in every wire {shapes_in}, equal to the node equations {good}, groups {groups} | matchings {tot["matchings"]}, '
            f'agree after two cuts {tot["agree after two cuts"]}, with different tables {tot["different tables"]} | entries that differ {tot["entries that differ"]}, '
            f'of these with the same cost {tot["of these with the same cost"]} in {len(where)} pair(s) of networks, matchings in which every changed entry has the same cost '
            f'{tot["different tables and the same cost for every two cuts"]} | independent closed paths among the changed wires (A, B): '
            f'{dict(sorted(ranks.items()))} | {"; ".join(why) if why else "as asked"} | {time.time() - t1:.0f} s')
        for one in found:
            say(f'   an entry that differs with the same cost: {one}')
    say(f'in all, up to {M} wires: matchings {total["matchings"]}, with different tables {total["different tables"]}, entries that differ {total["entries that differ"]}, '
        f'of these with the same cost for the cut of both wires {total["of these with the same cost"]}')
    verdict = ok and not bad
    say(f'not as asked: {"; ".join(bad) if bad else "nothing"}' + ('' if ok else ' | a control') + f' | run time {time.time() - t0:.0f} s')
    say('entries that differ with the same cost, by number of wires: ' + ', '.join(f'{m}: {same_by_m[m]}' for m in same_by_m))
    say(f'ALL CHECKS HOLD: {verdict}')
    out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    sys.exit(0 if verdict else 1)


if __name__ == '__main__':
    main()
