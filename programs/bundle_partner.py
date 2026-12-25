"""Exhaustive small-case test of Statement 2 of EXCLUSIONS.md, which GPT-6 (by OpenAI, in Codex), an AI model, reported with a proof on 2026-12-25.
This program was written by Claude Fable 5.2 (by Anthropic), also an AI model.

The statement.  Let A be a bundle: k paths of unit wires side by side between the two terminals, sharing nothing but the terminals.
Let B be ANY two-terminal network with the same number of unit wires, and match the wires of A and B one to one.  If the conductance
is the same in A and B after no cut, after every single cut and after every pair of matched cuts, then every set of cuts that
disconnects A disconnects B and the other way round.  (So a bundle cannot be a member of a stopping pair for two failures.)

What this program does, sharing nothing with the proof.  For every number of wires m up to the limit it goes through EVERY network B
with m wires (every multiset of m node pairs on m + 1 nodes), and every bundle A with m wires.  More nodes are not needed: a network of
m wires that uses more than m + 1 nodes either leaves the terminals unjoined or has a piece joined to neither terminal, whose wires carry
no current; neither can agree with a bundle, where the conductance is positive and every single cut lowers it.
A fast floating-point filter keeps the B whose conductance and single-cut conductances could equal those of A (tolerance 1e-6); for the
survivors everything is recomputed in exact fractions (so no verdict rests on a floating-point number; the filter could only do harm by
dropping a true partner, and its leak of 1e-9 at every node raises a conductance by at most m times 1e-9, far below the tolerance),
every matching of the wires with equal conductances after at most two cuts is
listed, and for each matching all 2^m sets of cuts are compared.  It also reports whether B is the same bundle as A.

Teeth: the published ten-wire pair for ONE failure (equal after single cuts, a pair of cuts separates only the first) is pushed through
the same comparison of cut sets and must be reported as different.

usage:  python bundle_partner.py [largest m, default 6]     (needs numpy; up to 6 wires: seconds; up to 7: five to nine minutes, output kept in
        bundle_partner.txt)
"""
import datetime
import itertools
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from net import conductance, connected  # noqa: E402

EPS, TOL = 1e-9, 1e-6


def partitions(m, largest=None):
    largest = largest or m
    if m == 0:
        yield ()
        return
    for first in range(min(m, largest), 0, -1):
        for rest in partitions(m - first, first):
            yield (first,) + rest


def bundle_edges(lengths):
    edges, node = [], 2
    for length in lengths:
        prev = 0
        for step in range(length):
            nxt = 1 if step == length - 1 else node
            if nxt != 1:
                node += 1
            edges.append((prev, nxt))
            prev = nxt
    return edges


def decks(edges):
    m = len(edges)
    g = [Fraction(1)] * m
    c0 = conductance(edges, g)
    c1 = [conductance(edges, g, {i}) for i in range(m)]
    c2 = {(i, j): conductance(edges, g, {i, j}) for i, j in itertools.combinations(range(m), 2)}
    return c0, c1, c2


def matchings(da, db):
    """All one-to-one matchings of the wires of A to the wires of B with equal conductance after every single cut and every pair of cuts."""
    (_, a1, a2), (_, b1, b2) = da, db
    m = len(a1)
    out, used, sigma = [], [False] * m, []

    def go(i):
        if i == m:
            out.append(tuple(sigma))
            return
        for b in range(m):
            if used[b] or b1[b] != a1[i]:
                continue
            if any(b2[(min(b, sigma[j]), max(b, sigma[j]))] != a2[(j, i)] for j in range(i)):
                continue
            used[b] = True
            sigma.append(b)
            go(i + 1)
            sigma.pop()
            used[b] = False
    go(0)
    return out


def cut_sets_differ_slow(ea, eb, sigma):
    """Number of sets of matched cuts that disconnect exactly one of the two networks (plain version, kept as the reference)."""
    m, bad = len(ea), 0
    for r in range(m + 1):
        for s in itertools.combinations(range(m), r):
            bad += connected(ea, frozenset(s)) != connected(eb, frozenset(sigma[i] for i in s))
    return bad


_FAMILY = {}


def family(edges):
    """All sets of cuts that disconnect the network, each set written as a number (bit i = wire i is cut).  Remembered per network."""
    key = tuple(edges)
    if key not in _FAMILY:
        m = len(edges)
        _FAMILY[key] = frozenset(s for s in range(1 << m) if not connected(edges, frozenset(i for i in range(m) if s >> i & 1)))
        if len(_FAMILY) > 200000:
            _FAMILY.clear()
            _FAMILY[key] = family(edges)
    return _FAMILY[key]


def cut_sets_differ(ea, eb, sigma):
    """Same count as cut_sets_differ_slow: every one of the 2^m sets is compared, but each network is examined only once."""
    m = len(ea)
    fa, fb = family(ea), family(eb)
    moved = [0] * (1 << m)                      # moved[s] = the set s of wires of A, renamed to the matched wires of B
    for s in range(1, 1 << m):
        low = s & -s
        moved[s] = moved[s ^ low] | 1 << sigma[low.bit_length() - 1]
    image = {moved[s] for s in fa}
    return len(image ^ fb)


def is_bundle_with(edges, lengths):
    """True if the network is k disjoint paths between the terminals with exactly these lengths."""
    deg = {}
    for u, v in edges:
        deg[u] = deg.get(u, 0) + 1
        deg[v] = deg.get(v, 0) + 1
    if any(d != 2 for node, d in deg.items() if node > 1):
        return False
    left, found = list(edges), []
    while any(0 in e for e in left):
        e = next(x for x in left if 0 in x)
        left.remove(e)
        at, length = (e[1] if e[0] == 0 else e[0]), 1
        while at != 1:
            nxt = [x for x in left if at in x]
            if len(nxt) != 1:
                return False
            left.remove(nxt[0])
            at = nxt[0][1] if nxt[0][0] == at else nxt[0][0]
            length += 1
            if at == 0:
                return False
        found.append(length)
    return not left and sorted(found) == sorted(lengths)


def float_conductance(idx, lap, n):
    """Conductances of a batch of networks given as rows of node-pair numbers (floating point, leak EPS to keep every system solvable)."""
    big = lap[idx].sum(axis=1)
    keep = [0] + list(range(2, n))
    mat = big[:, keep][:, :, keep] + EPS * np.eye(n - 1)
    rhs = np.zeros((len(idx), n - 1, 1))
    rhs[:, 0, 0] = 1.0
    return 1.0 / np.linalg.solve(mat, rhs)[:, 0, 0]


def run(m, say):
    n = m + 1
    pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
    lap = np.zeros((len(pairs), n, n))
    for k, (u, v) in enumerate(pairs):
        lap[k, u, u] += 1
        lap[k, v, v] += 1
        lap[k, u, v] -= 1
        lap[k, v, u] -= 1
    bundles = [(p, bundle_edges(p)) for p in partitions(m)]
    bdecks = [decks(e) for _, e in bundles]
    targets = np.array([float(d[0]) for d in bdecks])
    singles = [np.sort(np.array([float(x) for x in d[1]])) for d in bdecks]
    count = {'networks': 0, 'same_conductance': 0, 'same_single_cuts': 0, 'exact_same_two_cut_lists': 0, 'with_a_matching': 0, 'matchings': 0,
             'matchings_with_different_cut_sets': 0, 'partners_that_are_another_network': 0}
    it = itertools.combinations_with_replacement(range(len(pairs)), m)
    while True:
        chunk = np.array(list(itertools.islice(it, 40000)), dtype=np.int64)
        if not len(chunk):
            break
        count['networks'] += len(chunk)
        c = float_conductance(chunk, lap, n)
        hit = np.abs(c[:, None] - targets[None, :]) < TOL
        rows = np.nonzero(hit.any(axis=1))[0]
        if not len(rows):
            continue
        count['same_conductance'] += len(rows)
        sub = chunk[rows]
        cut = np.stack([float_conductance(np.delete(sub, p, axis=1), lap, n) for p in range(m)], axis=1)
        cut.sort(axis=1)
        for r, row in enumerate(rows):
            for t in np.nonzero(hit[row])[0]:
                if np.abs(cut[r] - singles[t]).max() >= TOL:
                    continue
                count['same_single_cuts'] += 1
                eb = [pairs[k] for k in chunk[row]]
                db, da = decks(eb), bdecks[t]
                if db[0] != da[0] or sorted(db[1]) != sorted(da[1]) or sorted(db[2].values()) != sorted(da[2].values()):
                    continue
                count['exact_same_two_cut_lists'] += 1
                found = matchings(da, db)
                if not found:
                    continue
                count['with_a_matching'] += 1
                count['matchings'] += len(found)
                same = is_bundle_with(eb, bundles[t][0])
                count['partners_that_are_another_network'] += not same
                for sigma in found:
                    count['matchings_with_different_cut_sets'] += cut_sets_differ(bundles[t][1], eb, sigma) > 0
    say(f'm = {m}: bundles {len(bundles)} | networks gone through {count["networks"]} | same conductance as a bundle {count["same_conductance"]}'
        f' | same single-cut list too {count["same_single_cuts"]} | exactly the same lists after 0, 1 and 2 cuts {count["exact_same_two_cut_lists"]}')
    say(f'        with a matching of the wires {count["with_a_matching"]} (matchings {count["matchings"]}) | matchings whose cut sets differ: '
        f'{count["matchings_with_different_cut_sets"]} | partners that are not the same bundle: {count["partners_that_are_another_network"]}')
    return count


def teeth(say):
    """The published pair for one failure: equal after single cuts, but a pair of cuts separates only the first network."""
    def net(text):
        return [(int(w[0]), int(w[1])) for w in text.split()]
    first, second = net('02 03 14 15 16 17 24 25 36 37'), net('02 12 03 04 15 16 37 47 57 67')
    da, db = decks(first), decks(second)
    single_ok = da[0] == db[0] and all(x == y for x, y in zip(da[1], db[1]))
    differ = cut_sets_differ(first, second, tuple(range(10)))
    assert differ == cut_sets_differ_slow(first, second, tuple(range(10))), 'the fast and the plain comparison of cut sets disagree'
    shuffled = (3, 1, 4, 0, 2)                  # the two comparisons must also agree on an arbitrary matching of two small networks
    small_a, small_b = bundle_edges((2, 3)), [(0, 2), (2, 1), (0, 3), (3, 1), (2, 3)]
    assert cut_sets_differ(small_a, small_b, shuffled) == cut_sets_differ_slow(small_a, small_b, shuffled) > 0
    two_cut = sum(da[2][k] != db[2][k] for k in da[2])
    say(f'teeth: the ten-wire pair for one failure: equal after no cut and every single cut: {single_ok} | sets of cuts that disconnect exactly one of the two: {differ}'
        f' | pairs of cuts with different conductance: {two_cut} of 45 | matchings equal after two cuts: {len(matchings(da, db))}')
    return single_ok and differ > 0 and two_cut > 0


def main():
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    out = []

    def say(line):
        out.append(line)
        print(line, flush=True)
    say(f'Bundles against every network with the same number of unit wires, run {datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}, '
        f'Python {sys.version.split()[0]}, numpy {np.__version__}')
    ok = teeth(say)
    start = time.time()
    for m in range(2, top + 1):
        c = run(m, say)
        ok &= c['matchings_with_different_cut_sets'] == 0 and c['with_a_matching'] >= 1 and c['partners_that_are_another_network'] == 0
    say(f'seconds: {time.time() - start:.0f}')
    say(f'ALL CHECKS HOLD: {ok}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
