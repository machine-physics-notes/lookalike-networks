"""Exact check of the stopping pair for one failure that another maker's model, GPT-6 (by OpenAI), reported on 25 December 2026.

AI-generated (model: Claude Fable 5.2, by Anthropic), not checked by a person.  Fractions only.  Shares nothing with stopping_pairs.py (fractions from
spanning trees) and nothing with the reporter's program:
the conductance comes from the node equations, solved by plain elimination.

Definition used: two networks of unit resistors with two terminals, the same number of resistors, matched one to one.
Stopping pair for k = 1: equal conductance when nothing is removed and after every single matched removal; some two removals disconnect the
terminals of the first; no two removals disconnect those of the second.  Conventions: no resistor between the two terminals, no part attached
to the rest at a single point.

usage: python stopping_pair_check.py   (prints its lines and writes them to stopping_pair_check.txt one folder up)
"""
import datetime
import sys
from fractions import Fraction as Q
from itertools import combinations, permutations
from pathlib import Path

S, T, N = 0, 1, 8
# reported pair, resistors matched by position
REP_A = [(0, 2), (0, 3), (1, 4), (1, 5), (1, 6), (1, 7), (2, 4), (2, 5), (3, 6), (3, 7)]
REP_B = [(0, 2), (1, 2), (0, 3), (0, 4), (1, 5), (1, 6), (3, 7), (4, 7), (5, 7), (6, 7)]
# the first pair of this page, copied from stopping_pairs.py (function example) with S = 0 and T = 1
PAGE_A = [(0, 2), (2, 3), (0, 4), (4, 3), (3, 1), (0, 5), (5, 6), (0, 7), (7, 6), (6, 1)]
PAGE_B = [(0, 2), (2, 1), (0, 3), (3, 4), (0, 6), (6, 4), (4, 5), (5, 1), (4, 7), (7, 1)]


def neighbours(edges):
    nb = {p: [] for p in range(N)}
    for a, b in edges:
        nb[a].append(b)
        nb[b].append(a)
    return nb


def reach(nb, start, banned=()):
    seen, todo = {start}, [start]
    while todo:
        p = todo.pop()
        for q in nb[p]:
            if q not in seen and q not in banned:
                seen.add(q)
                todo.append(q)
    return seen


def conductance(edges):
    """Current that leaves S with one volt across the terminals; 0 when they are not connected."""
    nb = neighbours(edges)
    part = reach(nb, S)
    if T not in part:
        return Q(0)
    inner = sorted(part - {S, T})
    place = {p: i for i, p in enumerate(inner)}
    m = len(inner)
    rows = [[Q(0)] * (m + 1) for _ in range(m)]
    for p in inner:
        i = place[p]
        for q in nb[p]:
            rows[i][i] += 1
            if q == S:
                rows[i][m] += 1
            elif q != T:
                rows[i][place[q]] -= 1
    for c in range(m):
        pivot = next(r for r in range(c, m) if rows[r][c] != 0)
        rows[c], rows[pivot] = rows[pivot], rows[c]
        rows[c] = [x / rows[c][c] for x in rows[c]]
        for r in range(m):
            if r != c and rows[r][c] != 0:
                f = rows[r][c]
                rows[r] = [x - f * y for x, y in zip(rows[r], rows[c])]
    volt = {S: Q(1), T: Q(0)}
    for p in inner:
        volt[p] = rows[place[p]][m]
    return sum(volt[S] - volt[q] for q in nb[S])


def without(edges, drop):
    return [e for i, e in enumerate(edges) if i not in drop]


def conventions(edges):
    """No resistor between the terminals; every point in use; with a make-believe terminal wire added, no single point whose removal splits the rest."""
    direct = any({a, b} == {S, T} for a, b in edges)
    nb = neighbours(edges + [(S, T)])
    used = all(nb[p] for p in range(N))
    split = []
    for p in range(N):
        rest = [q for q in range(N) if q != p]
        if reach(nb, rest[0], banned=(p,)) != set(rest):
            split.append(p)
    least = min(len(neighbours(edges)[p]) for p in range(N))
    return {'wire between the terminals': direct, 'every point used': used, 'points that hold a hanging part': split, 'fewest wires at a point': least}


def same_network(e1, e2, swap):
    """Is e1 equal to e2 after renaming the six inner points (and exchanging the terminals when swap is set)?"""
    target = sorted(tuple(sorted(e)) for e in e2)
    ends = {S: T, T: S} if swap else {S: S, T: T}
    for perm in permutations(range(2, N)):
        name = dict(ends)
        name.update({i + 2: perm[i] for i in range(N - 2)})
        if sorted(tuple(sorted((name[a], name[b]))) for a, b in e1) == target:
            return True
    return False


def main():
    out = []
    say = out.append
    say(f'Check of the reported stopping pair, run {datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}, Python {sys.version.split()[0]}')
    say(f'reported first network : {REP_A}')
    say(f'reported second network: {REP_B}')
    ok = True
    c1, c2 = conductance(REP_A), conductance(REP_B)
    say(f'nothing removed: {c1} and {c2} | equal: {c1 == c2}')
    ok &= c1 == c2 and c1 > 0
    singles = [(conductance(without(REP_A, {i})), conductance(without(REP_B, {i}))) for i in range(len(REP_A))]
    say('one matched removal, first | second: ' + ', '.join(f'{a} | {b}' for a, b in singles))
    agree = all(a == b for a, b in singles)
    tally = {}
    for a, _ in singles:
        tally[str(a)] = tally.get(str(a), 0) + 1
    say(f'all ten single removals agree: {agree} | values in the first network: {tally}')
    ok &= agree
    stop_a = [pair for pair in combinations(range(len(REP_A)), 2) if conductance(without(REP_A, set(pair))) == 0]
    stop_b = [pair for pair in combinations(range(len(REP_B)), 2) if conductance(without(REP_B, set(pair))) == 0]
    say(f'pairs of removals that disconnect the first : {[[REP_A[i] for i in pair] for pair in stop_a]}')
    say(f'pairs of removals that disconnect the second: {[[REP_B[i] for i in pair] for pair in stop_b]} (of {len(list(combinations(range(len(REP_B)), 2)))} pairs)')
    ok &= bool(stop_a) and not stop_b
    doubles_equal = sum(conductance(without(REP_A, set(pair))) == conductance(without(REP_B, set(pair))) for pair in combinations(range(len(REP_A)), 2))
    say(f'for information, matched double removals with equal conductance: {doubles_equal} of 45 (not required for one cut)')
    for name, net in (('first', REP_A), ('second', REP_B)):
        conv = conventions(net)
        say(f'conventions, {name}: {conv}')
        ok &= (not conv['wire between the terminals']) and conv['every point used'] and not conv['points that hold a hanging part'] and conv['fewest wires at a point'] >= 2
    say(f'IS A STOPPING PAIR FOR ONE CUT UNDER THE STATED CONVENTIONS: {ok}')
    for swap in (False, True):
        a, b = same_network(REP_A, PAGE_A, swap), same_network(REP_B, PAGE_B, swap)
        say(f'same two networks as the first pair of this page, terminals {"exchanged" if swap else "as they are"}: first {a}, second {b}')
    # The two lists of this page's pair are not written in matched order (stopping_pairs.py searches for the match), so compare the values as sorted lists:
    # for one cut a one-to-one match of the wires exists exactly when the two lists of single-removal conductances agree.
    page_1 = sorted(conductance(without(PAGE_A, {i})) for i in range(10))
    page_2 = sorted(conductance(without(PAGE_B, {i})) for i in range(10))
    page_stop = [pair for pair in combinations(range(10), 2) if conductance(without(PAGE_A, set(pair))) == 0]
    page_stop2 = [pair for pair in combinations(range(10), 2) if conductance(without(PAGE_B, set(pair))) == 0]
    say(f'the first pair of this page, by this program: nothing removed {conductance(PAGE_A)} and {conductance(PAGE_B)}; single removals as sorted lists agree: {page_1 == page_2} '
        f'({", ".join(str(x) for x in page_1)}); pairs that disconnect the first: {[[PAGE_A[i] for i in pair] for pair in page_stop]}, the second: {page_stop2}')
    text = '\n'.join(out) + '\n'
    (Path(__file__).resolve().parent.parent / 'stopping_pair_check.txt').write_text(text, encoding='utf-8', newline='\n')
    print(text, end='')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
