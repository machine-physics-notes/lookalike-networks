# AI-generated (model: Claude Opus 5.5, by Anthropic), not checked by a person.
"""Can a part that hangs on a single point help a stopping pair? (README, "How many wires does the theorem need for k = 2?"; the search is stopping_pairs.py)

A wire in such a part never carries current. In a smallest stopping pair no such wire is matched with another one (both could be taken out), so it is matched
with a wire of the other network that carries no current after any set of at most k - 1 cuts. Without their hanging parts both networks lie in the class that
stopping_pairs.py searches: several wires between two points allowed, none between the terminals, no part that hangs on a single point.

    python hanging_parts.py 2 M N   k = 2: the networks of that class with 6 to M wires and 3 to N points, the terminals included, that survive any two cuts.
                                    Which have a wire that carries no current intact and after every single cut? If none does, no stopping pair with at
                                    most M wires has a hanging part. The first few such wires are checked again by node equations.
    python hanging_parts.py 1 M N   k = 1: the networks of that class with 4 to M wires and 3 to N points that survive any single cut, filed under their
                                    conductance and the conductances after those single cuts that change it, across all sizes. A group that holds a network
                                    some two cuts stop and one that no two cuts stop gives a stopping pair, after wires that hang on a terminal fill up the
                                    smaller one (the added wires and the idle wires all leave the conductance unchanged).
"""
import collections
import itertools
import sys
import time

import numpy as np

from stopping_pairs import conductance, cond, run, wires_of


def networks(K, m, NMAX):
    """every network of the class with m wires and 3 to NMAX points that survives any K cuts, with 'no K + 1 cuts stop it'"""
    for n in range(3, NMAX + 1):
        PAIRS = np.array([(a, b) for a, b in itertools.combinations(range(n), 2) if (a, b) != (0, 1)])
        for first in range(m + 1):
            size = 200000
            while True:
                out, sig, strong = np.zeros((size, len(PAIRS)), np.int64), np.zeros(size, np.uint64), np.zeros(size, np.bool_)
                c, _ = run(first, m, PAIRS, n, K, out, sig, strong)
                if c <= size:
                    break
                size = c
            for x, st in zip(out[:c], strong[:c]):
                yield n, wires_of(n, x), bool(st)


def spanning_tree_conductance(n, wires):
    ea = np.array([a for a, _ in wires], np.int64)
    eb = np.array([b for _, b in wires], np.int64)
    memo = {}

    def C(gone):
        if gone not in memo:
            memo[gone] = cond(ea, eb, len(wires), n, gone)
        return memo[gone]
    return C


def always_idle(n, wires):
    """wires that carry no current intact and after every single cut of another wire: taking them out never changes the conductance"""
    C = spanning_tree_conductance(n, wires)
    m = len(wires)
    return [e for e in range(m)
            if C(1 << e) == C(0) and all(C((1 << f) | (1 << e)) == C(1 << f) for f in range(m) if f != e)]


def check_idle_by_node_equations(n, wires, e):
    m = len(wires)
    if conductance(n, wires, {e}) != conductance(n, wires, set()):
        return False
    return all(conductance(n, wires, {f, e}) == conductance(n, wires, {f}) for f in range(m) if f != e)


def two_failures(M, NMAX):
    t0 = time.time()
    found = []
    for m in range(6, M + 1):
        count = with_idle = 0
        for n, wires, _ in networks(2, m, min(NMAX, m - 1)):
            count += 1
            idle = always_idle(n, wires)
            if idle:
                with_idle += 1
                if len(found) < 3:
                    found.append((n, wires, idle))
        print(f'm = {m}: {count:,} networks survive any two cuts, {with_idle:,} have a wire that carries no current intact and after every single cut; '
              f'{time.time() - t0:.0f} s', flush=True)
    for n, wires, idle in found:
        same = all(check_idle_by_node_equations(n, wires, e) for e in idle)
        print('   example:', wires, '| idle wires:', [wires[e] for e in idle], '| again by node equations:', same, flush=True)


def one_failure(M, NMAX):
    t0 = time.time()
    groups = collections.defaultdict(list)
    for m in range(4, M + 1):
        count = 0
        for n, wires, strong in networks(1, m, min(NMAX, m)):
            count += 1
            C = spanning_tree_conductance(n, wires)
            c0 = C(0)
            changed = tuple(sorted(C(1 << e) for e in range(m) if C(1 << e) != c0))
            groups[(c0, changed)].append((m, n, strong, tuple(wires)))
        print(f'm = {m}: {count:,} networks survive any single cut; {time.time() - t0:.0f} s', flush=True)
    mixed = [g for g in groups.values() if any(s for _, _, s, _ in g) and any(not s for _, _, s, _ in g)]
    across = [g for g in mixed if len({m for m, _, _, _ in g}) > 1]
    print(f'{len(groups):,} groups, {len(mixed)} hold a network that some two cuts stop and one that no two cuts stop, {len(across)} of them with networks of '
          f'different sizes; {time.time() - t0:.0f} s', flush=True)
    for g in mixed[:3]:
        weak = next(x for x in g if not x[2]); strong_ = next(x for x in g if x[2])
        print('   stopped by two cuts:', weak[0], 'wires', weak[3], '| never:', strong_[0], 'wires', strong_[3], flush=True)


if __name__ == '__main__':
    K, M = int(sys.argv[1]), int(sys.argv[2])
    NMAX = int(sys.argv[3]) if len(sys.argv) > 3 else M
    two_failures(M, NMAX) if K == 2 else one_failure(M, NMAX)
