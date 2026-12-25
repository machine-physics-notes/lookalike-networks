# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""Two facts about pairs with more than ten nodes, checked from the definitions alone (every wire and every pair of wires is really taken out).

1. A THIRD WAY.  A pair with 13 nodes and 22 wires that agrees in everything (definitions.txt, points 2 to 4) and leaves 186/185 and 557/495 after the worst two cuts.  All wires carry current,
   and no single exchange of two blocks turns one network into the other.  It takes an exchange and, besides, one part turned round between its two end nodes.  Found by a reviewer.
2. EVERY NUMBER OF NODES FROM NINE ON.  Join a path with k >= 2 inner nodes to the terminals of both networks of the smallest pair.  Shown here for 11 to 14 nodes.  The proof for all k:
   the path adds the conductance 1/(k+1) and the same answer at the terminals to both networks, so all data still agree.  In the smallest pair one cut costs at most 1/3, and a cut in the path
   costs 1/(k+1), at most 1/3.  So two cuts that are not both in the old network cost at most 2/3.  The worst two cuts in the old networks cost 147/185 and 334/495, both more than 2/3.
   So the worst two cuts stay in the old network, and what they leave stays different.  (Ten nodes are covered by pairs.json.)

usage: python larger_pairs.py      a few seconds, needs numpy (through explain_pairs.py)
"""
import json
from fractions import Fraction as F
from pathlib import Path

from check_pairs import conductance, look
from explain_pairs import busy, exchanged, same

ONE = [(0, 1), (0, 6), (1, 5), (1, 6), (1, 9), (1, 10), (2, 3), (2, 4), (2, 7), (2, 8), (2, 11), (2, 12), (3, 5), (3, 6), (4, 5), (4, 6), (5, 6), (6, 7), (6, 8), (9, 12), (10, 12), (11, 12)]
TWO = [(0, 2), (0, 6), (0, 8), (1, 2), (1, 6), (1, 8), (2, 3), (2, 4), (2, 5), (2, 6), (2, 8), (3, 7), (4, 7), (5, 7), (6, 7), (7, 11), (7, 12), (8, 9), (8, 10), (9, 12), (10, 12), (11, 12)]


def main():
    p, q = (1, 2), (8, 7)
    (a, left_a), (b, left_b) = look(ONE, p, 13), look(TWO, q, 13)
    assert a == b and (left_a, left_b) == (F(186, 185), F(557, 495)) and not same(ONE, p, TWO, q)
    assert all(len(w) == 22 for w in (*busy(ONE, *p), *busy(TWO, *q)))
    one_step = [N for N, _ in exchanged(ONE, p)]
    assert not any(same(N, p, TWO, q) for N in one_step)
    print(f'13 nodes, 22 wires, all carry current: all data agree, conductance {a[0]}, after the worst two cuts {left_a} and {left_b}; none of the {len(one_step)} single exchanges turns one into the other')

    pairs = json.loads((Path(__file__).resolve().parent.parent / 'pairs.json').read_text(encoding='utf-8'))
    small = next(g for g in pairs if g['number_of_wires'] == 15 and g['weaker']['left_after_worst_two_cuts'] == '15/37')
    nets = [([tuple(e) for e in small[m]['wires']], tuple(small[m]['ports']), F(small[m]['left_after_worst_two_cuts'])) for m in ('weaker', 'stronger')]
    for E, (s, t), left in nets:
        whole = conductance(E, s, t)
        assert max(whole - conductance([e for e in E if e != x], s, t) for x in E) == F(1, 3) and whole - left > F(2, 3)
    for k in range(2, 6):
        seen = []
        for E, (s, t), left in nets:
            way = [s, *range(9, 9 + k), t]
            data, worst = look(E + list(zip(way, way[1:])), (s, t), 9 + k)
            assert worst == left + F(1, k + 1)
            seen.append((data, worst))
        assert seen[0][0] == seen[1][0]
        print(f'{9 + k} nodes: all data agree, after the worst two cuts {seen[0][1]} and {seen[1][1]}')


if __name__ == '__main__':
    main()
