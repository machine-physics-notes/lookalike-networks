"""Which costs of cuts fix the entry h_ij of the table?  Three statements, tested inside every group of networks with the same C and the
same list of K_i (a matching of the wires that keeps every K_i exists exactly inside such a group, and it can carry any two wires
into any two wires with the same two K):

    (G)   h_ij is fixed by K_i, K_j and K_ij.
          This is the question at the end of EXCLUSIONS.md.  every_matching.py found it false with 9 wires, by listing all matchings.
    (R1)  h_ij is fixed by K_i, K_j, K_ij and the costs K_ik of all cuts of two wires that contain i, each with the K_k of the other
          wire (one row of the table of costs; the same with j in place of i).
    (R)   h_ij is fixed by K_i, K_j, K_ij and both rows: the list of (K_k, K_ik, K_jk) over the other wires k.

Each is weaker than the one before, and (R) for all networks would still answer the open question: two networks with current in
every wire that agree up to two cuts have a matching that keeps all these numbers for every two wires, so they would have the same
table h and agree after every set of cuts.  So (R) cannot fail in a pair that agrees up to two cuts unless the open question has an
exception, and pairs_by_paths.py found none up to 11 wires.  A failure of (R) needs less: two wires in one network and two in another
(or in the same) with the same costs in their two rows; the other rows may differ.

THE PLAN, written before the first run with 10 wires or more.
  Domain: one network of each shape with at most M wires and current in every wire (certificates.built_by_paths), every two wires.
  A clash of (G), (R1) or (R): inside a group, two pairs of wires with the same list of costs and different h.  All are counted
    (as lists of costs with more than one h) and up to four of each kind are printed for every number of wires.
  Asked for, or the last line says False: the numbers of shapes and of shapes with a reversal are those of pairs_by_paths.py,
    the numbers of groups those of every_matching.py and cut_by_cut.py (up to 10 wires); up to 8 wires no clash of (G) (one_path.py, every_matching.py); with 9 wires exactly the clashes that
    cut_by_cut.py finds with a solver of its own: (G) 1, (R1) 1, (R) 0, all in the bridge network whose arms are 1/3, 3, 1, 1;
    the controls; the tables against the node equations for every shape up to NODE wires and the first 40 of each number beyond.
  Nothing is asked of the counts with 10 and 11 wires: they are what the run is for.
  The run is finite.  A crash or a missing line is inconclusive.
  (A mistake of the plan, found by the first run with 10 wires: it asked for the numbers of groups of pairs_by_paths.py.  Those are groups
  by the costs of one and two cuts, finer than the groups here.  Up to 9 wires the two numbers are the same; with 10 wires there are
  8,535 of them against 8,529 groups here, and the first run said so and ended with False.  The numbers asked for now are the ones named above.)
  (Added after the first run with 11 wires, which gave the counts of the last line of the output: for every number of wires the program now also
  says how many clashes of (G) have no clash of (R1) inside, that is in how many of them neither of the two rows of costs is the same list, and
  whether (G) and (R1) fail in the same shapes; and it prints every shape with a clash of (G).  Nothing is asked of these lines either.
  Two controls were added at the same time: the lists of costs of a network must stay the same when its wires are renumbered and turned,
  and a made-up clash of (R) between a network and a renumbered copy has to be found; and the number of control lines is asked for.)
  (Added before the stored run, again after the counts of the first run with 11 wires were known.  Three things.
   1. The shapes of a clash were the shapes of the first two wires found for each value of h.  They are now all the shapes that hold two wires
      with that list of costs, which is what "the networks in which the statement fails" has to mean.
   2. Asked for now: every clash of (G) has exactly two values of h, and they add up to 2/K_ij.  Equation (4) of EXCLUSIONS.md allows nothing else.
   3. How much does "no clash of (R)" say?  Two pairs of wires with the same list of (R) have the same h for a reason that is already known
      if a matching of the wires of their networks carries one pair into the other and keeps every cost of one and two cuts: then the two
      networks, or the one network with itself, agree up to two cuts under it, and pairs_by_paths.py found the same table h in every such
      case up to 11 wires.  So the program now counts the lists of (R) that more than one pair of wires has, and among them those in which
      no such matching carries all the pairs into each other.  Only these are cases in which (R) says more than the open question, and (R) can
      only fail in one of them if its pairs have the larger root of (4).  No such matching: shown either by a count that every such matching
      keeps (by_thirds) or by a search through all matchings (carried); wires that can be exchanged in one network are taken once.
      Nothing is asked of these counts.  Controls for the new functions are asked for; there are 15 control lines now.)

usage: python rows_of_costs.py [M, default 10] [file for the output] [NODE, default 8]
"""
import random
import sys
import time
from array import array
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

from every_matching import PAIRS, built_by_paths, low_priority, net, node_check

NAMES = ('G', 'R1', 'R')
GROUPS = {2: 2, 3: 4, 4: 10, 5: 24, 6: 68, 7: 198, 8: 643, 9: 2252, 10: 8529}        # groups by C and the list of K_i: every_matching.py up to 9 wires, cut_by_cut.py up to 10
BRIDGE = [(0, 2), (2, 3), (3, 4), (4, 1), (0, 5), (5, 1), (0, 5), (0, 5), (4, 5)]
TEN = [(0, 2), (2, 3), (3, 4), (4, 1), (0, 5), (5, 4), (1, 4), (0, 4), (0, 5), (1, 3)]        # a bridge with 10 wires whose arms conduct 1/2, 5/3, 1 and 2
CONTROLS = 15


def pack(X, m, book):
    """The network as whole numbers: K_i, the costs of two cuts and h, each fraction replaced by its number in the book."""
    kid = [book.setdefault(x, len(book)) for x in X['K']]
    tid, hid = array('i', [0]) * (m * m), array('i', [0]) * (m * m)
    larger = False
    for i in range(m):
        for j in range(i):
            t = book.setdefault(X['two'][i][j], len(book))
            x = book.setdefault(X['h'][i][j], len(book))
            tid[i * m + j] = tid[j * m + i] = t
            hid[i * m + j] = hid[j * m + i] = x
            larger = larger or X['two'][i][j] * X['h'][i][j] > 1        # the larger root of (4): a cut reverses a current
    return kid, tid, hid, larger


def oriented(kid, i, j):
    """The two wires, the one with the larger K (as numbered in the book) first, and whether the two K are equal."""
    return ((i, j) if kid[i] >= kid[j] else (j, i)), kid[i] == kid[j]


def keys(kid, tid, m, i, j):
    """The lists of costs of (G), (R1) twice and (R) for the wires i and j."""
    others = [k for k in range(m) if k != i and k != j]
    t = tid[i * m + j]
    (hi, lo), equal = oriented(kid, i, j)
    g = (kid[hi], kid[lo], t)
    one = [(kid[a], kid[b], t, tuple(sorted((kid[k], tid[a * m + k]) for k in others))) for a, b in ((i, j), (j, i))]
    both = [tuple(sorted((kid[k], tid[a * m + k], tid[b * m + k]) for k in others)) for a, b in ((hi, lo), (lo, hi))]
    return g, one, (g, min(both) if equal else both[0])


def clashes_in(group, m):
    """For one group and each of the three statements: the lists of costs with more than one h (for every value of h the first two wires found
    with it), and for each such list the numbers of all shapes of the group that hold two wires with it.  Third: the lists of (R) that more than
    one pair of wires has, with all those pairs."""
    seen = {name: defaultdict(dict) for name in NAMES}
    where = {name: defaultdict(set) for name in NAMES}
    members = defaultdict(list)
    for s, (kid, tid, hid, edges) in enumerate(group):
        for i in range(m):
            for j in range(i):
                x = hid[i * m + j]
                g, one, r = keys(kid, tid, m, i, j)
                seen['G'][g].setdefault(x, (s, i, j))
                seen['R1'][one[0]].setdefault(x, (s, i, j))
                seen['R1'][one[1]].setdefault(x, (s, j, i))
                seen['R'][r].setdefault(x, (s, i, j))
                where['G'][g].add(s)
                where['R1'][one[0]].add(s)
                where['R1'][one[1]].add(s)
                where['R'][r].add(s)
                members[r].append((s, i, j))
    found = {name: {key: places for key, places in seen[name].items() if len(places) > 1} for name in NAMES}
    shapes = {name: {key: where[name][key] for key in found[name]} for name in NAMES}
    shared = {key: pairs for key, pairs in members.items() if len(pairs) > 1}
    return found, shapes, shared


def twins(kid, tid, m):
    """For each wire the first wire that it can be exchanged with: the same K and the same cost of two cuts with every third wire.
    Exchanging two such wires keeps every cost of one and two cuts, and so does every rearrangement inside a set of such wires."""
    first = list(range(m))
    for k in range(m):
        for k0 in range(k):
            if first[k0] == k0 and kid[k] == kid[k0] and all(tid[k * m + l] == tid[k0 * m + l] for l in range(m) if l != k and l != k0):
                first[k] = k0
                break
    return first


def by_thirds(kid, tid, m, i, j):
    """Something that no matching which keeps every cost of one and two cuts can change, for the two wires i and j: for every third wire k its K,
    its costs with i and with j, and the list of what every further wire costs alone, with k, with i and with j.  Two pairs of wires for which
    this comes out differently are carried into each other by no such matching."""
    def one_way(a, b):
        return tuple(sorted((kid[k], tid[a * m + k], tid[b * m + k],
                             tuple(sorted((kid[l], tid[k * m + l], tid[a * m + l], tid[b * m + l]) for l in range(m) if l != a and l != b and l != k)))
                            for k in range(m) if k != a and k != b))
    (a, b), equal = oriented(kid, i, j)
    return min(one_way(a, b), one_way(b, a)) if equal else one_way(a, b)


def carried(A, B, m, start, twin_b):
    """Is there a matching of the wires of network A with the wires of network B that keeps every K and every cost of two cuts and contains
    the pairs (wire of A, wire of B) in start?  Every possibility is tried, wire by wire; of the wires of B that can be exchanged with each
    other and are still free, one is tried (if it leads nowhere, the others lead nowhere either)."""
    kid_a, tid_a, kid_b, tid_b = A[0], A[1], B[0], B[1]
    order = [a for a, b in start] + [k for k in range(m) if all(k != a for a, b in start)]
    image, used = [], [False] * m
    for a, b in start:
        if used[b] or kid_a[a] != kid_b[b] or any(tid_a[a * m + order[p]] != tid_b[b * m + image[p]] for p in range(len(image))):
            return False
        image.append(b)
        used[b] = True

    def go(pos):
        if pos == m:
            return True
        row, want, tried = order[pos] * m, kid_a[order[pos]], set()
        for c in range(m):
            if used[c] or kid_b[c] != want or twin_b[c] in tried:
                continue
            tried.add(twin_b[c])
            if all(tid_a[row + order[p]] == tid_b[c * m + image[p]] for p in range(pos)):
                used[c] = True
                image.append(c)
                if go(pos + 1):
                    return True
                image.pop()
                used[c] = False
        return False

    return go(len(start))


def carried_pair(A, B, m, i, j, i2, j2, twin_b):
    """Does a matching that keeps every cost of one and two cuts take the two wires i, j of A to the two wires i2, j2 of B, in one order or the other?"""
    (a, b), equal = oriented(A[0], i, j)
    (a2, b2), equal2 = oriented(B[0], i2, j2)
    return carried(A, B, m, [(a, a2), (b, b2)], twin_b) or (equal and carried(A, B, m, [(a, b2), (b, a2)], twin_b))


def beyond_matchings(group, m, shared, back):
    """For the lists of (R) that more than one pair of wires has: in how many are the pairs not all exchanges of wires that can be exchanged in one
    network; in how many of those does no matching that keeps every cost of one and two cuts carry all the pairs into each other; how that is shown
    (by the count by_thirds, or by the search alone); in how many of them the pairs have the larger root of (4).  And for each such list the first
    pair and the first pair that it is not carried into."""
    lists_two, lists_open, by_count, by_search, open_larger, examples, tw = 0, 0, 0, 0, 0, [], {}
    for key, pairs in shared.items():
        once = {}
        for s, i, j in pairs:
            if s not in tw:
                tw[s] = twins(group[s][0], group[s][1], m)
            a, b = tw[s][i], tw[s][j]
            once.setdefault((s, a, b) if a <= b else (s, b, a), (s, i, j))
        if len(once) == 1:
            continue                                                    # all the pairs are exchanges of wires that can be exchanged in one network
        lists_two += 1
        (s0, i0, j0), *rest = once.values()
        A = group[s0]
        mine = by_thirds(A[0], A[1], m, i0, j0)
        counted, first_other = 0, None
        for s1, i1, j1 in rest:
            B = group[s1]
            if by_thirds(B[0], B[1], m, i1, j1) != mine:
                counted += 1
                why_not = 'by the count'
            elif not carried_pair(A, B, m, i0, j0, i1, j1, tw[s1]):
                why_not = 'by the search'
            else:
                continue
            if first_other is None:
                first_other = (B[3], i1, j1, why_not)
        if first_other is not None:
            lists_open += 1
            by_count += counted > 0
            by_search += counted == 0
            is_larger = back[A[1][i0 * m + j0]] * back[A[2][i0 * m + j0]] > 1
            open_larger += is_larger
            examples.append((is_larger, A[3], i0, j0) + first_other)
    return lists_two, lists_open, by_count, by_search, open_larger, examples


def main():
    low_priority()
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent / f'rows_of_costs_{M}.txt'
    NODE = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    lines, t0 = [], time.time()

    def say(text):
        print(text, flush=True)
        lines.append(text)
        out.write_text('\n'.join(lines) + '\n', encoding='utf-8')

    ok, controls = True, 0

    def asked(text, got, want):
        nonlocal ok, controls
        controls += 1
        ok = ok and got == want
        say(f'control: {text}: {got} ' + ('(as asked)' if got == want else f'ASKED FOR {want}'))

    # controls.  The bridge: wires 0, 1, 2 a chain from terminal 0 to point 4; wires 4, 6, 7 side by side from terminal 0 to point 5; wire 3 from 4 and wire 5 from 5
    # to terminal 1; wire 8 between 4 and 5.  By hand (and in cut_by_cut.py with a solver of its own): K = 1/8 for the seven wires other than 3 and 5; the cut of 3 with the
    # bridge wire 8, or with the chain wire 2, costs 3/8; h is 24/7 for (3, 8) and 40/21 for (3, 2).  The costs of the cuts with wire 3 are the same list in both cases,
    # those with wire 8 and with wire 2 are not: without 8 and 5 the network conducts 1/4, without 2 and 5 it conducts 3/7.
    X = net(BRIDGE, 6)
    book = {}
    kid, tid, hid, larger = pack(X, 9, book)
    bridge = (kid, tid, hid, BRIDGE)
    asked('the bridge: C, K of wires 2, 3, 5, 8', (X['C'], X['K'][2], X['K'][3], X['K'][5], X['K'][8]), (F(9, 8), F(1, 8), F(49, 136), F(121, 200), F(1, 8)))
    asked('the bridge: the cut of 3 and 8, of 3 and 2, of 8 and 5, of 2 and 5 costs', (X['two'][3][8], X['two'][3][2], X['two'][8][5], X['two'][2][5]),
          (F(3, 8), F(3, 8), F(9, 8) - F(1, 4), F(9, 8) - F(3, 7)))
    asked('the bridge: h for the wires 3 and 8, and 3 and 2', (X['h'][3][8], X['h'][3][2]), (F(24, 7), F(40, 21)))
    g1, one1, r1 = keys(kid, tid, 9, 8, 3)
    g2, one2, r2 = keys(kid, tid, 9, 3, 2)
    asked('the bridge: same list for (G), same row of wire 3, other rows of wires 8 and 2, other list for (R)',
          (g1 == g2, one1[1] == one2[0], one1[0] == one2[1], r1 == r2), (True, True, False, False))
    found, shapes, shared = clashes_in([bridge], 9)
    asked('the bridge alone as a group: lists with more than one h for (G), (R1), (R)', tuple(len(found[n]) for n in NAMES), (1, 1, 0))
    # a made-up clash of (R): the bridge twice, the second time with another number written for h at the wires 3 and 2; every cost is the same
    hid2 = array('i', hid)
    hid2[3 * 9 + 2] = hid2[2 * 9 + 3] = 10 ** 6
    found, shapes, shared = clashes_in([bridge, (kid, tid, hid2, BRIDGE)], 9)
    asked('the bridge with itself and one h changed: lists with more than one h for (R) (there has to be one)', len(found['R']), 1)
    # the order of the two wires must not matter when their K are equal: wires 0 and 1 of the chain, read both ways
    asked('two wires with the same K give the same lists read both ways', keys(kid, tid, 9, 0, 1)[2] == keys(kid, tid, 9, 1, 0)[2] and keys(kid, tid, 9, 0, 1)[0] == keys(kid, tid, 9, 1, 0)[0], True)
    # the lists of costs must not depend on how the wires are numbered or directed (a list that did would hide every clash): the bridge and a bridge with 10 wires,
    # each renumbered and turned three times; and a made-up clash of (R) between the bridge and a renumbered copy.  The same copies serve as controls for the two
    # functions that decide whether a matching carries two wires into two others: every two wires must be carried into their copies, and by_thirds must agree there.
    rng, same, made_up, copies_carried, both_shapes, spoiled, open_got, open_want = random.Random(9), True, None, True, None, None, None, None
    for edges0, n0 in ((BRIDGE, 6), (TEN, 6)):
        m0 = len(edges0)
        k0, c0, h0, larger = pack(net(edges0, n0), m0, book)
        for turn in range(3):
            perm = list(range(m0))
            rng.shuffle(perm)                                                    # wire k becomes wire perm[k] of the copy
            copy = [None] * m0
            for k, (a, b) in enumerate(edges0):
                copy[perm[k]] = (b, a) if rng.random() < 0.5 else (a, b)
            k1, c1, h1, larger = pack(net(copy, n0), m0, book)
            tw = twins(k1, c1, m0)
            for i in range(m0):
                for j in range(i):
                    same = same and keys(k0, c0, m0, i, j) == keys(k1, c1, m0, perm[i], perm[j]) and h0[i * m0 + j] == h1[perm[i] * m0 + perm[j]]
                    copies_carried = (copies_carried and carried_pair((k0, c0), (k1, c1), m0, i, j, perm[i], perm[j], tw)
                                      and by_thirds(k0, c0, m0, i, j) == by_thirds(k1, c1, m0, perm[i], perm[j]))
            if made_up is None:
                found, shapes, shared = clashes_in([(k0, c0, h0, edges0), (k1, c1, h1, copy)], m0)
                both_shapes = sorted(len(places) for places in shapes['G'].values())           # the clash of the bridge is in the bridge and in its copy
                c2 = array('i', c1)
                c2[perm[0] * m0 + perm[1]] = c2[perm[1] * m0 + perm[0]] = 10 ** 6              # one cost of two cuts of the copy changed: no matching keeps the costs any more
                tw2 = twins(k1, c2, m0)
                spoiled = any(carried_pair((k0, c0), (k1, c2), m0, i, j, perm[i], perm[j], tw2) for i in range(m0) for j in range(i))
                # the same two networks as a group.  Unchanged, every list of (R) that two pairs of wires share is explained by the renumbering.  With the one cost
                # changed no matching is left, and the lists that both networks still share are those of the pairs among the wires 2 to 8 of the bridge
                # (the two rows of such a pair do not contain the changed cost): as many as these pairs have different lists
                plain = beyond_matchings([(k0, c0, h0, edges0), (k1, c1, h1, copy)], m0, shared, list(book))
                group2 = [(k0, c0, h0, edges0), (k1, c2, h1, copy)]
                changed = beyond_matchings(group2, m0, clashes_in(group2, m0)[2], list(book))
                open_got = (plain[1], changed[1], changed[2], changed[3])
                open_want = (0, len({keys(k0, c0, m0, i, j)[2] for i in range(2, m0) for j in range(2, i)}), None, 0)
                open_want = (0, open_want[1], open_want[1], 0)
                h1 = array('i', h1)
                h1[perm[3] * m0 + perm[2]] = h1[perm[2] * m0 + perm[3]] = 10 ** 6
                made_up, shapes, shared = clashes_in([(k0, c0, h0, edges0), (k1, c1, h1, copy)], m0)
    asked('the wires of the bridge and of a bridge with 10 wires renumbered and turned, three times each: every list of costs and every h in its place', same, True)
    asked('the bridge against a renumbered copy with one h changed: lists with more than one h for (R) (there has to be one)', len(made_up['R']), 1)
    asked('the bridge and a renumbered copy as a group: the shapes that hold two wires with the one list of (G) that has two h', both_shapes, [2])
    asked('every two wires of these networks are carried into their copies by a matching that keeps the costs, and by_thirds is the same there', copies_carried, True)
    asked('after one cost of two cuts of the copy is changed, some two wires are still carried into their copies', spoiled, False)
    asked('the bridge and its copy as a group: lists of (R) that no matching explains; the same after the one cost is changed, shown by the count, by the search alone',
          open_got, open_want)
    tw = twins(kid, tid, 9)
    asked('the bridge: wires that can be exchanged (the chain 0, 1, 2 and the three side by side 4, 6, 7)', tw, [0, 0, 0, 3, 4, 5, 4, 4, 8])
    asked('the bridge: wires 3, 8 carried into 3, 2; wires 0, 1 into 1, 2; wires 4, 6 into 6, 7; by_thirds the same for 3, 8 and 3, 2',
          (carried_pair(bridge, bridge, 9, 3, 8, 3, 2, tw), carried_pair(bridge, bridge, 9, 0, 1, 1, 2, tw), carried_pair(bridge, bridge, 9, 4, 6, 6, 7, tw),
           by_thirds(kid, tid, 9, 3, 8) == by_thirds(kid, tid, 9, 3, 2)), (False, True, True, False))
    if controls != CONTROLS:
        ok = False
    say(f'control lines: {controls}' + (' (as asked)' if controls == CONTROLS else f' ASKED FOR {CONTROLS}'))

    levels = built_by_paths(M)
    say(f'shapes built up to {M} wires after {time.time() - t0:.0f} s')
    book, bad_lines, table, beyond_all = {}, [], {}, {}
    for m in range(2, M + 1):
        t1 = time.time()
        groups, shapes_in, with_rev, held, good = defaultdict(list), 0, 0, 0, 0
        for edges, n in levels[m]:
            X = net(edges, n)
            if X is None:
                continue
            shapes_in += 1
            if m <= NODE or shapes_in <= 40:
                held += 1
                good += node_check(edges, X['C'], X['K'], X['two'])
            kid, tid, hid, larger = pack(X, m, book)
            with_rev += larger
            groups[(X['C'], tuple(sorted(X['K'])))].append((kid, tid, hid, edges))
        levels[m] = None
        back = list(book)                                                        # the fraction of each number
        count, shown, shapes_hit, alone, not_two = {n: 0 for n in NAMES}, {n: [] for n in NAMES}, {n: set() for n in NAMES}, 0, 0
        lists_shared, pairs_shared, lists_two, lists_open, by_count, by_search, open_larger, examples = 0, 0, 0, 0, 0, 0, 0, []
        for group in groups.values():
            found, shapes, shared = clashes_in(group, m)
            inside = {(max(a, b), min(a, b), t) for a, b, t, row in found['R1']}        # the lists of (G) that a clash of (R1) lies in
            alone += sum(1 for g in found['G'] if g not in inside)
            for g, places in found['G'].items():
                values = [back[x] for x in places]
                not_two += len(values) != 2 or values[0] + values[1] != 2 / back[g[2]]
            for name in NAMES:
                count[name] += len(found[name])
                for key, places in found[name].items():
                    shapes_hit[name].update(tuple(group[s][3]) for s in shapes[name][key])
                    if len(shown[name]) < 4:
                        shown[name].append([(group[s][3], i, j) for s, i, j in places.values()])
            # the lists of (R) that more than one pair of wires has: is there a matching that keeps the costs and carries the pairs into each other?
            got = beyond_matchings(group, m, shared, back)
            lists_shared += len(shared)
            pairs_shared += sum(len(pairs) for pairs in shared.values())
            lists_two, lists_open, by_count, by_search, open_larger = lists_two + got[0], lists_open + got[1], by_count + got[2], by_search + got[3], open_larger + got[4]
            for e in got[5]:
                if sum(1 for x in examples if x[0] == e[0]) < 3:
                    examples.append(e)
        table[m] = tuple(count[n] for n in NAMES)
        beyond_all[m] = (lists_shared, lists_open, open_larger)
        why = []
        if good != held:
            why.append('a table is not that of the node equations')
        if m in PAIRS and (shapes_in, with_rev) != PAIRS[m][:2]:
            why.append('not the shapes or the shapes with a reversal of pairs_by_paths.py')
        if m in GROUPS and len(groups) != GROUPS[m]:
            why.append('not the groups of every_matching.py and cut_by_cut.py')
        if m <= 8 and count['G']:
            why.append('a clash of (G) with at most 8 wires, where the listing of all matchings found none')
        if m == 9 and (table[9] != (1, 1, 0) or shapes_hit['G'] != {tuple(BRIDGE)} or shapes_hit['R1'] != {tuple(BRIDGE)}):
            why.append('with 9 wires not the clashes of cut_by_cut.py')
        if not_two:
            why.append('a clash of (G) whose values of h are not two that add up to 2/K_ij')
        bad_lines += [f'{m} wires: {w}' for w in why]
        say(f'{m} wires: shapes {shapes_in} (with a reversal {with_rev}), groups {len(groups)}, held against the node equations {held} (equal {good}) | lists of costs with more than '
            f'one h: (G) {count["G"]} in {len(shapes_hit["G"])} shapes, (R1) {count["R1"]} in {len(shapes_hit["R1"])} shapes, (R) {count["R"]} in {len(shapes_hit["R"])} shapes | '
            f'clashes of (G) with no clash of (R1) inside {alone}, the same shapes for (G) and (R1): {shapes_hit["G"] == shapes_hit["R1"]}, '
            f'clashes of (G) whose values of h are not two that add up to 2/K_ij: {not_two} | {"; ".join(why) if why else "as asked"} | {time.time() - t1:.0f} s')
        say(f'   lists of (R) that more than one pair of wires has: {lists_shared}, with {pairs_shared} pairs of wires; in {lists_two} of them the pairs are not all exchanges of '
            f'wires that can be exchanged in one network; in {lists_open} of them no matching that keeps every cost of one and two cuts carries all the pairs into each other '
            f'(shown by the count by_thirds in {by_count}, by the search alone in {by_search}); of these {lists_open}, the pairs have the larger root of (4) in {open_larger}')
        for name in NAMES:
            for places in shown[name]:
                say(f'   ({name}) one list of costs, {len(places)} values of h: ' + ' | '.join(f'wires {i} and {j} of {e}' for e, i, j in places))
        for e in sorted(shapes_hit['G']):
            say(f'   a shape with a clash of (G): {list(e)}')
        for is_larger, e0, i0, j0, e1, i1, j1, why_not in examples:
            say(f'   (R) one list of costs, the same h ({"the larger" if is_larger else "the smaller"} root), and no matching carries the first pair into the second ({why_not}): '
                f'wires {i0} and {j0} of {e0} | wires {i1} and {j1} of {e1}')
    verdict = ok and not bad_lines
    say('lists of costs with more than one h, by number of wires, (G), (R1), (R): ' + ', '.join(f'{m}: {table[m]}' for m in table))
    say('lists of (R) that more than one pair of wires has, those among them that no matching explains, and those of the latter with the larger root: '
        + ', '.join(f'{m}: {beyond_all[m]}' for m in beyond_all))
    say(f'not as asked: {"; ".join(bad_lines) if bad_lines else "nothing"}' + ('' if ok else ' | a control') + f' | different fractions {len(book)} | run time {time.time() - t0:.0f} s')
    say(f'ALL CHECKS HOLD: {verdict}')
    sys.exit(0 if verdict else 1)


if __name__ == '__main__':
    main()
