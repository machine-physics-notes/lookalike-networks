"""Which networks of a family (MC, R) could have been an exception at all (EXCLUSIONS.md, section on Statement 6, "How much was settled before the search").

By Statement 3 a network with current in every wire in which no single cut reverses a current has no exception with any partner, and every series-parallel network is of
that kind.  For the family (MC, R), that is every core shape without twins with at most MC wires and every row of resistances from 1 to R on it, this program counts
  - the core shapes that are series-parallel and those that are not, and the rows of resistances on each kind;
  - on the core shapes that are not series-parallel, row by row: the rows with an idle wire, the rows in which some single cut strictly reverses the current in another wire,
    and the rows in which no single cut does.
Only the rows of the middle kind are left by Statement 3 (some of them were covered in other ways, see EXCLUSIONS.md).  Currents come from the node equations in exact
fractions, by a routine of its own that is close to the one in net.py; its conductance of the uncut network is held against net.py on every 25th row of the core shapes
that are not series-parallel, its currents and its results after a cut are not.  The rows on series-parallel core shapes are not solved one by one: they are counted as R^m for each shape (see the controls).

Controls: the bridge with all resistances 1 has an idle wire; the network with 9 wires of EXCLUSIONS.md, taken as a core with 7 wires, has a cut that reverses a current; and
on the series-parallel core shapes every 40th row is solved as well and must show no idle wire and no reversal.

usage: python settled_before.py MC R [OUTPUT]
The last line says whether the controls held.  Written by Claude Fable 5.2 (made by Anthropic), 26 December 2026.  After the second round of referees only this opening
comment was changed, and once more after the third.
"""
import os
import sys
import time
from fractions import Fraction
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import net                                  # noqa: E402
import certificates as cert                 # noqa: E402
from exact import is_series_parallel        # noqa: E402
from twins import ways                      # noqa: E402

NINE = ([(0, 2), (2, 1), (0, 3), (0, 3), (0, 3), (3, 1), (2, 3)], 4, (3, 1, 1, 1, 1, 1, 1))
BRIDGE = ([(0, 2), (0, 3), (2, 1), (3, 1), (2, 3)], 4)


def drops(edges, n, g, cut=None):
    """Conductance between point 0 and point 1 and, for every wire, the potential at its first end minus the potential at its second end (point 0 at 1, point 1 at 0).
    Wires in a part that the cut leaves without a connection to both terminals get 0."""
    at = [[] for _ in range(n)]
    for k, (u, v) in enumerate(edges):
        if k != cut:
            at[u].append((v, g[k]))
            at[v].append((u, g[k]))
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v, _ in at[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    if 1 not in seen:
        return Fraction(0), [Fraction(0)] * len(edges)
    unknown = sorted(seen - {0, 1})
    place = {u: x for x, u in enumerate(unknown)}
    size = len(unknown)
    a = [[Fraction(0)] * (size + 1) for _ in range(size)]
    for u in unknown:
        x = place[u]
        for v, c in at[u]:
            a[x][x] += c
            if v == 0:
                a[x][size] += c
            elif v != 1:
                a[x][place[v]] -= c
    for col in range(size):
        piv = next(r for r in range(col, size) if a[r][col] != 0)
        a[col], a[piv] = a[piv], a[col]
        p = a[col][col]
        for r in range(col + 1, size):
            if a[r][col] != 0:
                f = a[r][col] / p
                for c2 in range(col, size + 1):
                    a[r][c2] -= f * a[col][c2]
    pot = {0: Fraction(1), 1: Fraction(0)}
    for x in reversed(range(size)):
        s = a[x][size] - sum(a[x][y] * pot[unknown[y]] for y in range(x + 1, size))
        pot[unknown[x]] = s / a[x][x]
    C = sum(c * (1 - pot[v]) for v, c in at[0])
    return C, [pot[u] - pot[v] if k != cut and u in pot and v in pot else Fraction(0) for k, (u, v) in enumerate(edges)]


def kind_of(edges, n, res):
    """'idle', 'reversal' or 'calm' for one row of resistances."""
    g = [Fraction(1, r) for r in res]
    _, v = drops(edges, n, g)
    if any(x == 0 for x in v):
        return 'idle'
    for i in range(len(edges)):
        _, w = drops(edges, n, g, i)
        if any(w[j] * v[j] < 0 for j in range(len(edges)) if j != i):
            return 'reversal'
    return 'calm'


def main():
    MC, R = int(sys.argv[1]), int(sys.argv[2])
    out_name = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, f'settled_before_{MC}_{R}.txt')
    if os.environ.get('LAB_SHORT') != '1':
        cert.low_priority()
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)

    t0 = time.time()
    say(f'family ({MC}, {R}): core shapes without twins with at most {MC} wires, every row of resistances from 1 to {R}')
    ok_bridge = kind_of(BRIDGE[0], BRIDGE[1], [1] * 5) == 'idle'
    ok_nine = kind_of(NINE[0], NINE[1], NINE[2]) == 'reversal' and not is_series_parallel(NINE[0]) and not is_series_parallel(BRIDGE[0])
    say(f'control, the bridge with all resistances 1 has an idle wire: {ok_bridge} | control, the network with 9 wires as a core with 7 has a cut that reverses a current '
        f'and neither of the two is series-parallel: {ok_nine}')
    levels = cert.built_by_paths(MC)
    total = dict(sp_shapes=0, other_shapes=0, sp_rows=0, other_rows=0, idle=0, reversal=0, calm=0, held=0, held_equal=0, sp_sampled=0, sp_calm=0)
    for m in range(1, MC + 1):
        part = dict.fromkeys(total, 0)
        for edges, n in levels[m]:
            on = [frozenset(x for x, w in enumerate(ways(edges, n)) if k in w) for k in range(m)]
            if len(set(on)) < m:
                continue                                         # some two wires lie on the same ways: twins, no core shape
            sp = is_series_parallel(edges)
            part['sp_shapes' if sp else 'other_shapes'] += 1
            part['sp_rows' if sp else 'other_rows'] += R ** m
            for count, res in enumerate(product(range(1, R + 1), repeat=m)):
                if sp:
                    if count % 40 == 0:
                        part['sp_sampled'] += 1
                        part['sp_calm'] += kind_of(edges, n, res) == 'calm'
                    continue
                part[kind_of(edges, n, res)] += 1
                if count % 25 == 0:
                    g = [Fraction(1, r) for r in res]
                    part['held'] += 1
                    part['held_equal'] += drops(edges, n, g)[0] == net.conductance(edges, g)
        for key in total:
            total[key] += part[key]
        say(f'{m} core wires: series-parallel core shapes {part["sp_shapes"]} with {part["sp_rows"]} rows | other core shapes {part["other_shapes"]} with {part["other_rows"]} '
            f'rows: {part["idle"]} with an idle wire, {part["reversal"]} with a single cut that reverses a current, {part["calm"]} without one | {time.time() - t0:.0f} s')
    active = total['sp_rows'] + total['reversal'] + total['calm']
    say(f'together: rows {total["sp_rows"] + total["other_rows"]}, with an idle wire {total["idle"]}, with current in every wire {active} | on series-parallel core shapes '
        f'{total["sp_rows"]} | on other core shapes with current in every wire {total["reversal"] + total["calm"]}: with a single cut that reverses a current '
        f'{total["reversal"]}, without one {total["calm"]}')
    say(f'not settled before the search by Statement 3: {total["reversal"]} of {active} rows with current in every wire')
    say(f'solver held against net.py: {total["held_equal"]} of {total["held"]} rows equal | rows sampled on series-parallel core shapes: {total["sp_sampled"]}, '
        f'without an idle wire and without a reversal {total["sp_calm"]}')
    say(f'run time {time.time() - t0:.0f} s')
    good = (ok_bridge and ok_nine and total['held'] == total['held_equal'] and total['sp_sampled'] == total['sp_calm'] > 0
            and total['idle'] + total['reversal'] + total['calm'] == total['other_rows'] and (total['held'] > 0 or total['other_shapes'] == 0))
    say(f'CONTROLS HOLD: {good}')
    with open(out_name, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
