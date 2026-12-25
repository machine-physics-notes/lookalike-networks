# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""Two boxes with twelve resistors each that agree after any one or two of them are cut open, and differ five times after three.  (THEOREM.md for k = 2, with ordinary resistor values.)

    A - m  10 k     B - m  10        A - n  100 k     B - n  100        outer gate, balanced: 10 k : 10 = 100 k : 100
    m - x  1 k      n - x  10        m - y  100 k     n - y  1 k        inner gate, balanced:  1 k : 10 = 100 k : 1 k
    x - y  box 1: one resistor of 10 (three more of 10 hang at y in a triangle);  box 2: four of 10 in a square, two in a row on each side

usage: python two_boxes.py          a few seconds, plain Python
"""
import random
from fractions import Fraction as F
from itertools import combinations

FRAME = [('A', 'm', 10000), ('B', 'm', 10), ('A', 'n', 100000), ('B', 'n', 100), ('m', 'x', 1000), ('n', 'x', 10), ('m', 'y', 100000), ('n', 'y', 1000)]
BOX = {1: FRAME + [('x', 'y', 10), ('y', 'p', 10), ('p', 'q', 10), ('q', 'y', 10)], 2: FRAME + [('x', 'p', 10), ('p', 'y', 10), ('x', 'q', 10), ('q', 'y', 10)]}
MARKED = (1, 5, 8)                                                             # the two 10-ohm resistors of the gates and the first one of the middle


def reading(parts, cut=(), number=F):
    """Resistance between A and B, None if the box is open; the points in between are removed one after the other (star to mesh)."""
    g = {x: {} for x in 'ABmnxypq'}
    for i, (a, b, r) in enumerate(parts):
        if i not in cut:
            g[a][b] = g[b][a] = g[a].get(b, 0) + 1 / number(r)
    for x in 'pqxymn':
        near = list(g.pop(x).items())
        total = sum(c for _, c in near)
        for y, _ in near:
            del g[y][x]
        for i, (y, c) in enumerate(near):
            for z, d in near[:i]:
                g[y][z] = g[z][y] = g[y].get(z, 0) + c * d / total
    return 1 / g['A']['B'] if g['A'].get('B') else None


def main():
    for k in range(4):
        cuts = list(combinations(range(12), k))
        differ = [c for c in cuts if reading(BOX[1], c) != reading(BOX[2], c)]
        print(f'{k} open: {len(cuts)} tests, {len(differ)} with different readings')
        assert (not differ) == (k < 3)
    names = ['A-m', 'B-m', 'A-n', 'B-n', 'm-x', 'n-x', 'm-y', 'n-y', 'middle']
    for cut in ((), (1,), (5,), (8,), (1, 5), (1, 8), (5, 8), MARKED):
        a, b = (float(reading(BOX[i], cut)) for i in (1, 2))
        print(f'   open: {", ".join(names[i] for i in cut) or "nothing":22s} box 1 {a:10.1f} ohm   box 2 {b:10.1f} ohm')
    rng, small = random.Random(1), [c for k in range(3) for c in combinations(range(9), k) if reading(BOX[1], c)]
    for tolerance in (0.01, 0.05):
        apart, same, ratio = 0.0, 0.0, []
        for _ in range(200):
            draw = lambda parts: [(a, b, r * (1 + rng.uniform(-tolerance, tolerance))) for a, b, r in parts]
            one, two, frame = draw(BOX[1]), draw(BOX[2]), draw(FRAME)
            swap = {i: frame + draw(BOX[i][8:]) for i in (1, 2)}               # one frame, only the middle is exchanged
            for c in small:
                apart = max(apart, abs(reading(one, c, float) / reading(two, c, float) - 1))
                same = max(same, abs(reading(swap[1], c, float) / reading(swap[2], c, float) - 1))
            ratio.append(reading(one, MARKED, float) / reading(two, MARKED, float))
        print(f'{100 * tolerance:.0f}% parts, 200 drawings: with up to two open the boxes differ by at most {100 * apart:.1f}%, and by {100 * same:.2f}% if one frame is used and only the middle exchanged; '
              f'with the marked three open box 1 has {min(ratio):.1f} to {max(ratio):.1f} times the resistance')
        nominal = float(reading(BOX[1], MARKED) / reading(BOX[2], MARKED))           # a reading can only rise when a resistor does (Rayleigh),
        print(f'   at the extremes, every resistor of one box {100 * tolerance:.0f}% high and of the other {100 * tolerance:.0f}% low: '   # so these are the extremes
              f'{nominal * (1 - tolerance) / (1 + tolerance):.2f} to {nominal * (1 + tolerance) / (1 - tolerance):.2f} times')


if __name__ == '__main__':
    main()
