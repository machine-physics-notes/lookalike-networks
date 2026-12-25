"""Exhaustive small-case test of Statement 3 of EXCLUSIONS.md, which GPT-6 (by OpenAI, in Codex), an AI model, reported with a proof on 2026-12-25.
This program was written by Claude Fable 5.2 (by Anthropic), also an AI model.

The statement.  A and B are two-terminal networks of equal wires, their wires matched one to one, with the same conductance after no
cut, after every single cut and after every pair of matched cuts.  If every wire of A carries current and no single cut in A reverses
the current in another wire of A, then A and B have the same conductance after EVERY set of matched cuts.  Nothing is asked of B.
(Series-parallel networks are such A.)

What this program does.  It uses no formula of the proof, only Kirchhoff's node equations, and one elementary fact named in step 1.
For every number of wires m up to the limit:
  1. it goes through every network with m wires on m + 1 numbered points (every list of m pairs of points, a pair may come several
     times) and keeps those in which every wire carries current.  More points are not needed, because such a network is in one piece.
     Networks with an idle wire cannot be A (by assumption) and cannot be B: the cut of a wire lowers the conductance if the wire
     carries current and leaves it unchanged if not, so a partner of a network without idle wires has none either.  (Both halves of
     that fact are tried here in exact fractions: on every kept shape, and on the dropped networks that are solved exactly.)
     This step is in floating point: a wire counts as carrying current if its current is above 0.000001 of the whole voltage; a leak
     of 1e-9 from every point to the second terminal keeps the equations solvable.  Why that cannot go wrong up to 8 wires: with the
     terminals at 1 and 0 every potential is a whole number divided by the number F of ways to choose wires that tie every point to
     exactly one terminal without closing a loop, and F is at most 70 for 8 wires (all these choices have the same number of wires,
     and among 8 wires there are at most 70 sets of one size).  So a current that is not zero is at least 1/70 of the voltage,
     14,000 times the threshold, while the leak moves a potential by at most 64 times the leak, in units of the voltage (at most 8
     points leak, none at a potential above that of the first terminal, and between two points of a joined network with 8 wires
     the resistance is at most 8), so a current by less than 0.0000003 of the voltage, and rounding by far less.  Exact checks
     beside that argument:
     every kept shape is solved again in fractions and must have current in every wire, at least 1 / C(m, m/2) of the voltage; and of
     the networks that were dropped about 20,000 for each m (all of them up to 5 wires) are solved in fractions and must have an idle
     wire or unjoined terminals;
  2. it keeps one network of each shape (renumbering of the points other than the terminals, and exchange of the two terminals do not
     change the shape).  The rows are first thinned out by a cheap renumbering; up to 7 wires the list is also made without that
     thinning and must come out the same (with the word "both" also for the largest m; for 8 wires that takes more than an hour).
     This tries the thinning, it is not a second way of listing.  The series-parallel shapes ARE built a second time, from their
     trees, without the search of step 1, and must be the same shapes;
  3. for each shape, in exact fractions from the node equations (exact.py): the conductance after every one of the 2^m sets of cuts,
     the currents after every single cut, and whether it is series-parallel (by merging wires side by side and wires in a row);
  4. it groups the shapes by their conductances after at most two cuts (as sorted lists) and, inside each group, lists EVERY matching
     of the wires of every ordered pair (A, B), A = B included, under which these conductances agree wire by wire;
  5. for every such matching it compares the conductance after all 2^m sets of cuts, and it looks whether the two networks have the
     same loops under the matching (a set of wires, the source between the terminals counted as one more wire, has an even number of
     wires at every point of A exactly if the matched set has in B).
Statement 3 says: if A has no reversal, step 5 never finds a different conductance.

What the last line asks for, besides that:
  - no partner B of a network without reversal has a reversal itself, and no series-parallel network has a reversal (two things the
    proof gives and the statement does not say);
  - a matching keeps the loops exactly if no set of cuts tells the two networks apart (asked matching by matching), and up to 8
    wires every matching that was found keeps them (asked as a number, like those of the table below).  A matching with other
    loops in a pair where A has a reversal would contradict nothing in Statement 3; it would answer the open question, and the
    last line would then say False.  So every partner found here is the same network drawn differently and none is another
    network in that sense; that is what classical results on graphs lead one to expect once all conductances agree, and it
    limits what this search can show;
  - the numbers of shapes, of series-parallel shapes, of shapes without reversal, of groups, of pairs and of matchings are those in
    the table EXPECTED below, for 2 to 8 wires.  They are the numbers on which this program and a separately written program of a
    referee (Claude Opus 5.6, by Anthropic, an AI model; the second round, on the public text) agree; a referee of the first round
    had found the same numbers of shapes with a third program.  Without this the last line would stay True if the program lost
    networks or never compared two different shapes (the referee tried both);
  - the checks of the program on itself: the controls, the exact checks of step 1, the two lists of step 2, and three things a
    referee of the third round (Claude Opus 5.6) found unasked: that every list of m pairs was gone through (their number is
    known beforehand), that as many dropped networks were solved exactly as planned, and that in every one of them with joined
    terminals an idle wire was cut.
Also counted, and NOT part of Statement 3: what happens when A does have a reversal.  A different conductance there, with a reversal
in B as well, would contradict nothing; it would answer the question the text leaves open.

Controls.  The comparison of step 5 must report the ten-wire pair for ONE failure as different, after exactly 484 of the 1,024 sets
of cuts (the count changes if sets with many cuts are skipped).  Two wires in a row and two wires that both hang at the first
terminal differ only in a loop through the source, and must be reported as having different loops; this tries that the source is
counted as a wire.  Steps 4 and 5 must find matchings
that agree after two cuts and differ later where there are some: a network of 8 wires, four of them idle (found by a referee of the
proof, Claude Opus 5.6), against itself gives 96 such matchings, of which 64 differ later, at most at 24 sets of cuts, and exactly
the other 32 keep the loops (the numbers 96, 64 and 32 can be found by hand: 4 ways for the square times 24 orders of the four idle
wires, of which 8 keep the two pairs of wires side by side together).  The same network written with two orders of its wires goes
through the grouping and the loop over pairs of step 4 as if it were two shapes, and the loop must report 4 pairs, 384 matchings
and 256 with a late difference.  (No pair of two really different networks with a late difference exists with 8 wires or fewer, by
the referee's complete search, so the pair with 14 wires of known_pair.py is tried as well: the matching routine must list its
69,120 matchings, the known one among them, which must differ at 1,584 sets of cuts and change the loops.  That pair does not go
through the loop over pairs: all its matchings would take long.)  An unbalanced bridge must be reported as having a reversal.  Every shape must turn up as
its own partner under the matching of each wire with itself.

usage: python partner_search.py [largest m, 2 or more, default 6] [both]      (needs numpy; up to 6 wires: a quarter of a minute;
       up to 7: one to seven minutes; up to 8: twenty to thirty-five minutes, by how busy the machine is; exit 0 only
       if everything holds; output kept in partner_search.txt)
"""
import datetime
import functools
import itertools
import math
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from exact import solve, reversals, is_series_parallel  # noqa: E402

EPS = 1e-9
SAMPLE = 20000          # how many of the networks dropped in step 1 are solved exactly, for each number of wires
NAMES = ('shapes', 'sp', 'calm', 'groups', 'groups_with_two', 'calm_pairs', 'calm_pairs_other_shape', 'calm_matchings', 'wild_pairs', 'wild_matchings')
EXPECTED = {            # for each number of wires, the numbers called NAMES; see the first lines of this file for where they come from
    2: (2, 2, 2, 2, 0, 2, 0, 4, 0, 0),
    3: (4, 4, 4, 4, 0, 4, 0, 16, 0, 0),
    4: (11, 11, 11, 10, 1, 13, 2, 100, 0, 0),
    5: (30, 30, 30, 24, 6, 42, 12, 558, 0, 0),
    6: (100, 98, 98, 68, 25, 178, 80, 4218, 2, 4),
    7: (349, 328, 329, 198, 99, 791, 462, 30904, 26, 78),
    8: (1353, 1193, 1202, 643, 376, 3926, 2724, 272028, 241, 1122),
}


def all_active(m):
    """Step 1.  Returns (pairs, rows, total, dropped): rows = one row of pair numbers for each network in which every wire carries current;
    dropped = a sample of the rows that were NOT kept (all of them for small m, about SAMPLE otherwise), for the exact check in run()."""
    n = m + 1
    pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
    chunks = math.comb(len(pairs) + m - 1, m) // 40000 + 1
    per_chunk = max(1, -(-SAMPLE // chunks))
    rng = np.random.default_rng(20261225)
    dropped = []
    lap = np.zeros((len(pairs), n, n))
    for k, (u, v) in enumerate(pairs):
        lap[k, u, u] += 1
        lap[k, v, v] += 1
        lap[k, u, v] -= 1
        lap[k, v, u] -= 1
    flat = lap.reshape(len(pairs), n * n)
    tail = np.array([p[0] for p in pairs])
    head = np.array([p[1] for p in pairs])
    keep = [0] + list(range(2, n))
    it = itertools.combinations_with_replacement(range(len(pairs)), m)
    kept, total = [], 0
    while True:
        chunk = np.array(list(itertools.islice(it, 40000)), dtype=np.int64)
        if not len(chunk):
            break
        total += len(chunk)
        count = np.zeros((len(chunk), len(pairs)))
        np.add.at(count, (np.arange(len(chunk))[:, None], chunk), 1.0)              # how often each node pair occurs in each network
        mat = (count @ flat).reshape(-1, n, n)[:, keep][:, :, keep] + EPS * np.eye(n - 1)
        rhs = np.zeros((len(chunk), n - 1, 1))
        rhs[:, 0, 0] = 1.0
        full = np.zeros((len(chunk), n))
        full[:, keep] = np.linalg.solve(mat, rhs)[:, :, 0]          # potentials for a unit current into node 0, node 1 at zero
        row = np.arange(len(chunk))[:, None]
        drop = (full[row, tail[chunk]] - full[row, head[chunk]]) / full[:, [0]]
        good = (full[:, 0] < 1e6) & (np.abs(drop).min(axis=1) > 1e-6)
        kept.append(chunk[good])
        bad = chunk[~good]
        dropped.append(bad if len(bad) <= per_chunk else bad[rng.choice(len(bad), per_chunk, replace=False)])
    return pairs, np.concatenate(kept), total, np.concatenate(dropped)


def renumbered(pairs, rows, m):
    """Each network with its points (other than the terminals) renumbered in the order of a few numbers that do not depend on the numbering:
    wires at the point, wires from it to each terminal, wires at its neighbours.  The result is the same network drawn with other numbers, and
    networks of the same shape often become equal rows; equal rows are kept once.  Only a saving: the complete comparison follows."""
    n = m + 1
    tail = np.array([p[0] for p in pairs])
    head = np.array([p[1] for p in pairs])
    index2 = np.zeros((n, n), dtype=np.int64)
    for k, (u, v) in enumerate(pairs):
        index2[u, v] = index2[v, u] = k
    out = []
    for start in range(0, len(rows), 200000):
        part = rows[start:start + 200000]
        r = np.arange(len(part))[:, None]
        T, H = tail[part], head[part]
        deg = np.zeros((len(part), n), dtype=np.int64)
        np.add.at(deg, (r, T), 1)
        np.add.at(deg, (r, H), 1)
        near = np.zeros((2, len(part), n), dtype=np.int64)                    # wires from each point to terminal 0 and to terminal 1
        for term in (0, 1):
            rr, cc = np.nonzero(T == term)                                     # the terminal is always the lower end of its pair
            np.add.at(near[term], (rr, H[rr, cc]), 1)
        nb = np.zeros((len(part), n), dtype=np.int64)
        np.add.at(nb, (r, T), deg[r, H])
        np.add.at(nb, (r, H), deg[r, T])
        key = ((deg * 64 + near[0]) * 64 + near[1]) * 4096 + nb
        key[:, 0], key[:, 1] = -2, -1                                          # the terminals keep their numbers
        order = np.argsort(key, axis=1, kind='stable')                         # order[row, new number] = old number
        to = np.empty_like(order)
        np.put_along_axis(to, order, np.broadcast_to(np.arange(n), order.shape), axis=1)
        new = index2[to[r, T], to[r, H]]
        new.sort(axis=1)
        out.append(np.unique(new, axis=0))
    return np.unique(np.concatenate(out), axis=0)


def one_of_each_shape(pairs, rows, m, first_renumber=True):
    """Step 2.  One network of each shape: for every network the smallest code among all its renumberings (terminals fixed or exchanged)
    is computed, and the distinct smallest codes are turned back into networks.  With first_renumber the rows are first thinned out by
    renumbered(); the result must be the same without it, which run() checks for up to 7 wires."""
    n = m + 1
    if first_renumber:
        rows = renumbered(pairs, rows, m)
    index = {p: k for k, p in enumerate(pairs)}
    base = len(pairs)
    powers = base ** np.arange(m - 1, -1, -1, dtype=np.int64)
    best = rows @ powers
    for ends in ((0, 1), (1, 0)):
        for perm in itertools.permutations(range(2, n)):
            to = ends + perm
            tab = np.array([index[tuple(sorted((to[u], to[v])))] for u, v in pairs], dtype=np.int64)
            np.minimum(best, np.sort(tab[rows], axis=1) @ powers, out=best)
    codes = np.unique(best)
    return np.stack([(codes // q) % base for q in powers], axis=1)


def series_parallel_shapes(pairs, m):
    """Every series-parallel network with m wires, built from its tree and brought to the same form as in step 2.  Parts in a row are
    taken in every order, parts side by side in one order.  This is a second way to the series-parallel part of the list of shapes:
    it uses neither the node equations nor the search through all networks, only the renumbering of step 2."""
    def parts(size, kind):                                   # what may stand below a node: a single wire, or a node of the other kind
        return ('L',) if size == 1 else trees(size, 'P' if kind == 'S' else 'S')

    @functools.lru_cache(maxsize=None)
    def trees(n, kind):
        out = []
        if kind == 'S':
            def go(left, chosen):
                if left == 0:
                    out.append(('S', tuple(chosen)))
                    return
                for size in range(1, left + 1 if chosen else left):
                    for t in parts(size, 'S'):
                        go(left - size, chosen + [t])
            go(n, [])
        else:
            options = [(size, t) for size in range(1, n) for t in parts(size, 'P')]

            def go(left, start, chosen):
                if left == 0:
                    out.append(('P', tuple(chosen)))
                    return
                for k in range(start, len(options)):
                    if options[k][0] <= left and (chosen or options[k][0] < n):
                        go(left - options[k][0], k, chosen + [options[k][1]])
            go(n, 0, [])
        return tuple(out)

    def build(node, s, t, edges, fresh):
        if node == 'L':
            edges.append((s, t))
        elif node[0] == 'P':
            for c in node[1]:
                build(c, s, t, edges, fresh)
        else:
            pts = [s] + [next(fresh) for _ in node[1][1:]] + [t]
            for c, a, b in zip(node[1], pts, pts[1:]):
                build(c, a, b, edges, fresh)

    index = {p: k for k, p in enumerate(pairs)}
    rows = []
    for tree in (('L',) if m == 1 else trees(m, 'S') + trees(m, 'P')):
        edges = []
        build(tree, 0, 1, edges, itertools.count(2))
        assert len(edges) == m
        rows.append(sorted(index[tuple(sorted(e))] for e in edges))
    rows = np.unique(np.array(rows, dtype=np.int64), axis=0)
    return len(rows), {tuple(int(x) for x in r) for r in one_of_each_shape(pairs, rows, m, first_renumber=False)}


def table(edges):
    """Conductance after every set of cuts; entry s belongs to the set whose wires are the bits of s."""
    m = len(edges)
    return [solve(edges, frozenset(i for i in range(m) if s >> i & 1))[0] for s in range(1 << m)]


def matchings(ta, tb, m):
    """Every matching of the wires of A to those of B with equal conductance after every single cut and every pair of cuts."""
    out, used, sigma = [], [False] * m, []

    def go(i):
        if i == m:
            out.append(tuple(sigma))
            return
        for b in range(m):
            if used[b] or tb[1 << b] != ta[1 << i]:
                continue
            if any(tb[1 << b | 1 << sigma[j]] != ta[1 << i | 1 << j] for j in range(i)):
                continue
            used[b] = True
            sigma.append(b)
            go(i + 1)
            sigma.pop()
            used[b] = False
    go(0)
    return out


def differs(ta, tb, sigma, m):
    """Number of sets of cuts after which A and B, matched by sigma, conduct differently."""
    moved = [0] * (1 << m)
    bad = 0
    for s in range(1, 1 << m):
        low = s & -s
        moved[s] = moved[s ^ low] | 1 << sigma[low.bit_length() - 1]
        bad += ta[s] != tb[moved[s]]
    return bad


def star_span(edges, m, place):
    """The loops of a network, in a form that can be compared.  Every point gives the set of wires that end there (the source between the
    terminals is wire number m; wire k of the list is written at place[k]).  Returned is the reduced basis, over the numbers 0 and 1, of
    what these sets span.  Two networks have the same loops under a matching exactly if these bases are equal: a set of wires has an even
    number of wires at every point exactly if it meets each of the spanned sets in an even number of wires."""
    star = {0: 1 << m, 1: 1 << m}
    for k, (u, v) in enumerate(edges):
        bit = 1 << place[k]
        star[u] = star.get(u, 0) ^ bit
        star[v] = star.get(v, 0) ^ bit
    basis = {}
    for x in star.values():
        while x:
            top = x.bit_length() - 1
            if top not in basis:
                basis[top] = x
                break
            x ^= basis[top]
    tops = sorted(basis)
    for low in tops:
        for high in tops:
            if high > low and basis[high] >> low & 1:
                basis[high] ^= basis[low]
    return tuple(basis[top] for top in tops)


def same_loops(A, B, sigma, m):
    place = [0] * m
    for i, b in enumerate(sigma):
        place[b] = i                                              # wire b of B is matched with wire i of A
    return star_span(B['edges'], m, place) == A['span']


def describe(edges, m):
    """Step 3 for one network."""
    idle, strict, _ = reversals(edges)
    t = table(edges)
    key = (t[0], tuple(sorted(t[1 << i] for i in range(m))), tuple(sorted(t[1 << i | 1 << j] for i in range(m) for j in range(i))))
    return {'edges': edges, 'table': t, 'key': key, 'idle': idle, 'calm': not strict, 'sp': is_series_parallel(edges),
            'span': star_span(edges, m, list(range(m)))}


def compare(nets, m):
    """Steps 4 and 5 for a list of networks.  Returns the counts and the first pair with a late difference where A has a reversal."""
    groups = {}
    for k, x in enumerate(nets):
        groups.setdefault(x['key'], []).append(k)
    c = dict.fromkeys(('calm_pairs', 'calm_pairs_other_shape', 'calm_matchings', 'calm_bad_matchings', 'calm_partner_not_calm', 'calm_sp_partner_not_sp',
                       'wild_pairs', 'wild_matchings', 'wild_bad_matchings', 'wild_bad_pairs', 'wild_bad_one_side_calm', 'with_itself',
                       'same_loops', 'same_loops_and_late', 'other_loops_none_late'), 0)
    c['groups'], c['groups_with_two'] = len(groups), sum(len(g) > 1 for g in groups.values())
    example = None
    for members in groups.values():
        for a in members:
            for b in members:
                A, B = nets[a], nets[b]
                found = matchings(A['table'], B['table'], m)
                if not found:
                    continue
                late = [differs(A['table'], B['table'], sigma, m) > 0 for sigma in found]
                loops = [same_loops(A, B, sigma, m) for sigma in found]
                bad = sum(late)
                c['same_loops'] += sum(loops)
                c['same_loops_and_late'] += sum(x and y for x, y in zip(loops, late))
                c['other_loops_none_late'] += sum(not x and not y for x, y in zip(loops, late))
                c['with_itself'] += a == b and tuple(range(m)) in found
                if A['calm']:
                    c['calm_pairs'] += 1
                    c['calm_pairs_other_shape'] += a != b
                    c['calm_matchings'] += len(found)
                    c['calm_bad_matchings'] += bad
                    c['calm_partner_not_calm'] += not B['calm']
                    c['calm_sp_partner_not_sp'] += A['sp'] and not B['sp']
                else:
                    c['wild_pairs'] += 1
                    c['wild_matchings'] += len(found)
                    c['wild_bad_matchings'] += bad
                    c['wild_bad_pairs'] += bad > 0
                    c['wild_bad_one_side_calm'] += bad > 0 and B['calm']
                    if bad and example is None:
                        example = (A['edges'], B['edges'], found[late.index(True)])
    return c, example


def controls(say):
    def net(text):
        return [(int(w[0]), int(w[1])) for w in text.split()]
    first, second = net('02 03 14 15 16 17 24 25 36 37'), net('02 12 03 04 15 16 37 47 57 67')
    ta, tb = table(first), table(second)
    single = all(ta[1 << i] == tb[1 << i] for i in range(10)) and ta[0] == tb[0]
    bad = differs(ta, tb, tuple(range(10)), 10)
    found = len(matchings(ta, tb, 10))
    bridge = [(0, 2), (2, 4), (4, 1), (0, 5), (5, 3), (3, 1), (2, 3)]
    idle, strict, _ = reversals(bridge)
    say(f'controls: the ten-wire pair for one failure agrees after no cut and single cuts: {single} | sets of cuts with different conductance: {bad} of 1024 | '
        f'matchings that agree after two cuts: {found} | unbalanced bridge: idle wires {idle}, reversals {strict}')
    ok = single and bad == 484 and found == 0 and not idle and len(strict) > 0

    def loops_of(text):
        edges = net(text)
        return {'edges': edges, 'span': star_span(edges, len(edges), list(range(len(edges))))}
    row, fork = loops_of('02 12'), loops_of('02 03')               # they differ only in a loop that passes through the source
    seen = not same_loops(row, fork, (0, 1), 2)
    turned = same_loops(row, row, (1, 0), 2)
    say(f'controls: the source counts as a wire of the loops: two wires in a row against two wires that hang at the first terminal have other loops: {seen} | '
        f'two wires in a row against themselves, exchanged: the same loops: {turned}')
    ok &= seen and turned

    eight = describe(net('02 03 12 13 24 24 43 43'), 8)             # a balanced square with a doubled path across it: the four wires across are idle
    found8 = matchings(eight['table'], eight['table'], 8)
    late8 = [differs(eight['table'], eight['table'], sigma, 8) for sigma in found8]
    loops8 = [same_loops(eight, eight, sigma, 8) for sigma in found8]
    straight = tuple(range(8))
    straight_ok = straight in found8 and differs(eight['table'], eight['table'], straight, 8) == 0
    say(f'controls: a network of 8 wires, 4 of them idle ({len(eight["idle"])} found idle), against itself: matchings that agree after two cuts: {len(found8)} | '
        f'of these with a set of cuts that conducts differently: {sum(x > 0 for x in late8)} (sets of cuts at most: {max(late8)}) | with the same loops: {sum(loops8)}, '
        f'and these are the ones without a difference: {all((x == 0) == y for x, y in zip(late8, loops8))} | each wire matched with itself: '
        f'{"found, no difference" if straight_ok else "WRONG"}')
    ok &= (len(eight['idle']) == 4 and len(found8) == 96 and sum(x > 0 for x in late8) == 64 and max(late8) == 24 and sum(loops8) == 32
           and all((x == 0) == y for x, y in zip(late8, loops8)) and straight_ok)

    again = describe(net('02 03 12 13 24 43 24 43'), 8)             # the same network, its sixth and seventh wires written in the other order
    c, _ = compare([eight, again], 8)
    say(f'controls: that network written with two orders of its wires, through the grouping and the loop over pairs: groups {c["groups"]} | pairs with a matching '
        f'{c["calm_pairs"]} (of two different entries: {c["calm_pairs_other_shape"]}) | matchings {c["calm_matchings"]} | with a set of cuts that conducts differently: '
        f'{c["calm_bad_matchings"]} | with the same loops: {c["same_loops"]}')
    ok &= (c['groups'] == 1 and c['calm_pairs'] == 4 and c['calm_pairs_other_shape'] == 2 and c['calm_matchings'] == 384 and c['calm_bad_matchings'] == 256
           and c['same_loops'] == 128 and c['same_loops_and_late'] == 0 and c['other_loops_none_late'] == 0 and c['wild_pairs'] == 0)

    one = describe(net('02 03 12 13 24 25 34 35 46 65 47 75 48 85'), 14)   # the pair with 14 wires of known_pair.py: two different networks
    two = describe(net('02 03 12 13 24 25 34 35 45 46 67 75 68 85'), 14)
    found14 = matchings(one['table'], two['table'], 14)
    straight = tuple(range(14))
    late14 = differs(one['table'], two['table'], straight, 14)
    say(f'controls: the pair with 14 wires: the same conductances after at most two cuts as sorted lists: {one["key"] == two["key"]} | matchings that agree after '
        f'two cuts: {len(found14)} | the known matching is among them: {straight in found14} | it differs at {late14} sets of cuts | it keeps the loops: '
        f'{same_loops(one, two, straight, 14)}')
    ok &= one['key'] == two['key'] and len(found14) == 69120 and straight in found14 and late14 == 1584 and not same_loops(one, two, straight, 14)
    return bool(ok)


def run(m, say, both=False):
    start = time.time()
    pairs, rows, total, dropped = all_active(m)
    wrongly = idle_cuts = idle_cuts_wrong = joined = without_idle_cut = 0
    for r in dropped:                                             # the floating-point step must not have dropped a network with current in every wire
        edges = [pairs[k] for k in r]
        C, drops = solve(edges)
        wrongly += C != 0 and all(x != 0 for x in drops)
        if C != 0:                                                # and the cut of an idle wire must leave the conductance as it is
            joined += 1
            before = idle_cuts
            for k, x in enumerate(drops):
                if x == 0:
                    idle_cuts += 1
                    idle_cuts_wrong += solve(edges, frozenset([k]))[0] != C
            without_idle_cut += idle_cuts == before
    every_list = total == math.comb(math.comb(m + 1, 2) + m - 1, m)            # the number of lists of m pairs, a pair may come several times
    sample_full = len(dropped) >= min(SAMPLE, total - len(rows))
    idle_cut_in_each = joined > 0 and without_idle_cut == wrongly
    reps = one_of_each_shape(pairs, rows, m)
    twice = m <= 7 or both
    if twice:                                                     # the thinning in step 2 must not change the list of shapes
        assert np.array_equal(reps, one_of_each_shape(pairs, rows, m, first_renumber=False)), 'the list of shapes changes without the thinning'
    nets = []
    least = None
    cut_lowers = True
    for r in reps:
        x = describe([pairs[k] for k in r], m)
        assert not x['idle'], ('the floating-point step kept a network with an idle wire', x['edges'])
        smallest = min(abs(d) for d in solve(x['edges'])[1])
        least = smallest if least is None else min(least, smallest)
        cut_lowers &= all(x['table'][1 << i] < x['table'][0] for i in range(m))
        nets.append(x)
    c, example = compare(nets, m)
    c.update({'shapes': len(nets), 'calm': sum(x['calm'] for x in nets), 'sp': sum(x['sp'] for x in nets), 'sp_not_calm': sum(x['sp'] and not x['calm'] for x in nets),
              'calm_not_sp': sum(x['calm'] and not x['sp'] for x in nets), 'dropped_checked': len(dropped), 'dropped_wrongly': wrongly,
              'idle_cuts': idle_cuts, 'idle_cuts_wrong': idle_cuts_wrong, 'cut_lowers': cut_lowers, 'least_ok': least >= Fraction(1, math.comb(m, m // 2)),
              'every_list': every_list, 'sample_full': sample_full, 'idle_cut_in_each': idle_cut_in_each})
    drawn, built = series_parallel_shapes(pairs, m)
    listed = {tuple(int(v) for v in r) for r, x in zip(reps, nets) if x['sp']}
    c['sp_built'], c['sp_drawn'], c['sp_same'] = len(built), drawn, built == listed
    all_matchings = c['calm_matchings'] + c['wild_matchings']
    c['as_expected'] = m not in EXPECTED or tuple(c[name] for name in NAMES) == EXPECTED[m]
    say(f'm = {m}: networks gone through {total} | every wire carries current {len(rows)} | shapes {len(nets)} | series-parallel {c["sp"]} | '
        f'no single cut reverses a current {c["calm"]} (not series-parallel: {c["calm_not_sp"]}; series-parallel WITH a reversal: {c["sp_not_calm"]})')
    say(f'        of the networks dropped because some wire seemed to carry no current, {c["dropped_checked"]} solved exactly: {c["dropped_wrongly"]} dropped wrongly | '
        f'in them the cut of an idle wire changed the conductance in {idle_cuts_wrong} of {idle_cuts} cuts | in the shapes every single cut lowers the conductance: '
        f'{cut_lowers} | smallest current in a shape: {least} of the voltage (at least 1/{math.comb(m, m // 2)}: {c["least_ok"]}) | every list of {m} pairs '
        f'was gone through: {every_list} | as many dropped networks solved as planned: {sample_full} | an idle wire cut in each of the {joined} of them with joined '
        f'terminals: {idle_cut_in_each}')
    say(f'        series-parallel networks built from their trees: {c["sp_drawn"]} drawings, {c["sp_built"]} shapes, the same shapes as the series-parallel ones in the '
        f'list: {c["sp_same"]} | list of shapes made again without the first thinning: {"yes, the same list" if twice else "no (only with the word both)"}')
    say(f'        groups of shapes with the same conductances after at most two cuts: {c["groups"]}, with more than one shape: {c["groups_with_two"]} | '
        f'shapes found as their own partner under the matching of each wire with itself: {c["with_itself"]}')
    say(f'        A without reversal: pairs (A, B) with a matching {c["calm_pairs"]} (B another shape: {c["calm_pairs_other_shape"]}) | matchings {c["calm_matchings"]} | '
        f'matchings with a set of cuts that conducts differently: {c["calm_bad_matchings"]} | B with a reversal: {c["calm_partner_not_calm"]} | '
        f'A series-parallel and B not: {c["calm_sp_partner_not_sp"]}')
    say(f'        A with a reversal: pairs with a matching {c["wild_pairs"]} | matchings {c["wild_matchings"]} | matchings with a set of cuts that conducts differently: '
        f'{c["wild_bad_matchings"]} in {c["wild_bad_pairs"]} pairs (B without reversal in {c["wild_bad_one_side_calm"]} of them)')
    say(f'        matchings under which A and B have the same loops: {c["same_loops"]} of {all_matchings} | the numbers of this m are those of the table EXPECTED: '
        f'{c["as_expected"] if m in EXPECTED else "no entry for this m"} | seconds {time.time() - start:.0f}')
    if example:
        say(f'        first pair that agrees after two cuts and not after all: A {example[0]} B {example[1]} matching {example[2]}')
    c['all_matchings'] = all_matchings
    return c


def main():
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    if top < 2:
        print('the largest number of wires must be 2 or more: with fewer no network is tried')
        return 2
    both = 'both' in sys.argv[2:]
    out = []

    def say(line):
        out.append(line)
        print(line, flush=True)
    say(f'A network without reversals against every partner, run {datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}, '
        f'Python {sys.version.split()[0]}, numpy {np.__version__}')
    ok = controls(say)
    statement = True
    beyond = 0
    for m in range(2, top + 1):
        c = run(m, say, both and m == top)
        statement &= c['calm_bad_matchings'] == 0
        ok &= (c['calm_bad_matchings'] == 0 and c['sp_not_calm'] == 0 and c['calm_partner_not_calm'] == 0 and c['wild_bad_one_side_calm'] == 0
               and c['dropped_wrongly'] == 0 and c['idle_cuts_wrong'] == 0 and c['cut_lowers'] and c['least_ok'] and c['sp_same']
               and c['with_itself'] == c['shapes'] and c['calm'] > 0 and c['as_expected']
               and c['every_list'] and c['sample_full'] and c['idle_cut_in_each']
               and c['same_loops_and_late'] == 0 and c['other_loops_none_late'] == 0
               and (m not in EXPECTED or c['same_loops'] == c['all_matchings']))
        beyond += c['wild_bad_matchings']
    say(f'Statement 3 on these networks (A without reversal: no matching with a set of cuts that conducts differently): {statement}')
    say(f'not part of Statement 3: matchings that agree after two cuts and differ after some set of cuts, in pairs where A has a reversal: {beyond} '
        f'(in such a pair B has a reversal too, or the last line would say False)')
    say(f'ALL CHECKS HOLD: {bool(ok)}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
