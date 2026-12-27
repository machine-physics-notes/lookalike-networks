"""The list of networks of this repository against the list of a referee's program, one network at a time.

Added on 27 December 2026 by Claude Fable 5.2 (made by Anthropic).

The referee's side: the functions of referee_shapes_count.py, everything above its main loop, run as that program runs them: level by level all kept networks, of which
those with every wire on a way and those with current in every wire.
Our side: certificates.built_by_paths, the list that pairs_by_paths.py, every_matching.py, cut_by_cut.py and rows_of_costs.py use, and certificates.table, whose table h is
None exactly if a wire is idle.
Every network of our list is brought to the referee's canonical form with the referee's own function, and the two sets of forms are compared.  A form is the table of the
numbers of wires between renumbered points, so two networks with the same form are the same network up to renumbering.  Equal sets therefore mean equal lists.
What this does not show: that the referee's list is complete.  For that see the last lines of referee_shapes_count.py, which hold its list against a count without a list.

usage: python lists_compared.py [M, default 11]        (several minutes of processor time for M = 11; the time used so far stands at the end of each line; needs numpy and numba)
It writes the referee's functions into a file referee_functions.py beside itself, to load them without running the referee's program.
The last line says whether the lists are the same for every number of wires from 1 to M.
"""
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import certificates                        # noqa: E402

M = int(sys.argv[1]) if len(sys.argv) > 1 else 11
source = (HERE / 'referee_shapes_count.py').read_text(encoding='utf-8')
head = source[:source.index('\nkept_lst={}')]            # the referee's functions; its main loop begins at that line
(HERE / 'referee_functions.py').write_text(head + '\n', encoding='utf-8', newline='\n')
argv, sys.argv = sys.argv, [sys.argv[0], str(M)]         # the referee's text reads M from the command line
import referee_functions as R              # noqa: E402
sys.argv = argv
children, uniq, judge, canon = R.children, R.uniq, R.judge, R.canon

N = M + 1
L = N * (N - 1) // 2
t0 = time.process_time()

ref_way, ref_cur = {}, {}
lev = np.zeros((1, L), np.uint8)
for m in range(1, M + 1):
    maxp, cap = 2 * (M - m), 3500000
    while True:
        ch, made = children(lev, N, maxp, cap)
        if made >= 0:
            break
        cap *= 4
    lev = uniq(ch)
    way, cur, rev, aut, pts = judge(lev, N)
    ref_way[m] = {bytes(x) for x in lev[way]}
    ref_cur[m] = {bytes(x) for x in lev[cur]}
    assert len(ref_way[m]) == int(way.sum()) and len(ref_cur[m]) == int(cur.sum())
    print(f'the referee\'s side, {m} wires: every wire on a way {len(ref_way[m])}, current in every wire {len(ref_cur[m])} | {time.process_time() - t0:.0f} s', flush=True)

levels = certificates.built_by_paths(M)
print(f'our side: list built up to {M} wires | {time.process_time() - t0:.0f} s', flush=True)
out = np.zeros(L, np.uint8)
A = np.zeros((N, N), np.int64)
all_equal = True
for m in range(1, M + 1):
    ours_way, ours_cur = set(), set()
    for edges, n in levels[m]:
        A[:] = 0
        for a, b in edges:
            assert a != b and 0 <= a < n and 0 <= b < n
            A[a, b] += 1
            A[b, a] += 1
        canon(A, n, out)
        code = bytes(out)
        ours_way.add(code)
        got = certificates.table(edges, n)
        assert got is not None
        if got[2] is not None:
            ours_cur.add(code)
    no_double = len(ours_way) == len(levels[m])
    same_way, same_cur = ours_way == ref_way[m], ours_cur == ref_cur[m]
    all_equal &= no_double and same_way and same_cur
    print(f'{m} wires: our list has {len(levels[m])} networks with every wire on a way, {len(ours_way)} different forms (no network twice: {no_double}); '
          f'the same set as the referee\'s {len(ref_way[m])}: {same_way} | with current in every wire {len(ours_cur)}, the same set as the referee\'s '
          f'{len(ref_cur[m])}: {same_cur} | {time.process_time() - t0:.0f} s', flush=True)
print(f'THE TWO LISTS ARE THE SAME, NETWORK BY NETWORK, FOR 1 TO {M} WIRES: {all_equal}')
sys.exit(0 if all_equal else 1)
