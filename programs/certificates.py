"""One network against every partner: an exact test for Statement 4 of EXCLUSIONS.md and for the question it leaves open.

The question.  A is a two-terminal network of equal wires in which every wire carries current.  Can there be a network B, with any
points and connections, whose wires are matched with those of A, which has the same conductance as A after no cut, after every
single cut and after every pair of matched cuts, and another conductance after some larger set of cuts?

The test (EXCLUSIONS.md, "A test for one network against every partner").  With every wire directed along its current,
    h_ij = <p_i, p_j> / (v_i v_j),      t_ij = h_ij - 1/C
(p_i: the projection of the wire's unit list, v: the drops, C: the conductance; notation of the proof of Statement 3).  The table h
fixes the conductance after every set of cuts.  A partner B has a table with
    1. the same diagonal, h_ii = 1/K_i (K_i: what the cut of wire i costs);
    2. off the diagonal one of two values: that of A, or 2/K_ij - h_ij if that is another number whose square is below h_ii h_jj;
    3. t positive semidefinite;
    4. (sign test)     the difference to the table of A is zero or has entries of both signs;
    5. (weights test)  there are positive weights w with  sum_l t_il w_l t_lj = t_ij,  sum_l t_il w_l = 0,  sum_l w_l = C.
The tables with 1 to 3 are listed exactly, in fractions: the wires are taken one after the other, the row of a new wire is filled
entry by entry, and a row is given up as soon as the squared length that is left for it turns negative (or an entry does not fit a
length that is zero).  If no table but A's own passes 4 and 5, every partner of A has the table of A, so A and the partner have
the same conductance after EVERY set of cuts.  A table that passes everything proves nothing: it need not belong to a network.
The equations in 5 are linear in w.  Wires with the same list (h_ii = h_jj = h_ij, as for wires in a row) enter them only through
the sum of their weights, so the unknowns are these sums.

Who did what.  The tables, tests 1 to 4 and the first five networks are GPT-6's (by OpenAI, in Codex), an AI model, reported on
2026-12-25.  This program was written by Claude Fable 5.2 (by Anthropic), also an AI model, after reading GPT-6's report and its
program.  It differs from that program in three ways: the table h is taken from the projector onto the loops of the network (a
matrix inverse in fractions) and not from solved node equations; the wires are tried in several orders; and test 5 is added.
The node equations (exact.py) are used only to check the table.

Parts.
  1. GPT-6's five networks (12 to 24 wires), drawn again here from its recipe and seed: the numbers of pairs with a reversal and
     of tables with 1 to 3 must be those of its report.  Each is then examined once more with every wire replaced by a row of two
     wires: four times as many pairs with a reversal, and the same number of tables.
  2. 500 random networks from another seed, by the same recipe.
  3. Every network with at most M wires in which every wire carries current.  The networks are built wire by wire: a path between
     the terminals, then one more path at a time between two different points that are already there (every network in which each wire lies
     on a way from terminal to terminal arises so); one of each shape is kept, and those with an idle wire are dropped.  Up to 7
     wires (8 with the word "brute") the list must be the list of shapes of partner_search.py, which goes through every list of
     pairs of points instead.  Up to 8 wires the answer is known from the search over pairs in partner_search.py (no partner
     differs later), so there the tests are on trial.
  4. Checks of the program on itself: the table against the node equations (the five networks of part 1, the networks of part 2
     that qualify, every shape of part 3); the same list of tables in several orders of the wires (part 1: four orders are made,
     and how many of them differ is printed); every network's own table passes test 5, the only solution being the squares of
     its drops added up over wires with the same list (all parts); for every shape with at most 6 wires the tables with 1 to 3
     are listed a second time by going through every choice of the two values and judging positivity by eigenvalues in floating
     point; and the counts of parts 2 and 3 must be the ones written into this program (COUNTS_TWO, HARD_TWO, COUNTS_THREE: its
     own earlier counts; the totals of part 3 were also found by a referee's separate program).
  5. Why tests of this kind cannot settle the question for all networks at once: two tables for seven wires that come from no
     network (found by a referee session, Claude Opus 5.6).  Each is built like the table of a network, from positive drops and
     a set Z of lists perpendicular to the drops that takes the place of the currents in closed paths.  The second passes all
     five tests against the first, every K_i and K_ij is the same, and four of the 35 sets of three cuts cost different amounts.

usage: python certificates.py [M, default 8] [workers, default 1] [brute]
       (needs numpy; exit 0 only if everything holds; output kept in certificates.txt; run times are in that file)
"""
import itertools
import math
import multiprocessing
import re
import random
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from exact import solve
from partner_search import all_active, one_of_each_shape

HERE = Path(__file__).resolve().parent
SIZES = [(8, 12), (9, 14), (10, 16), (12, 20), (14, 24)]            # points and wires of the random networks
REPORTED = [(4, 1), (8, 2), (2, 8), (14, 1), (52, 1)]               # GPT-6's report: pairs with a reversal, tables with 1 to 3
LIMIT = 3000000                                                     # entries tried for one network before the search is given up
COUNTS_TWO = (44, 14, 29, 1, 0)                                     # part 2: qualify, no other table, settled by the sign test, by test 5 only, left over
HARD_TWO = [(16, 60, 56, 3, 0)]                                     # part 2, settled by test 5 only: wires, tables, both signs, one sign, pass test 5
COUNTS_THREE = {                                                    # part 3: shapes, with a reversal, no other table, one sign only, settled by test 5 only
    2: (2, 0, 2, 0, 0), 3: (4, 0, 3, 1, 0), 4: (11, 0, 8, 3, 0), 5: (30, 0, 19, 11, 0), 6: (100, 2, 65, 35, 0), 7: (349, 20, 218, 131, 0),
    8: (1353, 151, 840, 512, 1)}


def inverse(M):
    n = len(M)
    A = [row[:] + [F(int(i == j)) for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return None
        A[c], A[p] = A[p], A[c]
        x = A[c][c]
        A[c] = [a / x for a in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [row[n:] for row in A]


def table(edges, n):
    """(C, d, h) from the projector onto the loops; h is None if a wire is idle; None if the network is in several pieces.
    Points 0 and 1 are the terminals.  d: the drops at voltage 1, signed by the direction in which the wire is written."""
    m = len(edges)
    keep = [p for p in range(n) if p != 1]                          # point 1 is earthed
    at = {p: k for k, p in enumerate(keep)}
    L = [[F(0)] * (n - 1) for _ in range(n - 1)]
    for a, b in edges:
        for p, q in ((a, b), (b, a)):
            if p != 1:
                L[at[p]][at[p]] += 1
                if q != 1:
                    L[at[p]][at[q]] -= 1
    G = inverse(L)
    if G is None:
        return None

    def g(p, q):
        return F(0) if p == 1 or q == 1 else G[at[p]][at[q]]
    R = g(0, 0)                                                     # resistance between the terminals
    d = [(g(a, 0) - g(b, 0)) / R for a, b in edges]
    if any(x == 0 for x in d):
        return 1 / R, d, None
    # the projector onto the loops has the entries [i == j] - (resistance-like term); divided by d_i d_j the directions drop out
    h = [[(F(int(i == j)) - (g(a, c) - g(a, e) - g(b, c) + g(b, e))) / (d[i] * d[j]) + R for j, (c, e) in enumerate(edges)] for i, (a, b) in enumerate(edges)]
    return 1 / R, d, h


def two_values(C, h, two_cuts_may_stop):
    """opt[i][j]: the values a partner may have at (i, j).  None if two cuts can stop the current and that is not wanted."""
    m = len(h)
    opt = [[None] * m for _ in range(m)]
    cost = {}
    for i, j in itertools.combinations(range(m), 2):
        x, a, b = h[i][j], h[i][i], h[j][j]
        det = a * b - x * x
        assert det >= 0
        if det == 0:                                                # the two wires have the same list: one value
            assert x == a == b
            opt[i][j] = opt[j][i] = [x]
            cost[i, j] = 1 / a
            continue
        K = (a + b - 2 * x) / det                                   # what the cut of both costs, from the table
        cost[i, j] = K
        if K == C and not two_cuts_may_stop:
            return None, None
        other = 2 / K - x
        opt[i][j] = opt[j][i] = [x, other] if other != x and other * other < a * b else [x]
    return opt, cost


def tables(C, h, opt, order, limit=LIMIT):
    """Every table with 1 to 3: yields (the changed pairs with the sign of the change, entries tried so far)."""
    m = len(h)
    tried = 0
    stack = [(0, [], [], ())]                                       # wires placed, rows of the unit lower factor, pivots, changes
    while stack:
        k, rows, piv, changes = stack.pop()
        if k == m:
            yield changes, tried
            continue
        i = order[k]
        part = [(0, [], h[i][i] - 1 / C, changes)]                  # entries of the new row fixed, the row, squared length left, changes
        while part:
            j, row, rem, ch = part.pop()
            tried += 1
            if tried > limit:
                raise OverflowError
            if j == k:
                stack.append((k + 1, rows + [row], piv + [rem], ch))
                continue
            w = order[j]
            known = 1 / C + sum(row[l] * rows[j][l] * piv[l] for l in range(j))
            for x in opt[i][w]:
                z = x - known
                if piv[j] == 0:
                    if z != 0:
                        continue
                    t = F(0)
                else:
                    t = z / piv[j]
                left = rem - t * z
                if left < 0:
                    continue
                part.append((j + 1, row + [t], left, ch if x == h[i][w] else ch + ((min(i, w), max(i, w), x > h[i][w]),)))


def orders(h, opt, how_many, seed):
    m = len(h)

    def greedy(first):
        order = list(first)
        while len(order) < m:                                       # few choices first, among those the shortest list (the dearest cut)
            order.append(min((j for j in range(m) if j not in order), key=lambda j: (sum(len(opt[i][j]) for i in order), h[j][j], j)))
        return order
    rng = random.Random(seed)
    out = [greedy([]), sorted(range(m), key=lambda j: (h[j][j], j))]
    while len(out) < how_many:
        out.append(greedy([rng.randrange(m)]))
    return out[:how_many]


def solve_linear(rows):
    """rows: [a_1 .. a_k | b].  (one solution, a basis of the solutions of the equations with b = 0), or None if there is no solution."""
    rows = [r[:] for r in rows]
    k = len(rows[0]) - 1
    pivots = []
    r = 0
    for c in range(k):
        p = next((q for q in range(r, len(rows)) if rows[q][c] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        x = rows[r][c]
        rows[r] = [a / x for a in rows[r]]
        for q in range(len(rows)):
            if q != r and rows[q][c] != 0:
                f = rows[q][c]
                rows[q] = [a - f * b for a, b in zip(rows[q], rows[r])]
        pivots.append(c)
        r += 1
    if any(row[-1] != 0 for row in rows[r:]):
        return None
    one = [F(0)] * k
    for q, c in enumerate(pivots):
        one[c] = rows[q][-1]
    basis = []
    for f in (c for c in range(k) if c not in pivots):
        b = [F(0)] * k
        b[f] = F(1)
        for q, c in enumerate(pivots):
            b[c] = -rows[q][f]
        basis.append(b)
    return one, basis


def weights(C, X):
    """Test 5 for the table X.  Returns (groups of wires with the same list, solution of the linear equations or None)."""
    m = len(X)
    T = [[X[i][j] - 1 / C for j in range(m)] for i in range(m)]
    groups = []
    for i in range(m):
        for grp in groups:
            if X[i][i] == X[grp[0]][grp[0]] == X[i][grp[0]]:
                grp.append(i)
                break
        else:
            groups.append([i])
    rep = [grp[0] for grp in groups]
    rows = []
    for a, i in enumerate(rep):
        for j in rep[a:]:
            rows.append([T[i][l] * T[l][j] for l in rep] + [T[i][j]])
        rows.append([T[i][l] for l in rep] + [F(0)])
    rows.append([F(1)] * len(rep) + [C])
    return groups, solve_linear(rows)


def passes_weights(C, X):
    """'no': the equations have no solution, or their only solution is not positive.  'yes': the only solution is positive.
    'family': more than one solution (then nothing is decided here, and the network counts as left over)."""
    _, sol = weights(C, X)
    if sol is None:
        return 'no'
    one, basis = sol
    if basis:
        return 'family'
    return 'yes' if all(x > 0 for x in one) else 'no'


def examine(edges, n, two_cuts_may_stop, how_many_orders=1, seed=0):
    """What the tests say about one network with current in every wire.  Returns a dict, or a word saying why the network is not taken."""
    got = table(edges, n)
    if got is None:
        return 'in several pieces'
    C, d, h = got
    if h is None:
        return 'a wire without current'
    m = len(edges)
    out = {'reversing': len({(min(i, j), max(i, j)) for i in range(m) for j in range(m) if i != j and h[i][j] > h[i][i]})}        # the cut of i reverses j: 1 - K_i h_ij < 0
    opt, cost = two_values(C, h, two_cuts_may_stop)
    if opt is None:
        return 'two cuts stop the current'
    grp, own = weights(C, h)                                        # the network's own table must pass test 5, with the squares of its drops
    out['own_table_passes'] = (own is not None and not own[1] and own[0] == [sum(d[i] * d[i] for i in g) for g in grp]
                               and passes_weights(C, h) == 'yes')    # and the function that judges the changed tables says so too
    out['free'] = sum(len(opt[i][j]) == 2 for i, j in itertools.combinations(range(m), 2))
    lists = []
    the_orders = orders(h, opt, how_many_orders, seed)
    out['orders'] = len({tuple(order) for order in the_orders})
    for order in the_orders:
        found = []
        try:
            for changes, tried in tables(C, h, opt, order):
                found.append(frozenset(changes))
            lists.append((set(found), tried))
        except OverflowError:
            lists.append(None)
    out['cut_short'] = sum(x is None for x in lists)
    out['same_in_every_order'] = out['cut_short'] == 0 and all(x[0] == lists[0][0] for x in lists)
    if lists[0] is None:
        return out
    out['tables'] = len(lists[0][0])
    out['tried'] = lists[0][1]
    out['one_sign'] = out['both_signs'] = out['pass_weights'] = out['pass_both'] = 0
    for changes in lists[0][0]:
        if not changes:
            continue
        both = len({s for _, _, s in changes}) == 2
        out['both_signs' if both else 'one_sign'] += 1
        X = [row[:] for row in h]
        for i, j, _s in changes:
            X[i][j] = X[j][i] = opt[i][j][1]
        if passes_weights(C, X) != 'no':
            out['pass_weights'] += 1
            out['pass_both'] += both
    return out


def against_node_equations(edges, n):
    """The table h against the node equations: conductance, drops, the cost of every single cut and of every pair of cuts, the current in every wire after
    every single cut, and the pairs with a reversal.  Returns the number of such pairs."""
    C, d, h = table(edges, n)
    C0, v = solve(edges)
    assert C0 == C and v == d, 'conductance or drops'
    m = len(edges)
    _, cost = two_values(C, h, True)
    rev = set()
    for i in range(m):
        Ci, w = solve(edges, frozenset([i]))
        assert C - Ci == 1 / h[i][i], ('single cut', i)
        for j in range(m):
            if j != i:
                assert w[j] == v[j] * (1 - h[i][j] / h[i][i]), ('current after a cut', i, j)
                if w[j] * v[j] < 0:
                    rev.add((min(i, j), max(i, j)))
    for (i, j), K in cost.items():
        assert C - solve(edges, frozenset([i, j]))[0] == K, ('pair of cuts', i, j)
    return len(rev)


def draw(rng, n, m):
    pairs = list(itertools.combinations(range(n), 2))[1:]           # no wire straight between the terminals
    return rng.sample(pairs, m)


def qualifies(edges, n):
    """The recipe of the report: every point has a wire, every wire carries current, some single cut reverses a current, each terminal has at least three
    wires, and no two cuts stop the current.  Returns the result of examine() or a word."""
    if len({p for e in edges for p in e}) != n:
        return 'a point without wire'
    x = examine(edges, n, two_cuts_may_stop=False)
    if isinstance(x, str):
        return x
    if x['reversing'] == 0:
        return 'no reversal'
    if min(sum(t in e for e in edges) for t in (0, 1)) < 3:
        return 'two cuts at a terminal stop the current'
    return x


def settled(x):
    return x['cut_short'] == 0 and x['pass_both'] == 0


def part_one(say):
    say('Part 1: the five networks of the report (seed 2509; for each size the first network that qualifies and is settled by tests 1 to 4)')
    rng = random.Random(2509)
    ok = True
    for (n, m), (rev_reported, tables_reported) in zip(SIZES, REPORTED):
        before = {}
        found = None
        for k in range(100):
            edges = draw(rng, n, m)
            x = qualifies(edges, n)
            if not isinstance(x, str) and x['cut_short'] == 0 and x['both_signs'] == 0:
                found = (k, edges)
                break
            key = x if isinstance(x, str) else 'not settled by tests 1 to 4'
            before[key] = before.get(key, 0) + 1
        if found is None:
            ok = False
            say(f'  {n} points, {m} wires: none found')
            continue
        k, edges = found
        x = examine(edges, n, False, how_many_orders=4, seed=k)
        rev = against_node_equations(edges, n)
        good = (x['reversing'] == rev == rev_reported and x['tables'] == tables_reported and x['same_in_every_order'] and x['own_table_passes']
                and x['both_signs'] == 0 and x['pass_weights'] == 0 and x['orders'] >= 3)
        ok = ok and good
        say(f"  {n} points, {m} wires: draw {k} | pairs with a reversal {x['reversing']} (node equations {rev}, report {rev_reported}) | pairs with two values {x['free']} | "
            f"tables with 1 to 3: {x['tables']} (report {tables_reported}): the network's own, {x['one_sign']} with changes of one sign, {x['both_signs']} with both signs | "
            f"of the others {x['pass_weights']} pass test 5 | the same tables in {x['orders']} different orders of the wires: {x['same_in_every_order']} | table equal to the node equations for 0, 1 and 2 "
            f"cuts: True | as reported and settled: {good}")
        say(f"      draws before it: {dict(sorted(before.items()))}")
        say(f"      wires: {' '.join(f'{a}-{b}' for a, b in edges)}")
        start = time.time()                                         # the same network with every wire replaced by a row of two wires
        rows = [e for k, (a, b) in enumerate(edges) for e in ((a, n + k), (n + k, b))]
        y = examine(rows, n + m, False)
        rev2 = against_node_equations(rows, n + m)
        good = (y['reversing'] == rev2 == 4 * x['reversing'] and y['tables'] == x['tables'] and y['cut_short'] == 0 and y['own_table_passes']
                and y['both_signs'] == 0 and y['pass_weights'] == 0)
        ok = ok and good
        say(f"      with every wire replaced by a row of two wires ({2 * m} wires): pairs with a reversal {y['reversing']} (node equations {rev2}; four times as many: "
            f"{y['reversing'] == 4 * x['reversing']}) | tables with 1 to 3: {y['tables']} (the same number: {y['tables'] == x['tables']}), {y['both_signs']} of them with changes "
            f"of both signs, {y['pass_weights']} of the others pass test 5 | settled as before: {good} | {time.time() - start:.0f} s")
    return ok


def part_two(say, seed=20261225):
    say(f'Part 2: 100 random networks of each size, seed {seed}')
    rng = random.Random(seed)
    ok = True
    total = dict(qualify=0, alone=0, sign=0, weights=0, left=0)
    hard = []
    for n, m in SIZES:
        tally = {}
        for k in range(100):
            edges = draw(rng, n, m)
            x = qualifies(edges, n)
            if isinstance(x, str):
                tally[x] = tally.get(x, 0) + 1
                continue
            rev = against_node_equations(edges, n)
            total['qualify'] += 1
            ok = ok and x['own_table_passes'] and rev == x['reversing']
            if x['cut_short'] or x['pass_both']:
                key = 'LEFT OVER'
                total['left'] += 1
                ok = False
            elif x['tables'] == 1:
                key = 'no other table with 1 to 3'
                total['alone'] += 1
            elif x['both_signs'] == 0:
                key = 'other tables, all with changes of one sign'
                total['sign'] += 1
            else:
                key = 'settled by test 5 only'
                total['weights'] += 1
                hard.append((m, x['tables'], x['both_signs'], x['one_sign'], x['pass_weights']))
                say(f"  {n} points, {m} wires, draw {k}: tables with 1 to 3: {x['tables']}; {x['both_signs']} of the others have changes of both signs, {x['one_sign']} of one sign; "
                    f"{x['pass_weights']} of the others pass test 5 | pairs with a reversal {x['reversing']}")
                say(f"      wires: {' '.join(f'{a}-{b}' for a, b in edges)}")
            tally[key] = tally.get(key, 0) + 1
        say(f'  {n} points, {m} wires: {dict(sorted(tally.items()))}')
    counted = (total['qualify'], total['alone'], total['sign'], total['weights'], total['left']) == COUNTS_TWO and hard == HARD_TWO
    say(f"  in all: {total['qualify']} networks qualify | no other table: {total['alone']} | settled by the sign test: {total['sign']} | settled by test 5 only: {total['weights']} | "
        f"left over: {total['left']} | table equal to the node equations for 0, 1 and 2 cuts in all of them: True | these counts as written into the program: {counted}")
    return ok and counted


def canonical(n, edges):
    """One name for all drawings of a network: the smallest list of wires over the renumberings of the points found by refining colours (a point's colour
    is refined by the colours of its neighbours, with the number of wires to each) and, where points stay alike, trying each of them as the next one.
    The terminals keep the numbers 0 and 1, in either order."""
    mult = [{} for _ in range(n)]
    for a, b in edges:
        mult[a][b] = mult[a].get(b, 0) + 1
        mult[b][a] = mult[b].get(a, 0) + 1

    def refine(c):
        kinds = len(set(c))
        while True:
            sig = [(c[x], tuple(sorted((c[y], k) for y, k in mult[x].items()))) for x in range(n)]
            rank = {s: i for i, s in enumerate(sorted(set(sig)))}
            c = [rank[s] for s in sig]
            if len(rank) == kinds:
                return c, kinds
            kinds = len(rank)

    def best(c):
        c, kinds = refine(c)
        if kinds == n:
            return tuple(sorted((min(c[a], c[b]), max(c[a], c[b])) for a, b in edges))
        count = {}
        for x in c:
            count[x] = count.get(x, 0) + 1
        first = min(x for x in count if count[x] > 1)
        found = None
        for x in range(n):
            if c[x] == first:
                d = [2 * q + 1 for q in c]
                d[x] -= 1
                r = best(d)
                if found is None or r < found:
                    found = r
        return found
    return min(best([0, 1] + [2] * (n - 2)), best([1, 0] + [2] * (n - 2)))


def built_by_paths(M):
    """levels[m]: one drawing of each shape with m wires in which every wire lies on a way from terminal to terminal without a point passed twice."""
    levels = {}
    for m in range(1, M + 1):
        seen = {}
        way = [0] + list(range(2, m + 1)) + [1]
        first = [(way[k], way[k + 1]) for k in range(m)]
        seen[canonical(m + 1, first)] = (first, m + 1)
        for length in range(1, m):
            for edges, n in levels[m - length]:
                for a in range(n):
                    for b in range(a + 1, n):
                        way = [a] + list(range(n, n + length - 1)) + [b]
                        more = edges + [(way[k], way[k + 1]) for k in range(length)]
                        seen.setdefault(canonical(n + length - 1, more), (more, n + length - 1))
        levels[m] = [seen[key] for key in sorted(seen)]
    return levels


def compact(edges):
    used = sorted({p for e in edges for p in e} | {0, 1})
    to = {p: k for k, p in enumerate(used)}
    return [(to[a], to[b]) for a, b in edges], len(used)


def low_priority():
    try:
        import ctypes
        k32 = ctypes.windll.kernel32
        k32.GetCurrentProcess.restype = ctypes.c_void_p          # without the types the call fails without a word on 64-bit Windows
        k32.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint]
        k32.SetPriorityClass(k32.GetCurrentProcess(), 0x40)
    except Exception:
        pass


def shapes_of_the_search():
    """The number of shapes with current in every wire for each number of wires, as partner_search.txt gives them."""
    found = {}
    path = HERE.parent / 'partner_search.txt'
    if path.exists():
        for line in path.read_text(encoding='utf-8').splitlines():
            hit = re.match('m = ([0-9]+): networks gone through [0-9]+ [|] every wire carries current [0-9]+ [|] shapes ([0-9]+) ', line)
            if hit:
                found[int(hit.group(1))] = int(hit.group(2))
    return found


def examine_shape(shape):
    edges, n = shape
    out = examine(edges, n, two_cuts_may_stop=True)
    out['node'] = against_node_equations(edges, n) == out['reversing']        # the table against the node equations (asserts inside)
    return out


def part_three(say, M, workers, brute):
    say(f'Part 3: every network with at most {M} wires in which every wire carries current (two cuts may stop it)')
    ok = True
    start = time.time()
    levels = built_by_paths(M)
    say(f'  built by paths in {time.time() - start:.0f} s: ' + ', '.join(f'{len(levels[m])} with {m} wires' for m in range(2, M + 1)))
    shapes = {}
    searched = shapes_of_the_search()
    pool = multiprocessing.Pool(workers, initializer=low_priority) if workers > 1 else None
    for m in range(2, M + 1):
        start = time.time()
        shapes[m] = [(edges, n) for edges, n in levels[m] if table(edges, n)[2] is not None]
        note = ''
        if m <= (8 if brute else 7):                                # the same shapes as the list that goes through every list of pairs of points
            pairs, rows, _, _ = all_active(m)
            other = {canonical(n, edges) for edges, n in (compact([pairs[k] for k in r]) for r in one_of_each_shape(pairs, rows, m))}
            same = other == {canonical(n, edges) for edges, n in shapes[m]} and len(other) == len(shapes[m])
            ok = ok and same
            note = f' | the same shapes as in the list of partner_search.py: {same}'
        if m in searched:
            ok = ok and searched[m] == len(shapes[m])
            note += f' | partner_search.txt has {searched[m]} shapes, the same number: {searched[m] == len(shapes[m])}'
        results = pool.map(examine_shape, shapes[m], chunksize=8) if pool else [examine_shape(s) for s in shapes[m]]
        t = dict(rev=0, alone=0, sign=0, weights=0, left=0, others=0, most=0, own=0, node=0)
        for (edges, n), x in zip(shapes[m], results):
            t['rev'] += x['reversing'] > 0
            t['own'] += x['own_table_passes']
            t['node'] += x['node']
            if x['cut_short'] or x['pass_both']:
                t['left'] += 1
                say(f'    left over: {edges}: {x}')
                continue
            t['others'] += x['tables'] - 1
            t['most'] = max(t['most'], x['tables'] - 1)
            t['alone' if x['tables'] == 1 else ('sign' if x['both_signs'] == 0 else 'weights')] += 1
            if x['tables'] > 1 and x['both_signs'] > 0:
                say(f"    settled by test 5 only: wires {' '.join(f'{a}-{b}' for a, b in edges)} on {n} points (terminals 0 and 1) | tables with 1 to 3: {x['tables']}, "
                    f"{x['both_signs']} of the others with changes of both signs, {x['pass_weights']} of the others pass test 5 | pairs with a reversal {x['reversing']}")
        ok = ok and t['left'] == 0 and t['own'] == len(shapes[m]) and t['node'] == len(shapes[m])
        if m <= 8:
            ok = ok and m in searched                               # partner_search.txt has to be there
        if m in COUNTS_THREE:
            counted = (len(shapes[m]), t['rev'], t['alone'], t['sign'], t['weights']) == COUNTS_THREE[m]
            ok = ok and counted
            note += f' | counts as written into the program: {counted}'
        say(f"  m = {m}: shapes {len(shapes[m])} | with a reversal {t['rev']} | no other table with 1 to 3: {t['alone']} | other tables, all with changes of one sign: {t['sign']} | "
            f"settled by test 5 only: {t['weights']} | left over: {t['left']} | other tables in all {t['others']}, at most {t['most']} for one network | own table passes test 5 "
            f"in all: {t['own'] == len(shapes[m])} | table equal to the node equations for 0, 1 and 2 cuts in all: {t['node'] == len(shapes[m])}{note} | "
            f"{time.time() - start:.0f} s" + (f' with {workers} workers' if pool else ''))
    if pool:
        pool.close()
        pool.join()
    return ok, shapes


def part_four(say, shapes):
    say('Part 4: the tables with 1 to 3 listed a second time, by every choice of the two values and eigenvalues in floating point (shapes with at most 6 wires)')
    ok = True
    for m in sorted(shapes):
        if m > 6:
            continue
        count = 0
        least = None
        for edges, n in shapes[m]:
            C, d, h = table(edges, n)
            opt, _ = two_values(C, h, True)
            free = [(i, j) for i, j in itertools.combinations(range(m), 2) if len(opt[i][j]) == 2]
            exact = {frozenset((i, j) for i, j, _s in changes) for changes, _ in tables(C, h, opt, list(range(m)))}
            base = np.array([[float(h[i][j] - 1 / C) for j in range(m)] for i in range(m)])
            brute = set()
            for bits in itertools.product((0, 1), repeat=len(free)):
                T = base.copy()
                for b, (i, j) in zip(bits, free):
                    if b:
                        T[i, j] = T[j, i] = float(opt[i][j][1] - 1 / C)
                low = np.linalg.eigvalsh(T)[0]
                if low > -1e-9:
                    brute.add(frozenset(p for b, p in zip(bits, free) if b))
                else:
                    least = low if least is None else max(least, low)
            count += len(exact)
            ok = ok and exact == brute
        say(f'  m = {m}: shapes {len(shapes[m])} | tables with 1 to 3 in all {count} | the same tables by both ways: {ok} | '
            f"the rejected table nearest to positive has a smallest eigenvalue of {'-' if least is None else format(least, '.3f')}")
    return ok


def loss(h, cut):
    """What a set of cuts takes from the conductance, from the table h alone: one over the smallest value of  sum z_i h_ij z_j
    with  sum z_i = 1  over the cut wires (for one wire K_i, for two K_ij).  Found from  h z + mu = 0,  sum z = 1;  the value is -mu."""
    cut = list(cut)
    rows = [[h[i][j] for j in cut] + [F(1), F(0)] for i in cut] + [[F(1)] * len(cut) + [F(0), F(1)]]
    found = solve_linear(rows)
    assert found is not None
    return -1 / found[0][len(cut)]


def not_negative(T):
    """Is the symmetric table T positive semidefinite?  Exact elimination."""
    T = [row[:] for row in T]
    left = list(range(len(T)))
    while left:
        if any(T[i][i] < 0 for i in left):
            return False
        p = max(left, key=lambda i: T[i][i])
        if T[p][p] == 0:
            return all(T[i][j] == 0 for i in left for j in left)
        left.remove(p)
        for i in left:
            if T[i][p] != 0:
                f = T[i][p] / T[p][p]
                for j in left:
                    T[i][j] -= f * T[p][j]
    return True


def seven_wires():
    """The two tables for seven wires of part 5.  Returns (C, drops, {'A': table, 'B': table}, whether the lists are as described)."""
    drops = [F(1), F(1), F(4, 3), F(4, 3), F(1), F(1, 3), F(1, 3)]
    r = [F(1, 4), F(1, 4), F(1, 6), F(1, 6), F(-3, 4), F(-1, 2), F(-1, 12)]
    s = {'A': [1, -1, 1, -1, 0, 0, 0], 'B': [1, -1, -1, 1, 0, 0, 0]}
    m = 7
    C = sum(x * x for x in drops)

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    ok = dot(r, r) == 1 and dot(r, drops) == 0 and all(dot(s[k], s[k]) == 4 and dot(s[k], drops) == 0 and dot(s[k], r) == 0 for k in s)
    h = {}
    for k in s:                                                      # the projector onto the drops, s and r, divided by the drops of the two wires
        P = [[F(s[k][i] * s[k][j], 4) + r[i] * r[j] + drops[i] * drops[j] / C for j in range(m)] for i in range(m)]
        ok = ok and all(sum(P[i][l] * P[l][j] for l in range(m)) == P[i][j] for i in range(m) for j in range(m))
        ok = ok and all(sum(P[i][l] * drops[l] for l in range(m)) == drops[i] for i in range(m))
        h[k] = [[P[i][j] / (drops[i] * drops[j]) for j in range(m)] for i in range(m)]
    return C, drops, h, ok


def part_five(say):
    say("Part 5: two tables for seven wires that come from no network (a referee's example)")
    C, drops, h, ok = seven_wires()
    m = 7
    opt, _ = two_values(C, h['A'], True)
    pairs = list(itertools.combinations(range(m), 2))
    one = all(h['A'][i][i] == h['B'][i][i] for i in range(m))
    two = all(h['B'][i][j] in opt[i][j] for i, j in pairs)
    three = not_negative([[h['B'][i][j] - 1 / C for j in range(m)] for i in range(m)])
    signs = {(h['B'][i][j] > h['A'][i][j]) - (h['B'][i][j] < h['A'][i][j]) for i, j in pairs} - {0}
    five = passes_weights(C, h['B'])                                 # 'family' here: the equations have more than one solution
    T = [[h['B'][i][j] - 1 / C for j in range(m)] for i in range(m)]
    w = [x * x for x in drops]                                       # one solution with positive weights: the squares of the drops
    squares = (all(sum(T[i][l] * w[l] * T[l][j] for l in range(m)) == T[i][j] for i in range(m) for j in range(m))
               and all(sum(T[i][l] * w[l] for l in range(m)) == 0 for i in range(m)) and sum(w) == C)
    differ = {size: sum(loss(h['A'], cut) != loss(h['B'], cut) for cut in itertools.combinations(range(m), size)) for size in range(1, m + 1)}
    changed = sum(h['A'][i][j] != h['B'][i][j] for i, j in pairs)
    say(f'  C = {C} | the lists r and s have the right lengths and are perpendicular to the drops and to each other, and P is a projector that keeps the drops, {ok} '
        f'| entries in which the two tables differ, {changed} of 21')
    say(f'  the second table against the first, test 1 {one} | test 2 {two} | test 3 {three} | test 4, changes of both signs, {signs == {1, -1}} | test 5, the squares of the drops solve '
        f'the equations, {squares} (what the program says of this table in parts 1 to 3, {five})')
    say('  sets of cuts that cost different amounts in the two | ' + ', '.join(f'{differ[size]} of {math.comb(m, size)} sets of {size}' for size in range(1, m + 1)))
    return ok and one and two and three and signs == {1, -1} and five != 'no' and squares and differ[1] == 0 and differ[2] == 0 and differ[3] == 4


def main():
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    brute = 'brute' in sys.argv[3:]
    lines = []
    if not __debug__:
        sys.exit('run without -O: the comparisons with the node equations are assert statements')

    def say(s):
        print(s, flush=True)
        lines.append(s)
    one = part_one(say)
    two = part_two(say)
    three, shapes = part_three(say, M, workers, brute)
    four = part_four(say, shapes)
    five = part_five(say)
    ok = one and two and three and four and five
    say('asked for: part 1: the reported numbers, the same tables in at least three different orders, no other table passes tests 4 and 5 | part 2 and part 3: no network '
        "left over; every network's own table passes test 5, the only solution being the squares of its drops added up over wires with the same list; the counts equal to "
        'those written into the program | part 3: the same shapes as in the list of partner_search.py where that list is made, and the same number of shapes as in '
        'partner_search.txt, which has to be there | part 4, the same tables by both ways | part 5, the second table passes all five tests against the first, no set of '
        'one or two cuts costs different amounts, four sets of three cuts do | the assertions on the node equations (parts 1, 2 and 3)')
    say(f'ALL CHECKS HOLD: {ok}')
    (HERE.parent / 'certificates.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
