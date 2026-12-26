"""What Statement 3 leaves in a family (MC, R), counted in three more ways (EXCLUSIONS.md, section on Statement 6, "How much was settled before the search").

settled_before.py counts, in exact fractions, the rows of a family in which some single cut strictly reverses the current in another wire: the rows that Statement 3 does
not settle.  This program counts them again in floating point, every row, those on series-parallel core shapes included, and adds counts that referees made or asked for:
  - how many of those rows have at most 11 wires in all (the search of pairs_by_paths.py covered them), and how many have all resistances equal and more than 11 wires in
    all (the test of Statement 4 with its remark on rows of wires settles them);
  - how many different networks they are: rows up to redrawing, named as in same_ways.py by the canonical form of the ways and the smallest row of resistances over the
    renumberings that give that form.
The last line asks for this: no network has a row with a reversing cut and a row without one; no row on a series-parallel core shape has an idle wire or a reversing cut;
the idle rows, the rows with current in every wire and the rows with a reversing cut are those of the stored output of settled_before.py, and the number of different
networks is that of the stored output of same_ways.py.  The stored outputs are looked for beside the program and one folder up; the line before the last says how many
were found.  What the last line does not test: the counts of rows with at most 11 wires in all, of rows with all resistances equal and of networks with a reversing cut.
And part of the agreement with the stored outputs is automatic, because this program takes the list of shapes and the test for series-parallel shapes from the same
modules as settled_before.py and names networks with the routines of same_ways.py; what it works out anew is which rows are idle and which have a reversing cut.

Currents come from the node equations in floating point (numpy).  A value between 1e-11 and 1e-7 in size counts as unclear, and a row with an unclear value is solved
again in exact fractions with settled_before.kind_of; the output says how many rows that was.

usage: python settled_look.py MC R [OUTPUT]
Written by Claude Fable 5.2 (made by Anthropic) on 26 December 2026, after the second round of referees for Statement 6.  A referee of the third round
read it; what it found is said in EXCLUSIONS.md.  After that round only this opening comment was changed.
"""
import os
import re
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import certificates as cert                 # noqa: E402
import same_ways as sw                      # noqa: E402
import settled_before as sb                 # noqa: E402
from exact import is_series_parallel        # noqa: E402

LO, HI = 1e-11, 1e-7


def drops_all(edges, n, g, cut=None):
    """For every row of conductances g (m, N): the drop of potential along every wire, terminal 0 at 1 and terminal 1 at 0, with the wire `cut` taken out."""
    N = g.shape[1]
    k = n - 2
    pot = np.zeros((N, n))
    pot[:, 0] = 1.0
    if k:
        A = np.zeros((N, k, k))
        rhs = np.zeros((N, k))
        for e, (u, v) in enumerate(edges):
            if e == cut:
                continue
            for x, y in ((u, v), (v, u)):
                if x >= 2:
                    A[:, x - 2, x - 2] += g[e]
                    if y >= 2:
                        A[:, x - 2, y - 2] -= g[e]
                    elif y == 0:
                        rhs[:, x - 2] += g[e]
        pot[:, 2:] = np.linalg.solve(A, rhs[:, :, None])[:, :, 0]
    out = np.stack([pot[:, u] - pot[:, v] for u, v in edges])
    if cut is not None:
        out[cut] = 0.0
    return out


def kinds(edges, n, cols):
    """0 idle, 1 reversal, 2 calm for every row of resistances, and how many rows had to be solved again exactly."""
    m = len(edges)
    N = len(cols[0])
    g = 1.0 / np.stack(cols).astype(float)
    v = drops_all(edges, n, g)
    unclear = ((np.abs(v) > LO) & (np.abs(v) < HI)).any(axis=0)
    idle = (np.abs(v) <= LO).any(axis=0)
    rev = np.zeros(N, dtype=bool)
    for i in range(m):
        w = drops_all(edges, n, g, i)
        unclear |= ((np.abs(w) > LO) & (np.abs(w) < HI)).any(axis=0)
        hit = (w * v < 0) & (np.abs(w) >= HI) & (np.abs(v) >= HI)
        hit[i] = False
        rev |= hit.any(axis=0)
    kind = np.where(idle, 0, np.where(rev, 1, 2))
    again = np.nonzero(unclear)[0]
    for r in again:
        res = [int(cols[e][r]) for e in range(m)]
        kind[r] = {'idle': 0, 'reversal': 1, 'calm': 2}[sb.kind_of(edges, n, res)]
    return kind, len(again)


def main():
    MC, R = int(sys.argv[1]), int(sys.argv[2])
    out_name = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, f'settled_look_{MC}_{R}.txt')
    if os.environ.get('LAB_SHORT') != '1':
        cert.low_priority()
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)

    t0 = time.time()
    say(f'family ({MC}, {R}): the rows with a single cut that reverses a current, in floating point, with an exact second look at unclear rows')
    levels = cert.built_by_paths(MC)
    base = R + 1
    BIG = base ** MC
    forms = {}
    keys = {0: [], 1: [], 2: []}          # the names of the rows as networks, by kind
    per_m = []
    again_all = small = equal_big = equal_big_live = sp_not_calm = 0
    for m in range(1, MC + 1):
        perms, tab = sw.perm_table(m)
        cols = sw.columns(m, R)
        total_wires = np.sum(np.stack(cols), axis=0)
        all_equal = np.all(np.stack(cols) == cols[0], axis=0)
        count = dict(sp_shapes=0, other_shapes=0, sp_rows=0, idle=0, rev=0, calm=0)
        for edges, n in levels[m]:
            masks = sw.ways(edges, n)
            if sw.twins_by_cuts(edges, n):
                continue                                        # twins: no core shape
            key, hits = sw.form([masks], tab)
            fid = forms.setdefault((m,) + key, len(forms))
            code = None
            for h in hits:
                p = perms[h]
                x = sum(cols[e] * base ** p[e] for e in range(m))
                code = x if code is None else np.minimum(code, x)
            netkey = fid * BIG + code
            kind, again = kinds(edges, n, cols)
            again_all += again
            if is_series_parallel(edges):
                count['sp_shapes'] += 1
                count['sp_rows'] += len(kind)
                sp_not_calm += int((kind != 2).sum())
            else:
                count['other_shapes'] += 1
                count['idle'] += int((kind == 0).sum())
                count['rev'] += int((kind == 1).sum())
                count['calm'] += int((kind == 2).sum())
                small += int(((kind == 1) & (total_wires <= 11)).sum())
                big = (kind == 1) & all_equal & (total_wires > 11)
                equal_big += int(big.sum())
                equal_big_live += int(big.sum()) if kind[0] != 0 else 0          # row 0 is the row of all resistances 1
            for q in (0, 1, 2):
                keys[q].append(netkey[kind == q])
        per_m.append(count)
        say(f'{m} core wires: series-parallel core shapes {count["sp_shapes"]} with {count["sp_rows"]} rows | other core shapes {count["other_shapes"]}: {count["idle"]} rows with an '
            f'idle wire, {count["rev"]} with a single cut that reverses a current, {count["calm"]} without one | {time.time() - t0:.0f} s')
    k0, k1, k2 = (np.unique(np.concatenate(keys[q])) for q in (0, 1, 2))
    rows_rev = sum(c['rev'] for c in per_m)
    rows_calm = sum(c['calm'] for c in per_m) + sum(c['sp_rows'] for c in per_m)
    rows_idle = sum(c['idle'] for c in per_m)
    mixed = len(np.intersect1d(k1, k2)) + len(np.intersect1d(k0, k1)) + len(np.intersect1d(k0, k2))
    b = len(np.union1d(k1, k2))
    say(f'together: rows with current in every wire {rows_rev + rows_calm}, with an idle wire {rows_idle} | with a single cut that reverses a current {rows_rev}')
    say(f'of the rows with a reversing cut: at most 11 wires in all {small} | all resistances equal and more than 11 wires in all {equal_big} '
        f'(on core shapes with current in every wire when all resistances are 1: {equal_big_live})')
    say(f'different networks (rows up to redrawing): {b} with current in every wire, {len(k1)} of them with a reversing cut, {len(k2)} without')
    say(f'networks with rows of two kinds: {mixed} | rows on series-parallel core shapes that are not calm: {sp_not_calm} | rows solved again exactly: {again_all}')
    good = mixed == 0 and sp_not_calm == 0
    held = 0
    for name, pat, mine in (
            (f'settled_before_{MC}_{R}.txt', r'together: rows \d+, with an idle wire (\d+), with current in every wire (\d+) \| .*with a single cut that reverses a current (\d+), without one',
             (rows_idle, rows_rev + rows_calm, rows_rev)),
            (f'same_ways_{MC}_{R}.txt', r'b  different networks among them: (\d+)', (b,))):
        for folder in (HERE, os.path.dirname(HERE)):
            path = os.path.join(folder, name)
            if os.path.exists(path):
                with open(path, encoding='utf-8') as f:
                    stored = tuple(int(x) for x in re.search(pat, f.read()).groups())
                held += 1
                good = good and stored == mine
                say(f'stored {name}: {stored} | here {mine} | equal {stored == mine}')
                break
        else:
            say(f'no stored {name} found to hold against')
    say(f'stored outputs found and held against: {held} | run time {time.time() - t0:.0f} s')
    say(f'AGREES WITH ITSELF AND WITH THE STORED OUTPUTS FOUND: {good}')
    with open(out_name, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
