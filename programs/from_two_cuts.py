"""The proof of Statement 3 of EXCLUSIONS.md run forward: from the conductances after at most two cuts to the conductance after EVERY set of cuts.

For a network of equal wires in which every wire carries current and no single cut reverses a current, the proof (by GPT-6, by OpenAI,
in Codex, an AI model; this program by Claude Fable 5.2, by Anthropic, also an AI model) says that the numbers C, K_i = C - C_i and
K_ij = C - C_ij fix the conductance after every set of cuts, and it says how (equation (4) and step 7 of the text):

    for every pair take the SMALLER root t of     K_ij t^2 / (K_i K_j) - 2 t + K_i + K_j - K_ij = 0,
    put T_ii = K_i and T_ij = t,
    then for a set S of cuts     C - C_S = sum over i in S of K_i c_i     for any c with     sum over j in S of T_ij c_j = K_i  (i in S).

(t stands for y_i y_j r_ij of the text, with y_i the square root of K_i; written with t, everything stays a fraction.)

The program takes C, K_i and K_ij from the node equations (exact.py), forgets the network, applies the recipe and compares its C_S
with the node equations for every set S of three or more cuts (for more than 10 wires: 400 random sets, the same set may come twice).
Networks: random series-parallel ones, and random networks of any kind that happen to have current in every wire and no reversal.
They are draws: the same shape may be drawn more than once.
Controls: on networks WITH a reversal the recipe must go wrong somewhere, and the recipe with one smaller root replaced by the larger
is expected to.  For the first of these a referee of the third round (Claude Opus 5.6, by Anthropic, an AI model) gave the reason,
for the recipe as the text states it (the largest value of the expression in step 7) and the cut of ALL wires.  The smaller roots s
are nowhere above the true r, and below it at a pair with a reversal.  In step 7 take S = all wires and b_i = x_i, the positive
numbers of step 6.  Then the expression is 2C - sum of x_i x_j s_ij, which is more than 2C - sum of x_i x_j r_ij = 2C - C = C by
(6), although the cut of all wires costs exactly C.  So the largest value is above C: wrong.  This program tries that in exact
fractions, written with c_i = x_i / y_i = v_i^2 / K_i (v_i the current in wire i): the expression 2C - sum of c_i c_j T_ij must be
above C in every network with a reversal and equal to C in every network without.  The routine predict() below does not search
for a largest value; it solves the linear equations that hold at a largest value, and where the expression has no largest value a
solution of these equations is only a point at which the expression stands still.  So for the routine the argument is not a
proof; what it does for the cut of all wires is counted and printed.  It is often right there, and for a reason (found while this
was written, by Claude Fable 5.2; no referee has read it): if the wires that belong to a pair with a reversal do not by themselves join the
terminals, some set X of points holds the first terminal and not the second and is left only by wires outside every such pair.
The numbers b_k = |p_k| at these wires (with a minus sign where the current enters X) and 0 elsewhere solve the equations of the
true table, because the drops of the potential that is 1 on X and 0 outside project onto v; they solve the equations of the table
of smaller roots as well, because that table differs only at pairs of wires where b is 0; and the value they give is the current
through these wires, which is C.  The program counts these networks and asks that the routine gives C in each of them.  That the
recipe with ONE root exchanged must go wrong is not proved; it is what happens here, and the last line asks for it.

usage: python from_two_cuts.py      (about a minute; exit 0 only if everything is as the proof says; output kept in from_two_cuts.txt)
"""
import datetime
import random
import sys
from fractions import Fraction
from itertools import combinations
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from exact import solve, reversals, is_series_parallel  # noqa: E402
from sp_no_reversal import random_tree, build  # noqa: E402
from proof_steps import solve_consistent  # noqa: E402


def root(q):
    """Exact square root of a fraction that is the square of a fraction; None otherwise."""
    if q < 0:
        return None
    a, b = isqrt(q.numerator), isqrt(q.denominator)
    return Fraction(a, b) if a * a == q.numerator and b * b == q.denominator else None


def two_cut_numbers(edges):
    m = len(edges)
    C = solve(edges)[0]
    K1 = [C - solve(edges, frozenset([i]))[0] for i in range(m)]
    K2 = {(i, j): C - solve(edges, frozenset([i, j]))[0] for i, j in combinations(range(m), 2)}
    return C, K1, K2


def recipe(m, K1, K2, larger=()):
    """The matrix T from the numbers alone.  `larger`: pairs for which the larger root is taken instead (for the controls)."""
    T = [[K1[i] if i == j else None for j in range(m)] for i in range(m)]
    for (i, j), L in K2.items():
        s = root((L - K1[i]) * (L - K1[j]) / (K1[i] * K1[j]))
        if s is None:
            return None
        T[i][j] = T[j][i] = K1[i] * K1[j] * (1 + s if (i, j) in larger else 1 - s) / L
    return T


def predict(T, K1, S):
    """C - C_S by the recipe; None if the equations have no solution (then the matrix cannot belong to a network)."""
    c = solve_consistent([[T[i][j] for j in S] for i in S], [K1[i] for i in S])
    return None if c is None else sum(K1[i] * x for i, x in zip(S, c))


def joined_by(edges, wires):
    """Do the given wires alone join terminal 0 to terminal 1?"""
    reached, grown = {0}, True
    while grown:
        grown = False
        for k in wires:
            u, v = edges[k]
            if (u in reached) != (v in reached):
                reached |= {u, v}
                grown = True
    return 1 in reached


def at_all_wires(edges):
    """The expression of step 7 for S = all wires at b_i = x_i, with the table of smaller roots; returned with C.  See the first lines."""
    m = len(edges)
    C, drops = solve(edges)
    assert sum(d * d for d in drops) == C, 'the conductance is the sum of the squared currents at unit voltage'
    _, K1, K2 = two_cut_numbers(edges)
    T = recipe(m, K1, K2)
    c = [d * d / k for d, k in zip(drops, K1)]
    assert sum(k * x for k, x in zip(K1, c)) == C
    return 2 * C - sum(c[i] * c[j] * T[i][j] for i in range(m) for j in range(m)), C, predict(T, K1, tuple(range(m)))


def sets_of_cuts(m, rng):
    if m <= 10:
        return [S for r in range(3, m + 1) for S in combinations(range(m), r)]
    return [tuple(sorted(rng.sample(range(m), rng.randint(3, m)))) for _ in range(400)]


def wrong_sets(edges, rng, larger=()):
    """Number of sets of cuts for which the recipe gives another conductance than the node equations, and the number tried."""
    m = len(edges)
    C, K1, K2 = two_cut_numbers(edges)
    T = recipe(m, K1, K2, larger)
    assert T is not None, ('the numbers of a real network must give rational roots', edges)
    sets = sets_of_cuts(m, rng)
    wrong = sum(predict(T, K1, S) != C - solve(edges, frozenset(S))[0] for S in sets)
    return wrong, len(sets)


def main():
    rng = random.Random(20261225)
    out = []

    def say(line):
        out.append(line)
        print(line, flush=True)
    say(f'From two cuts to every set of cuts, run {datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}, Python {sys.version.split()[0]}, seed 20261225')
    ok = True

    nets = sets = wrong = 0
    for n in range(3, 13):
        for _ in range(12 if n <= 10 else 6):
            edges = []
            build(random_tree(rng, n), 0, 1, edges, iter(range(2, 10**6)))
            w, k = wrong_sets(edges, rng)
            nets, sets, wrong = nets + 1, sets + k, wrong + w
    say(f'series-parallel networks {nets} (3 to 12 wires) | sets of three or more cuts predicted from the numbers after at most two cuts: {sets} | predicted wrongly: {wrong}')
    ok &= wrong == 0 and sets > 0

    calm = {'sp': 0, 'not_sp': 0, 'sets': 0, 'wrong': 0, 'at_C': 0}
    wild = {'networks': 0, 'sets': 0, 'wrong_networks': 0, 'wrong_sets': 0, 'above_C': 0, 'routine_wrong_at_all': 0, 'apart': 0, 'apart_right': 0}
    examples = []
    drawn = 0
    while (calm['not_sp'] < 25 or wild['networks'] < 60) and drawn < 400000:
        drawn += 1
        n = rng.randint(4, 6)
        m = rng.randint(5, 10)
        edges = [tuple(sorted(rng.sample(range(n), 2))) for _ in range(m)]
        idle, strict, _ = reversals(edges)
        if idle or solve(edges)[0] == 0:
            continue
        sp = is_series_parallel(edges)
        if not strict:
            if sp and calm['sp'] >= 60:
                continue
            w, k = wrong_sets(edges, rng)
            calm['sp' if sp else 'not_sp'] += 1
            calm['sets'] += k
            calm['wrong'] += w
            value, C, _ = at_all_wires(edges)
            calm['at_C'] += value == C
            if not sp and len(examples) < 3:
                examples.append(edges)
        elif wild['networks'] < 60:
            w, k = wrong_sets(edges, rng)
            wild['networks'] += 1
            wild['sets'] += k
            wild['wrong_sets'] += w
            wild['wrong_networks'] += w > 0
            value, C, routine = at_all_wires(edges)
            wild['above_C'] += value > C
            wild['routine_wrong_at_all'] += routine != C
            apart = not joined_by(edges, {k for pair in strict for k in pair})
            wild['apart'] += apart
            wild['apart_right'] += apart and routine == C
    say(f'random networks drawn {drawn} (5 to 10 wires on 4 to 6 points) | with current in every wire and no reversal: {calm["sp"]} series-parallel and {calm["not_sp"]} that are not | '
        f'sets predicted: {calm["sets"]} | predicted wrongly: {calm["wrong"]}')
    say('   three of those that are not series-parallel: ' + ' ; '.join(' '.join(f'{a}{b}' for a, b in e) for e in examples))
    ok &= calm['wrong'] == 0 and calm['not_sp'] >= 25
    say(f'control 1, networks with current in every wire and WITH a reversal: {wild["networks"]} | the recipe goes wrong in {wild["wrong_networks"]} of them '
        f'({wild["wrong_sets"]} of {wild["sets"]} sets)')
    ok &= wild['wrong_networks'] == wild['networks'] == 60
    say(f'the cut of ALL wires, expression of step 7 with the smaller roots at b = x: equal to C in {calm["at_C"]} of the {calm["sp"] + calm["not_sp"]} networks without '
        f'reversal | above C in {wild["above_C"]} of the {wild["networks"]} networks with a reversal | there the routine, which solves linear equations, gives a wrong '
        f'value for the cut of all wires in {wild["routine_wrong_at_all"]} | the wires of the pairs with a reversal do not join the terminals by themselves in '
        f'{wild["apart"]}, and in {wild["apart_right"]} of these the routine gives C')
    ok &= calm['at_C'] == calm['sp'] + calm['not_sp'] and wild['above_C'] == wild['networks'] and wild['apart_right'] == wild['apart'] > 0

    seven = [(0, 2), (0, 2), (0, 3), (1, 2), (1, 3), (1, 3), (2, 3)]
    idle, strict, _ = reversals(seven)
    w, k = wrong_sets(seven, rng)
    say(f'the bridge with two doubled arms, 7 wires: series-parallel {is_series_parallel(seven)} | idle wires {idle} | reversals {strict} | sets predicted {k}, wrongly {w}')
    ok &= not is_series_parallel(seven) and not idle and not strict and w == 0
    flipped = 0
    pairs = list(combinations(range(7), 2))
    C, K1, K2 = two_cut_numbers(seven)
    two_roots = [p for p in pairs if K2[p] > K1[p[0]] and K2[p] > K1[p[1]]]
    for p in two_roots:
        w, k = wrong_sets(seven, rng, larger=(p,))
        flipped += w > 0
    say(f'control 2, the same network with the larger root at one pair: pairs with two different roots {len(two_roots)} of {len(pairs)} | the recipe then goes wrong for {flipped} of them')
    ok &= flipped == len(two_roots) > 0
    say(f'ALL CHECKS HOLD: {ok}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
