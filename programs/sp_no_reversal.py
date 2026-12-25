"""Does a series-parallel network of equal wires ever see a current turn round when wires are cut?

Statement 3 of EXCLUSIONS.md (proof by GPT-6, by OpenAI, in Codex, an AI model; this program by Claude Fable 5.2, by Anthropic, also
an AI model) needs: in a series-parallel network every wire carries current, and cutting one wire never reverses the current in
another (it may stop it).  The text shows this for any number of cuts.

Part 1, complete: EVERY series-parallel network with up to 8 wires, built from its tree (parts in a row in every order, parts side by
side in one order), with every set of cuts.
Part 2, a sample: 60 random series-parallel networks for each number of wires from 9 to 14, with every set of cuts for 9 wires and all
single cuts, all pairs and 200 random larger sets for 10 to 14.

Nothing is taken from the proof: trees are turned into plain networks and every current comes from the node equations in exact
fractions (exact.py).  Controls: an unbalanced bridge goes through the same counting lines as everything else and must come out with
reversed currents, after the same single cuts that exact.py reports by its own lines; and the solver must give the currents that can
be seen by eye in a small network after a cut.

usage: python sp_no_reversal.py      (a minute or two; exit 0 only if everything holds; output kept in sp_no_reversal.txt)
"""
import datetime
import functools
import random
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from exact import solve, reversals, is_series_parallel  # noqa: E402


def random_tree(rng, n, kind=None):
    """Tree with n leaves: ['L'] or [kind, children]; kinds alternate, every inner node has at least two children."""
    if n == 1:
        return ['L']
    kind = kind or rng.choice('SP')
    k = rng.randint(2, min(n, 4))
    cuts = sorted(rng.sample(range(1, n), k - 1))
    sizes = [b - a for a, b in zip([0] + cuts, cuts + [n])]
    other = 'P' if kind == 'S' else 'S'
    return [kind, [random_tree(rng, s, other) for s in sizes]]


@functools.lru_cache(maxsize=None)
def all_trees(n, kind):
    """Every tree with n leaves (n at least 2) whose top node is of the given kind: 'S', parts in a row, taken in every order, or 'P',
    parts side by side, where the order does not matter and each choice is taken once.  A part is one wire or a node of the other kind."""
    other = 'P' if kind == 'S' else 'S'

    def parts(size):
        return (('L',),) if size == 1 else all_trees(size, other)

    out = []
    if kind == 'S':
        def rows(left, chosen):
            if left == 0:
                if len(chosen) >= 2:
                    out.append(('S', tuple(chosen)))
                return
            for size in range(1, left + 1):
                for t in parts(size):
                    rows(left - size, chosen + [t])
        rows(n, [])
    else:
        options = [(size, t) for size in range(1, n) for t in parts(size)]

        def bags(left, start, chosen):
            if left == 0:
                out.append(('P', tuple(chosen)))
                return
            for k in range(start, len(options)):
                if options[k][0] <= left:
                    bags(left - options[k][0], k, chosen + [options[k][1]])
        bags(n, 0, [])
    return tuple(out)


def build(node, s, t, edges, fresh):
    if node[0] == 'L':
        edges.append((s, t))
    elif node[0] == 'P':
        for c in node[1]:
            build(c, s, t, edges, fresh)
    else:
        pts = [s] + [next(fresh) for _ in node[1][1:]] + [t]
        for c, a, b in zip(node[1], pts, pts[1:]):
            build(c, a, b, edges, fresh)


def new_counts():
    return {'networks': 0, 'idle': 0, 'cut_sets': 0, 'wires_looked_at': 0, 'stopped': 0, 'reversed': 0, 'single_cut_reversed': [], 'not_sp_by_reduction': 0}


def watch(edges, sets, total):
    """Cuts every set of wires in `sets` and counts what becomes of the currents in the wires that are left.  Everything the program
    says about currents after cuts, for the networks under test and for the control alike, is counted by these lines."""
    n = len(edges)
    total['networks'] += 1
    total['not_sp_by_reduction'] += not is_series_parallel(edges)
    _, v = solve(edges)
    total['idle'] += sum(x == 0 for x in v)
    for s in sets:
        _, w = solve(edges, frozenset(s))
        total['cut_sets'] += 1
        for j in range(n):
            if w[j] is None or v[j] == 0:
                continue
            total['wires_looked_at'] += 1
            sign = w[j] * v[j]
            total['stopped'] += sign == 0
            total['reversed'] += sign < 0
            if sign < 0 and len(s) == 1:
                total['single_cut_reversed'].append((s[0], j))


def every_set(n):
    return [s for r in range(1, n) for s in combinations(range(n), r)]


def main():
    rng = random.Random(20261225)
    out = []

    def say(line):
        out.append(line)
        print(line, flush=True)
    say(f'Currents in series-parallel networks under cuts, run {datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}, '
        f'Python {sys.version.split()[0]}, seed 20261225')

    complete = new_counts()
    drawings = []
    for n in range(1, 9):
        trees = (('L',),) if n == 1 else all_trees(n, 'S') + all_trees(n, 'P')
        drawings.append(len(trees))
        for tree in trees:
            edges = []
            build(tree, 0, 1, edges, iter(range(2, 10**6)))
            assert len(edges) == n
            watch(edges, every_set(n), complete)
    say(f'part 1, every series-parallel network with 1 to 8 wires: {complete["networks"]} (by number of wires: {", ".join(map(str, drawings))}) | '
        f'recognised as series-parallel by reduction: {complete["networks"] - complete["not_sp_by_reduction"]} | wires without current in the uncut network: {complete["idle"]}')
    say(f'        every set of cuts: {complete["cut_sets"]} | wires looked at after a cut: {complete["wires_looked_at"]} | current stopped: {complete["stopped"]} | '
        f'current reversed: {complete["reversed"]} (after a single cut: {len(complete["single_cut_reversed"])})')

    sample = new_counts()
    for n in range(9, 15):
        for _ in range(60):
            edges = []
            build(random_tree(rng, n), 0, 1, edges, iter(range(2, 10**6)))
            if n == 9:
                sets = every_set(n)
            else:
                sets = [s for r in (1, 2) for s in combinations(range(n), r)]
                sets += [tuple(sorted(rng.sample(range(n), rng.randint(3, n - 1)))) for _ in range(200)]
            watch(edges, sets, sample)
    say(f'part 2, random series-parallel networks with 9 to 14 wires, 60 for each number: {sample["networks"]} | '
        f'recognised as series-parallel by reduction: {sample["networks"] - sample["not_sp_by_reduction"]} | wires without current in the uncut network: {sample["idle"]}')
    say(f'        sets of cuts tried: {sample["cut_sets"]} | wires looked at after a cut: {sample["wires_looked_at"]} | current stopped: {sample["stopped"]} | '
        f'current reversed: {sample["reversed"]} (after a single cut: {len(sample["single_cut_reversed"])})')

    bridge = [(0, 2), (2, 4), (4, 1), (0, 5), (5, 3), (3, 1), (2, 3)]
    control = new_counts()
    watch(bridge, every_set(len(bridge)), control)
    idle, strict, _ = reversals(bridge)
    same_cuts = sorted(control['single_cut_reversed']) == sorted(strict)
    say(f'control 1, an unbalanced bridge of 7 wires through the same counting (not series-parallel: {control["not_sp_by_reduction"] == 1}): wires without current {control["idle"]} | '
        f'sets of cuts {control["cut_sets"]} | wires looked at {control["wires_looked_at"]} | current stopped: {control["stopped"]} | current reversed: {control["reversed"]} | '
        f'single cuts that reverse a current {sorted(control["single_cut_reversed"])}, the same as exact.py reports by its own lines: {same_cuts}')
    square = [(0, 2), (2, 1), (0, 3), (3, 1)]                       # two paths of two wires side by side; cut the first wire
    by_eye = [None, Fraction(0), Fraction(1, 2), Fraction(1, 2)]
    got = solve(square, frozenset([0]))
    say(f'control 2, two paths of two wires, the first wire cut: conductance {got[0]}, drops {[None if x is None else str(x) for x in got[1]]} | as seen by eye (1/2; cut, 0, 1/2, 1/2): '
        f'{got == (Fraction(1, 2), by_eye)}')
    ok = (complete['idle'] == 0 and complete['reversed'] == 0 and complete['not_sp_by_reduction'] == 0 and complete['networks'] == sum(drawings) > 3000
          and sample['idle'] == 0 and sample['reversed'] == 0 and sample['not_sp_by_reduction'] == 0 and sample['networks'] == 360
          and control['reversed'] > 0 and len(strict) > 0 and same_cuts and control['not_sp_by_reduction'] == 1 and control['idle'] == 0
          and got == (Fraction(1, 2), by_eye))
    say(f'ALL CHECKS HOLD: {ok}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
