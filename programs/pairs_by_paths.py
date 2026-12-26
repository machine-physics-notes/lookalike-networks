"""Every pair of networks with current in every wire, up to M wires: does a pair that agrees up to two cuts differ later?

The search over pairs in partner_search.py goes through every list of pairs of points and stops at 8 wires.  This program reaches
further by building the networks wire by wire and by comparing tables instead of solving every cut:

  1. The shapes.  A path between the terminals, then one more path at a time between two different points that are already there; one of
     each shape is kept (certificates.py: built_by_paths), and the shapes with an idle wire are dropped.
  2. For a shape with current in every wire, the table h of EXCLUSIONS.md, Statement 4, by exact fractions: h_ii = 1/K_i, where K_i
     is what the cut of wire i takes from the conductance C, and for two wires
         K_ij = (K_i + K_j - 2 h_ij K_i K_j) / (1 - h_ij^2 K_i K_j),
     what the cut of both takes (K_i if the denominator is zero: then either cut stops the current in the other wire).  For a
     sample of pairs K_ij is compared with the node equations solved after the two cuts (exact.py).
  3. Two shapes can only be matched if they have the same C, the same list of K_i and the same rows of K_ij up to order; shapes are
     grouped by that.  Inside a group every matching of the wires of A with the wires of B is listed under which K_i and K_ij agree
     throughout: these are all the ways in which A and B agree up to two cuts.  Wires of A that can be exchanged without changing
     its table h (same h_ii, same h_ik for every third wire k; then h is unchanged by the exchange) are taken in one order only.
  4. For every such matching the two tables h are compared.  If they are equal, the two networks have the same conductance after
     every set of cuts (Statement 3, step 7).  If they differ anywhere, the pair is printed and every set of three or more cuts
     is solved in both networks.

Checks that the last line depends on.  A control: the two tables for seven wires of certificates.py (part 5), which belong to no
network, agree up to two cuts and differ, are put through steps 2 to 4 first, and some matching of them has to come out with
different tables.  The numbers of every line have to be those written into this program (EXPECTED): they are this program's own
earlier counts; a referee's separate program gave the same up to 10 wires, and a second referee's search through every list of
pairs of points and every matching gave the same shapes, groups and matchings for 2 to 7 wires.  For 11 wires they are this
program's alone.  K_ij is held against the node equations for one pair of cuts in each of the first 40 shapes with each number
of wires, and for a pair in which one cut reverses the current in the other wire in each of the first 40 shapes that have one.
partner_search.txt has to be there.

The method, with the shortcut for wires that can be exchanged, is that of a referee session (Claude Opus 5.6), whose own program gave
the same counts up to 10 wires.  This program was written afresh by Claude Fable 5.2 from certificates.py.

usage: python pairs_by_paths.py [M, default 9]         (exit 0 only if everything holds; output kept in pairs_by_paths.txt)
"""
import itertools
import math
import random
import re
import sys
import time
from fractions import Fraction as F
from pathlib import Path

from certificates import built_by_paths, seven_wires, shapes_of_the_search, table
from exact import solve

HERE = Path(__file__).resolve().parent
EXPECTED = {            # shapes with current in every wire, with a reversal, groups, ordered pairs with a matching, matchings, matchings with a reversal in the first network
    1: (1, 0, 1, 1, 1, 0),
    2: (2, 0, 2, 2, 4, 0),
    3: (4, 0, 4, 4, 16, 0),
    4: (11, 0, 10, 13, 100, 0),
    5: (30, 0, 24, 42, 558, 0),
    6: (100, 2, 68, 180, 4222, 4),
    7: (349, 20, 198, 817, 30982, 78),
    8: (1353, 151, 643, 4167, 273150, 1122),
    9: (5543, 1025, 2252, 22311, 2456848, 14776),
    10: (24030, 6382, 8535, 125398, 24947611, 179223),
    11: (108831, 38428, 34915, 724273, 262454953, 2126841),
}


def groups_of_the_search():
    """For each number of wires, the number of groups of shapes with the same conductances after at most two cuts that
    partner_search.txt gives (found there by solving every cut)."""
    out, m = {}, None
    path = HERE.parent / 'partner_search.txt'
    if path.exists():
        for line in path.read_text(encoding='utf-8').splitlines():
            head = re.match('m = ([0-9]+): networks gone through', line)
            if head:
                m = int(head.group(1))
            hit = re.search('groups of shapes with the same conductances after at most two cuts: ([0-9]+)', line)
            if hit and m is not None:
                out[m] = int(hit.group(1))
    return out


def losses(C, h):
    """K_i and the table K_ij of a network with current in every wire, and whether a single cut reverses a current."""
    m = len(h)
    K = [1 / h[i][i] for i in range(m)]
    two = [[None] * m for _ in range(m)]
    reversal = False
    for i in range(m):
        for j in range(m):
            if i == j:
                two[i][i] = K[i]
                continue
            den = 1 - h[i][j] ** 2 * K[i] * K[j]
            two[i][j] = K[i] if den == 0 else (K[i] + K[j] - 2 * h[i][j] * K[i] * K[j]) / den
            reversal = reversal or h[i][j] * K[i] > 1
    return K, two, reversal


def classes(h):
    """For each wire the first wire it can be exchanged with (itself if none before it)."""
    m = len(h)
    first = []
    for i in range(m):
        first.append(next(j for j in range(i + 1) if j == i or (h[i][i] == h[j][j] and all(h[i][k] == h[j][k] for k in range(m) if k not in (i, j)))))
    return first


def net_of(C, h):
    """What steps 3 and 4 need of a table h."""
    K, two, reversal = losses(C, h)
    net = {'C': C, 'h': h, 'K': K, 'two': two, 'reversal': reversal, 'first': classes(h), 'rows': [tuple(sorted(row)) for row in two]}
    net['key'] = (C, tuple(sorted(K)), tuple(sorted(net['rows'])))
    return net


def differ(A, B, f):
    """Whether the tables of A and B differ under the matching f."""
    m = len(f)
    return any(A['h'][a][b] != B['h'][f[a]][f[b]] for a in range(m) for b in range(a))


def control():
    """The two tables for seven wires of certificates.py, part 5, through steps 2 to 4: (same group, matchings, of these with different tables)."""
    C, _, h, _ = seven_wires()
    A, B = net_of(C, h['A']), net_of(C, h['B'])
    same = A['key'] == B['key']
    found = [differ(A, B, f) for f in matchings(A, B)] if same else []
    return same, len(found), sum(found)


def matchings(A, B):
    """Every matching f (wire i of A with wire f[i] of B) under which K_i and K_ij agree, exchangeable wires of A in one order."""
    m = len(A['K'])
    f, used = [-1] * m, [False] * m

    def place(i):
        if i == m:
            yield f[:]
            return
        low = -1
        for k in range(i - 1, -1, -1):
            if A['first'][k] == A['first'][i]:
                low = f[k]
                break
        for x in range(low + 1, m):
            if not used[x] and A['K'][i] == B['K'][x] and A['rows'][i] == B['rows'][x] and all(A['two'][i][k] == B['two'][x][f[k]] for k in range(i)):
                f[i], used[x] = x, True
                yield from place(i + 1)
                used[x] = False

    yield from place(0)


def main():
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)

    ok = True
    rng = random.Random(20261225)
    same, tried, different = control()
    say(f'control: the two tables for seven wires of certificates.py (part 5), which agree up to two cuts and differ, put through the same steps: in one group {same}, '
        f'matchings {tried}, of these with different tables {different} (asked for: at least one)')
    ok = ok and same and different > 0
    began = time.time()
    levels = built_by_paths(M)
    say(f'shapes in which every wire lies on a way from terminal to terminal, built by paths in {time.time() - began:.0f} s: '
        + ', '.join(f'{len(levels[m])} with {m} wires' for m in range(1, M + 1)))
    searched, grouped = shapes_of_the_search(), groups_of_the_search()
    found = []
    for m in range(1, M + 1):
        began = time.time()
        groups = {}
        active = with_reversal = sampled = sampled_rev = 0
        for edges, n in levels[m]:
            C, d, h = table(edges, n)
            if h is None:
                continue
            active += 1
            net = net_of(C, h)
            net['edges'], net['n'] = edges, n
            K, two, reversal = net['K'], net['two'], net['reversal']
            with_reversal += reversal
            if m > 1 and sampled < 40:                    # K_ij against the node equations after two cuts
                i, j = rng.sample(range(m), 2)
                ok = ok and two[i][j] == C - solve(edges, (i, j))[0]
                sampled += 1
            if reversal and sampled_rev < 40:             # and for a pair in which the cut of i reverses the current in j
                i, j = next((i, j) for i in range(m) for j in range(m) if i != j and h[i][j] * K[i] > 1)
                ok = ok and two[i][j] == C - solve(edges, (i, j))[0]
                sampled_rev += 1
            groups.setdefault(net['key'], []).append(net)
        pairs = count = with_rev = 0
        for group in groups.values():
            for A in group:
                weight = 1
                for size in {c: A['first'].count(c) for c in set(A['first'])}.values():
                    weight *= math.factorial(size)
                for B in group:
                    here = 0
                    for f in matchings(A, B):
                        here += 1
                        if differ(A, B, f):
                            later = sum(1 for r in range(3, m + 1) for S in itertools.combinations(range(m), r)
                                        if solve(A['edges'], S)[0] != solve(B['edges'], tuple(f[x] for x in S))[0])
                            found.append((A['edges'], B['edges'], f, later))
                            say(f'    DIFFERENT TABLES: {A["edges"]} | {B["edges"]} | matching {f} | sets of three or more cuts with different conductance: {later}')
                    if here:
                        pairs += 1
                        count += here * weight
                        with_rev += here * weight * A['reversal']
        note = ''
        if 2 <= m <= 8:
            ok = ok and m in searched and m in grouped    # partner_search.txt has to be there
        if m in searched:
            ok = ok and searched[m] == active
            note = f' | partner_search.txt has {searched[m]} shapes, the same number: {searched[m] == active}'
        if m in grouped:
            ok = ok and grouped[m] == len(groups)
            note += f', and {grouped[m]} groups, the same number: {grouped[m] == len(groups)}'
        if m in EXPECTED:
            counted = (active, with_reversal, len(groups), pairs, count, with_rev) == EXPECTED[m]
            ok = ok and counted
            note += f' | the numbers of this line as written into the program: {counted}'
        say(f'm = {m}: shapes with current in every wire {active}, with a reversal {with_reversal} | groups with the same conductances up to two cuts {len(groups)} | ordered pairs of '
            f'shapes with a matching {pairs}, matchings {count} (of these with a reversal in the first network: {with_rev}) | matchings under which the tables differ: '
            f'{sum(1 for x in found if len(x[0]) == m)}{note} | K_ij equal to the node equations in {sampled} sampled pairs of cuts and in {sampled_rev} pairs with a '
            f'reversal | {time.time() - began:.0f} s')
    ok = ok and not found
    say('asked for: the control comes out with different tables | no matching of two networks under which the tables differ | the sampled K_ij equal to the node equations | '
        'the numbers of shapes and of groups equal to those of partner_search.txt, which has to be there (2 to 8 wires) | the numbers of every line equal to those written '
        'into the program')
    say(f'ALL CHECKS HOLD: {ok}')
    (HERE.parent / 'pairs_by_paths.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
