"""Three wires at a time: in the network with 9 wires, the wire 51 decides which root of (4) the wire 41 has with another wire.

For a network with current in every wire, EXCLUSIONS.md (section on Statement 4) has the lists u_i and q_i = u_i - v/C with
<q_i, q_j> = h_ij - 1/C.  Three lists have a Gram matrix that is positive semidefinite: its diagonal entries, its three 2x2 minors and its
determinant are not negative.  The costs K_i, K_j, K_k of three single cuts and K_ij, K_ik, K_jk of the three cuts of two of the wires give
the diagonal and, by equation (4), two possible values for each of the three entries off the diagonal.  So of the eight combinations only
those can occur in a network for which the matrix is positive semidefinite.

What this program computes, in exact fractions, for the bridge with 9 wires of "What is still open" (wires 02, 23, 34 a chain; 05 three
times; 41; 51; 45 across), with the tables of certificates.py and, as a second route, with the node equations solved anew (exact.py):

  1. the costs of the three wires 41, 51 and j, for j the wire across and for j a wire of the chain, and the two roots of (4) for each two;
  2. that the cut of 41 and 51 costs C, and that the 2x2 minor of 41 and 51 is zero: the lists q of 41 and 51 are multiples of each other;
  3. for each of the eight combinations of roots whether the Gram matrix is positive semidefinite.  Asked for: for the wire across exactly one
     combination is possible, the one with h = 24/7 for 41 and the wire across; for a wire of the chain exactly one, with h = 40/21; and the
     combination that is possible is the true one (the h of the tables);
  4. the same test for every two wires of the network and every third wire: for how many pairs of wires some third wire alone rules out
     the other root.  Nothing is asked of this count.

The test by three wires, and the remark that the wire 51 decides in this network, are from a note on this question by GPT-6 (by OpenAI,
working in Codex) that has not been refereed here.  This program was written by Claude Fable 5.2 (by Anthropic) and shares no code with that note.

usage: python three_points.py [file for the output]         (exit 0 only if everything asked for holds)
"""
import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

from certificates import table
from exact import solve

BRIDGE = [(0, 2), (2, 3), (3, 4), (4, 1), (0, 5), (5, 1), (0, 5), (0, 5), (4, 5)]
NAMES = {0: '02', 1: '23', 2: '34', 3: '41', 4: '05', 5: '51', 6: '05', 7: '05', 8: '45'}


def root_of(x):
    """The square root of a fraction that is a square of a fraction, else None."""
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    return F(a, b) if x >= 0 and a * a == x.numerator and b * b == x.denominator else None


def roots(a, b, L):
    """The values of h that equation (4), L h^2 - 2 h + 1/a + 1/b - L/(a b) = 0, allows for two wires with single costs a, b and cost L of both cuts."""
    r = root_of(1 - L * (1 / a + 1 / b - L / (a * b)))
    return None if r is None else sorted({(1 - r) / L, (1 + r) / L})


def gram(C, Ka, Kb, Kc, hab, hac, hbc):
    return [[1 / Ka - 1 / C, hab - 1 / C, hac - 1 / C], [hab - 1 / C, 1 / Kb - 1 / C, hbc - 1 / C], [hac - 1 / C, hbc - 1 / C, 1 / Kc - 1 / C]]


def minors(m):
    two = [m[0][0] * m[1][1] - m[0][1] ** 2, m[0][0] * m[2][2] - m[0][2] ** 2, m[1][1] * m[2][2] - m[1][2] ** 2]
    det = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] ** 2) - m[0][1] * (m[0][1] * m[2][2] - m[1][2] * m[0][2]) + m[0][2] * (m[0][1] * m[1][2] - m[1][1] * m[0][2]))
    return two, det


def possible(m):
    two, det = minors(m)
    return all(m[k][k] >= 0 for k in range(3)) and all(x >= 0 for x in two) and det >= 0


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)
        if out:
            out.write_text('\n'.join(lines) + '\n', encoding='utf-8')

    ok = True
    C, d, h = table(BRIDGE, 6)
    m = len(BRIDGE)
    K = [1 / h[i][i] for i in range(m)]
    # the costs of two cuts by a second route: the node equations solved anew without the two wires
    C2 = solve(BRIDGE)[0]
    cost = {(i, j): C2 - solve(BRIDGE, {i, j})[0] for i in range(m) for j in range(m) if i != j}
    single = [C2 - solve(BRIDGE, {i})[0] for i in range(m)]
    same = C == C2 and single == K
    say(f'the network conducts {C}; the costs of the single cuts from the table and from the node equations are the same: {same}')
    ok = ok and same and C == F(9, 8)
    # equation (4) with the h of the table, for every two wires
    four = all(cost[i, j] * h[i][j] ** 2 - 2 * h[i][j] + 1 / K[i] + 1 / K[j] - cost[i, j] / (K[i] * K[j]) == 0 for i in range(m) for j in range(i))
    say(f'equation (4) holds for the h of the table and the costs of the node equations, every two wires: {four}')
    ok = ok and four

    i, k = 3, 5
    two, det = minors(gram(C, K[i], K[5], K[8], h[i][5], h[i][8], h[5][8]))
    say(f'wires 41 and 51: K = {K[i]} and {K[k]}; the cut of both costs {cost[i, k]} (C is {C}); the entries of the Gram matrix are {1 / K[i] - 1 / C} and {1 / K[k] - 1 / C} '
        f'on the diagonal and {h[i][k] - 1 / C} beside it, and its 2x2 minor is {two[0]}; so the list q of 51 is {(h[i][k] - 1 / C) / (1 / K[i] - 1 / C)} times that of 41')
    ok = ok and cost[i, k] == C and two[0] == 0 and (h[i][k] - 1 / C) / (1 / K[i] - 1 / C) == F(-7, 11)

    for j, name, want in ((8, 'the wire across', F(24, 7)), (2, 'a wire of the chain', F(40, 21))):
        rij, rik, rjk = roots(K[i], K[j], cost[i, j]), roots(K[i], K[k], cost[i, k]), roots(K[j], K[k], cost[j, k])
        say(f'41, {name} and 51: K = {K[i]}, {K[j]}, {K[k]}; the cuts of two cost {cost[i, j]} (41 with it), {cost[i, k]} (41 with 51), {cost[j, k]} (it with 51); '
            f'roots of (4): {rij[0]} or {rij[1]}, {rik[0]} or {rik[1]}, {rjk[0]} or {rjk[1]}')
        good = []
        for a in rij:
            for b in rik:
                for c in rjk:
                    g = gram(C, K[i], K[j], K[k], a, b, c)
                    two, det = minors(g)
                    verdict = possible(g)
                    good += [(a, b, c)] if verdict else []
                    say(f'   h = {a} (41 with it), {b} (41 with 51), {c} (it with 51): determinant {det}, 2x2 minors {two[0]}, {two[1]}, {two[2]}: {"possible" if verdict else "not possible"}')
        true = (h[i][j], h[i][k], h[j][k])
        say(f'   possible: {len(good)} of 8; it is the combination of the tables: {good == [true]}; h for 41 and {name}: {true[0]}')
        ok = ok and good == [true] and true[0] == want and sorted(rij) == [F(40, 21), F(24, 7)]

    # every two wires of the network: does some third wire alone leave one root only?
    decided = undecided = single_root = 0
    for a in range(m):
        for b in range(a):
            rab = roots(K[a], K[b], cost[a, b])
            if len(rab) == 1:
                single_root += 1
                continue
            left = set(rab)
            by_one = False
            for c in range(m):
                if c in (a, b):
                    continue
                rac, rbc = roots(K[a], K[c], cost[a, c]), roots(K[b], K[c], cost[b, c])
                survive = {x for x in rab if any(possible(gram(C, K[a], K[b], K[c], x, y, z)) for y in rac for z in rbc)}
                ok = ok and h[a][b] in survive                         # the true root can never be ruled out
                by_one = by_one or len(survive) == 1
                left &= survive
            decided += by_one
            undecided += not by_one
    say(f'every two wires of the network ({m * (m - 1) // 2} pairs): equation (4) has one root only for {single_root}; of the others, some third wire alone rules out '
        f'the other root for {decided}, none does for {undecided}; the true root was never ruled out: {ok}')
    say(f'ALL CHECKS HOLD: {ok}')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
