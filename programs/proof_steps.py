"""The single steps of the proof of Statement 3 of EXCLUSIONS.md, each tried on random networks in exact fractions.

The proof (by GPT-6, by OpenAI, in Codex, an AI model; this program by Claude Fable 5.2, by Anthropic, also an AI model) works with
the lists p_i: the perpendicular projections of the unit lists e_i onto the lists perpendicular to every drop list with potential 0 at
both terminals.  Here the matrix P of these projections (row i is p_i, so P_ij = <p_i, p_j>) is built from that definition, and every
physical quantity it is compared with (conductances and currents with and without cuts) comes from the node equations in exact.py,
which know nothing of P.  Networks are random lists of wires: they may have idle wires, loose pieces, unjoined terminals and several
wires between two points.  Two batches: 700 networks as they come (3 to 9 wires on 3 to 7 points), and then, because few of those
have a current that a cut reverses, 300 networks with 7 to 10 wires on 4 to 6 points, kept only if some single cut reverses a
current (the case in which the choice between the two roots matters).

Steps tried, with v the currents of the uncut network and K_S = C - C_S what the set of cuts S costs:
  (a) v is perpendicular to W, that is P v = v       (b) C = |v|^2            the notation of the proof
  (c) K_i |p_i|^2 = v_i^2, and p_i = 0 only for a wire without current        step 3
  (d) after the cut of i the current in j is v_j - <p_i, p_j> v_i / |p_i|^2   formula (2); where p_i = 0 the formula does not exist
      (it divides by |p_i|^2), and the check is that the cut changes no current.  The output says how often each case came up.
  (e) K_S = sum of v_i a_i for any a with  sum over j in S of <p_i, p_j> a_j = v_i  (i in S), and the currents after the cuts are
      v - sum of a_i p_i, with 0 at the cut wires                             formula (1) and step 2, for any set of cuts
  (f) for two wires with current, r_ij solves equation (4)                    (written without square roots)
  (g) if K_i > K_j and K_ij > K_i: r_ij is the larger root exactly when the cut of i reverses the current in j        step 5
  (h) if K_i = K_j and K_ij > K_i: r_ij is the smaller root, and no current is reversed                               step 5
  (i) if K_ij = K_i >= K_j: the root is double, and the cut of i does not reverse the current in j
  (j) if K_i <= K_j: the cut of i does not reverse the current in j (a reversed wire is one whose own cut costs less)  step 5
Line (6) of the proof is (a) and (b) in other letters: y_j = sum of x_i r_ij is P v = v divided by |p_j|, and sum of x_i y_i is |v|^2.

NOT tried here as steps: steps 6 and 7 of the proof, the short algebra that turns (5) and (6) into equal tables for A and B.  They
need a pair of networks, and this program looks at one network at a time.  What they conclude is tried by partner_search.py on every
pair with up to 8 wires, and the recipe that comes out of them by from_two_cuts.py.

usage: python proof_steps.py      (about half a minute; exit 0 only if every step holds every time; output kept in proof_steps.txt)
"""
import datetime
import random
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from exact import solve, reversals  # noqa: E402


def projection(edges):
    """P = projection onto the lists perpendicular to every drop list that comes from potentials equal to 0 at both terminals."""
    m = len(edges)
    nodes = sorted({x for e in edges for x in e} - {0, 1})
    basis = []
    for x in nodes:
        col = [Fraction((u == x) - (w == x)) for u, w in edges]
        for q, qq in basis:
            f = sum(a * b for a, b in zip(col, q)) / qq
            if f:
                col = [a - f * b for a, b in zip(col, q)]
        cc = sum(a * a for a in col)
        if cc:
            basis.append((col, cc))
    P = [[Fraction(int(i == j)) for j in range(m)] for i in range(m)]
    for q, qq in basis:
        for i in range(m):
            if q[i]:
                for j in range(m):
                    if q[j]:
                        P[i][j] -= q[i] * q[j] / qq
    return P


def solve_consistent(A, b):
    """One solution of A a = b for a system that has one (free unknowns are set to 0); None if it has none."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    piv_cols, r = [], 0
    for c in range(n):
        piv = next((k for k in range(r, n) if M[k][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        p = M[r][c]
        M[r] = [x / p for x in M[r]]
        for k in range(n):
            if k != r and M[k][c] != 0:
                f = M[k][c]
                M[k] = [x - f * y for x, y in zip(M[k], M[r])]
        piv_cols.append(c)
        r += 1
    if any(M[k][n] != 0 for k in range(r, n)):
        return None
    a = [Fraction(0)] * n
    for k, c in enumerate(piv_cols):
        a[c] = M[k][n]
    return a


def main():
    rng = random.Random(20261225)
    out = []

    def say(line):
        out.append(line)
        print(line, flush=True)
    say(f'Steps of the proof on random networks, run {datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}, Python {sys.version.split()[0]}, seed 20261225')
    names = 'abcdefghij'
    tried = {k: 0 for k in names}
    failed = {k: 0 for k in names}
    kinds = {'networks': 0, 'not_joined': 0, 'with_idle_wire': 0, 'with_wire_of_no_weight': 0, 'with_reversal': 0, 'larger_root_pairs': 0, 'singular_blocks': 0,
             'second_batch': 0, 'second_drawn': 0, 'second_with_idle_wire': 0, 'second_missed': 0, 'formula2_cuts': 0}

    def check(step, good):
        tried[step] += 1
        failed[step] += not good

    def steps(edges, rng):
        """Every step on one network."""
        m = len(edges)
        C, v = solve(edges)
        P = projection(edges)
        check('a', all(sum(P[i][j] * v[j] for j in range(m)) == v[i] for i in range(m)))
        check('b', C == sum(x * x for x in v))
        kinds['with_idle_wire'] += any(x == 0 for x in v)
        loss1, after1 = [], []
        for i in range(m):
            Ci, w = solve(edges, frozenset([i]))
            loss1.append(C - Ci)
            after1.append(w)
            if P[i][i] == 0:
                kinds['with_wire_of_no_weight'] += 1
                check('c', v[i] == 0 and loss1[i] == 0 and all(x == 0 for x in P[i]))
                check('d', all(w[j] == v[j] for j in range(m) if j != i))
            else:
                kinds['formula2_cuts'] += 1
                check('c', loss1[i] * P[i][i] == v[i] * v[i])
                check('d', all(w[j] == v[j] - P[i][j] * v[i] / P[i][i] for j in range(m) if j != i))
        for i in range(m):
            for j in range(m):
                if i != j and v[i] != 0 and v[j] != 0 and loss1[i] <= loss1[j]:
                    check('j', after1[i][j] * v[j] >= 0)
        sets = list(combinations(range(m), 2))
        triples = list(combinations(range(m), 3))
        sets += triples if m <= 7 else rng.sample(triples, 40)
        sets += [tuple(sorted(rng.sample(range(m), rng.randint(4, m)))) for _ in range(12) if m >= 4]
        loss2 = {}
        for S in sets:
            CS, w = solve(edges, frozenset(S))
            a = solve_consistent([[P[i][j] for j in S] for i in S], [v[i] for i in S])
            good = a is not None and C - CS == sum(v[i] * x for i, x in zip(S, a))
            if good:
                left = [v[j] - sum(x * P[i][j] for i, x in zip(S, a)) for j in range(m)]
                good = all((left[j] == 0) if j in S else (left[j] == w[j]) for j in range(m))
            check('e', good)
            if len(S) == 2:
                loss2[S] = C - CS
                i, j = S
                kinds['singular_blocks'] += P[i][i] * P[j][j] == P[i][j] ** 2
        reversal_here = False
        for (i, j), L in loss2.items():
            if v[i] == 0 or v[j] == 0:
                continue
            pij = P[i][j] * (1 if v[i] * v[j] > 0 else -1)          # every wire directed along its own current
            vi, vj = abs(v[i]), abs(v[j])
            pp = P[i][i] * P[j][j]
            check('f', L * pij * pij / pp - 2 * vi * vj * pij / pp + loss1[i] + loss1[j] - L == 0)
            for big, small, vb, vs in ((i, j, vi, vj), (j, i, vj, vi)):
                if loss1[big] < loss1[small] or (loss1[big] == loss1[small] and big > small):
                    continue
                turned = after1[big][small] * v[small] < 0
                reversal_here |= turned
                if L == loss1[big]:
                    check('i', pij * L == vi * vj and not turned)
                elif loss1[big] > loss1[small]:
                    larger = pij * L > vi * vj
                    kinds['larger_root_pairs'] += larger
                    check('g', larger == turned and pij * L != vi * vj)
                else:
                    check('h', pij * L < vi * vj and not turned)
        kinds['with_reversal'] += reversal_here
        return reversal_here, any(x == 0 for x in v)

    while kinds['networks'] < 700:
        n = rng.randint(3, 7)
        m = rng.randint(3, 9)
        edges = [tuple(sorted(rng.sample(range(n), 2))) for _ in range(m)]
        if solve(edges)[0] == 0:
            kinds['not_joined'] += 1
            if kinds['not_joined'] > 60:
                continue
        kinds['networks'] += 1
        steps(edges, rng)
    first = dict(kinds)
    first_tried = dict(tried)

    rng2 = random.Random(20261226)
    while kinds['second_batch'] < 300:
        n = rng2.randint(4, 6)
        m = rng2.randint(7, 10)
        edges = [tuple(sorted(rng2.sample(range(n), 2))) for _ in range(m)]
        kinds['second_drawn'] += 1
        if not reversals(edges)[1]:                               # exact.py: some single cut strictly reverses a current
            continue
        kinds['second_batch'] += 1
        seen, idle_here = steps(edges, rng2)
        kinds['second_with_idle_wire'] += idle_here
        kinds['second_missed'] += not seen                        # exact.py saw a reversal by its own lines; the steps above must have met it too
    say(f'first batch: networks {first["networks"]} (3 to 9 wires on 3 to 7 points; {first["not_joined"]} drawn with the terminals not joined, at most 60 kept) | with an idle wire: {first["with_idle_wire"]} | '
        f'wires that P sends to zero, in all networks together: {first["with_wire_of_no_weight"]} | networks with a current that a single cut reverses: {first["with_reversal"]}')
    say(f'        pairs of wires whose two projected directions lie on one line: {first["singular_blocks"]} | pairs that use the larger root: {first["larger_root_pairs"]} | '
        f'steps tried in this batch: ' + ', '.join(f'({k}) {first_tried[k]}' for k in names))
    say(f'second batch: networks {kinds["second_batch"]}, each with a current that a single cut reverses (7 to 10 wires on 4 to 6 points; {kinds["second_drawn"]} drawn to find them, seed 20261226) | '
        f'with an idle wire: {kinds["second_with_idle_wire"]} | pairs that use the larger root: {kinds["larger_root_pairs"] - first["larger_root_pairs"]} | '
        f'networks whose reversal the steps did not meet: {kinds["second_missed"]}')
    for k in names:
        say(f'step ({k}): tried {tried[k]}, failed {failed[k]}')
    say(f'step (d) in detail: formula (2) itself in {kinds["formula2_cuts"]} single cuts; in the other {kinds["with_wire_of_no_weight"]} the cut wire is sent to zero by P '
        f'({first["with_wire_of_no_weight"]} in the first batch, {kinds["with_wire_of_no_weight"] - first["with_wire_of_no_weight"]} in the second), the formula does not exist, '
        f'and what is checked is that the cut changes no current')
    ok = (all(failed[k] == 0 and tried[k] > 0 for k in names) and first['with_reversal'] > 0 and first['larger_root_pairs'] > 0
          and kinds['formula2_cuts'] + kinds['with_wire_of_no_weight'] == tried['d'] and kinds['formula2_cuts'] > 0
          and kinds['with_reversal'] == first['with_reversal'] + 300 and kinds['larger_root_pairs'] - first['larger_root_pairs'] >= 300
          and kinds['second_missed'] == 0)
    say(f'ALL CHECKS HOLD: {ok}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
