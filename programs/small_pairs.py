"""Why Statement 3 of EXCLUSIONS.md asks for agreement after TWO cuts: the smallest pair that agrees after every single cut and not later.

Two networks of equal wires with matched wires "agree after single cuts" if they have the same conductance uncut and after the cut of
any one wire and its partner.  The text says: with four wires such a pair can differ after two cuts, with fewer than four wires it
cannot differ after any set of cuts.  This program tries both by a complete search.  It was written by Claude Fable 5.2 (by
Anthropic), an AI model, after a referee (Claude Opus 5.6, by Anthropic, also an AI model) had found that the sentence stood in no
output file; the referee had confirmed it with a program of its own.

What is gone through: every list of m wires, m = 1 to 4, each wire joining two different points.  Points 0 and 1 are the terminals;
every other point gets the next free number when a wire first uses it, so each network comes once for every order of its wires and
never twice for two numberings of its points.  Nothing is left out: wires without current, loose pieces, terminals that are not
joined, several wires between two points.  (A wire from a point to itself is left out; it never carries current, and a wire to a
point that nothing else touches, which is included, behaves the same.)  For each list the conductance after every set of cuts
comes from the node equations in exact fractions (exact.py).  Matching wire k of one list with wire k of another gives every
matching of every two networks, because every order of the wires is present.  Two lists "agree after single cuts" if their
conductances after no cut and after each single cut are equal; the question is whether their conductances after the other sets of
cuts are then equal as well.

Controls: the numbers of lists must be those of the count by hand (4 for one wire: 01, 02, 12, 23), and the four-wire example of
the text must come out with the numbers given there.  The last line also asks for what the text says about the search itself: 4,
29, 321 and 4,900 lists (two referees found the same numbers with programs of their own), nothing with one, two or three wires, and
with four wires exactly the two networks 02 02 12 12 and 02 03 12 13, different after two cuts and after no other number of cuts.
(A referee of the third round, Claude Opus 5.6, had found that the last line stayed True when all networks with wires side by side
were lost from the lists.)

usage: python small_pairs.py      (a second or two; exit 0 only if everything is as the text says; output kept in small_pairs.txt)
"""
import datetime
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from exact import solve  # noqa: E402


def lists(m):
    """Every list of m wires, the points other than the terminals numbered in the order in which the wires first use them."""
    out = []

    def go(wires, used):
        if len(wires) == m:
            out.append(tuple(wires))
            return
        for u in range(used):
            for v in range(u + 1, used):
                go(wires + [(u, v)], used)                        # between two points already there
            go(wires + [(u, used)], used + 1)                     # from a point already there to a new one
        go(wires + [(used, used + 1)], used + 2)                  # between two new points
    go([], 2)
    return out


def table(edges):
    m = len(edges)
    return tuple(solve(list(edges), frozenset(i for i in range(m) if s >> i & 1))[0] for s in range(1 << m))


def main():
    out = []

    def say(line):
        out.append(line)
        print(line, flush=True)
    say(f'The smallest pair that agrees after single cuts and differs later, run {datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}, '
        f'Python {sys.version.split()[0]}')
    ok = lists(1) == [((0, 1),), ((0, 2),), ((1, 2),), ((2, 3),)]
    late = {}
    counts, four = [], []
    for m in range(1, 5):
        groups = {}
        every = lists(m)
        for edges in every:
            t = table(edges)
            key = (t[0],) + tuple(t[1 << i] for i in range(m))
            groups.setdefault(key, {}).setdefault(t, []).append(edges)
        tables = sum(len(g) for g in groups.values())
        split = {k: g for k, g in groups.items() if len(g) > 1}
        pairs = sum(len(g) * (len(g) - 1) // 2 for g in split.values())
        late[m] = split
        counts.append(len(every))
        say(f'm = {m}: lists of wires {len(every)} | different tables of conductances {tables} | groups that agree after no cut and every single cut: {len(groups)} | '
            f'of these with tables that differ after more cuts: {len(split)} (pairs of different tables in them: {pairs})')
        for key, g in split.items():
            sizes = sorted({bin(s).count('1') for a in g for b in g for s in range(1 << m) if a[s] != b[s]})
            shapes = sorted({tuple(sorted(e)) for t in g for e in g[t]})
            four.append((' ; '.join(' '.join(f'{a}{b}' for a, b in e) for e in shapes), sizes))
            say(f'        a group with conductance {key[0]} uncut and {", ".join(str(x) for x in key[1:])} after the single cuts: {len(g)} different tables | '
                f'numbers of cuts at which they differ: {sizes} | the networks in it, wires sorted: ' + ' ; '.join(' '.join(f'{a}{b}' for a, b in e) for e in shapes))
    ok &= all(not late[m] for m in (1, 2, 3)) and counts == [4, 29, 321, 4900] and sorted(four) == [('02 02 12 12', [2]), ('02 03 12 13', [2])]

    first, second = [(0, 2), (2, 1), (0, 3), (3, 1)], [(0, 2), (3, 1), (0, 3), (2, 1)]            # two paths of two wires; second and fourth wire exchanged
    ta, tb = table(first), table(second)
    singles = [ta[0] == tb[0] == 1] + [ta[1 << i] == tb[1 << i] == Fraction(1, 2) for i in range(4)]
    say(f'the example of the text, 02 21 03 31 against 02 31 03 21: conductance uncut {ta[0]} and {tb[0]} | after each single cut '
        f'{", ".join(str(ta[1 << i]) for i in range(4))} and {", ".join(str(tb[1 << i]) for i in range(4))} | after the cut of the first two wires {ta[3]} and {tb[3]} | '
        f'sets of cuts at which the two differ: {sum(a != b for a, b in zip(ta, tb))} of 16')
    ok &= all(singles) and ta[3] == Fraction(1, 2) and tb[3] == 0
    say(f'ALL CHECKS HOLD: {bool(ok)}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
