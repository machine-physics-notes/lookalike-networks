# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""Check the 474 pairs of pairs.json from the definitions alone, in whole numbers: every wire and every pair of wires is really taken out.

Each network is a set of equal wires (conductance 1) between numbered nodes, with two ports.  For both members of a pair this program computes
    the conductance between the ports, intact, after each single cut and after each pair of cuts,
    the number of wires at every node, the traces of the powers 1 to n of the Laplacian matrix (they fix its spectrum) and the entries of these
    powers that belong to the ports (together with the traces they fix the answer at the ports to a voltage of any frequency when every node has the same capacitance to earth).
Then: everything intact and the whole unordered list of single cuts must agree, both networks must survive any two cuts, and what is left after the
worst two cuts must differ and equal the listed value.  As a control one wire is moved in the first network, and the pair must then be refused.

usage: python check_pairs.py [how many pairs]      all 474 take about half a minute, plain Python, nothing to install
"""
import json
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path


def conductance(wires, s, t):
    """Current between s and t at one volt.  Whole-number elimination of all inner nodes; parts that hang loose are left out."""
    near = {}
    for a, b in wires:
        near.setdefault(a, []).append(b)
        near.setdefault(b, []).append(a)
    seen, todo = {s}, [s]
    while todo:
        for w in near.get(todo.pop(), ()):
            if w not in seen:
                seen.add(w)
                todo.append(w)
    if t not in seen:
        return Fraction(0)
    order = sorted(seen - {s, t}) + [s]
    at = {v: i for i, v in enumerate(order)}
    k = len(order)
    M = [[0] * k for _ in range(k)]
    for v in order:
        M[at[v]][at[v]] = len(near[v])
        for w in near[v]:
            if w != t:
                M[at[v]][at[w]] -= 1
    last, before = 1, 1
    for c in range(k):
        p = M[c][c]
        for i in range(c + 1, k):
            f = M[i][c]
            M[i] = [0] * (c + 1) + [(p * M[i][j] - f * M[c][j]) // last for j in range(c + 1, k)]
        before, last = last, p
    return Fraction(last, before)


def intact(wires, s, t, n):
    """Degrees, traces and port entries of the powers of the Laplacian."""
    L = [[0] * n for _ in range(n)]
    for a, b in wires:
        L[a][a] += 1
        L[b][b] += 1
        L[a][b] -= 1
        L[b][a] -= 1
    Q, traces, port = L, [], []
    for _ in range(n):
        traces.append(sum(Q[i][i] for i in range(n)))
        port.append((Q[s][s], Q[t][t], Q[s][t]))
        Q = [[sum(x * L[j][k] for j, x in enumerate(row) if x) for k in range(n)] for row in Q]
    return sorted(L[i][i] for i in range(n)), traces, min(port, [(b, a, c) for a, b, c in port])      # the two ports may change places


def look(wires, ports, n):
    wires = [tuple(w) for w in wires]
    s, t = ports
    one = sorted(conductance([w for w in wires if w != x], s, t) for x in wires)
    two = min(conductance([w for w in wires if w not in pair], s, t) for pair in combinations(wires, 2))
    return (conductance(wires, s, t), one, intact(wires, s, t, n)), two


def problems(pair):
    n, a, b = pair['nodes'], pair['weaker'], pair['stronger']
    (same_a, two_a), (same_b, two_b) = (look(x['wires'], x['ports'], n) for x in (a, b))
    out = [name for name, x, y in zip(('conductance', 'list of single cuts', 'intact data'), same_a, same_b) if x != y]
    if not 0 < two_a < two_b:
        out.append('the worst two cuts do not differ, or separate the ports')
    if [str(two_a), str(two_b)] != [a['left_after_worst_two_cuts'], b['left_after_worst_two_cuts']]:
        out.append('listed value of the worst two cuts is wrong')
    return out, float(two_a / two_b)


def main():
    pairs = json.loads((Path(__file__).resolve().parent.parent / 'pairs.json').read_text(encoding='utf-8'))
    pairs = pairs[:int(sys.argv[1])] if len(sys.argv) > 1 else pairs
    good, ratio = 0, []
    for i, p in enumerate(pairs):
        bad, r = problems(p)
        good += not bad
        ratio.append((r, i))
        if bad:
            print('pair', i, bad)
        if i % 50 == 49:
            print(i + 1, 'pairs looked at', flush=True)
    print(f'{good} of {len(pairs)} pairs are look-alikes with different worst two cuts')
    r, i = min(ratio)
    print(f'largest difference: pair {i}, {pairs[i]["nodes"]} nodes, {pairs[i]["number_of_wires"]} wires: after the worst two cuts the weaker one keeps {100 * r:.0f}% of what the stronger one keeps')
    p = json.loads(json.dumps(pairs[0]))                                                               # control
    w = p['weaker']['wires']
    free = next([a, b] for a, b in combinations(range(p['nodes']), 2) if [a, b] not in w)
    w[0] = free
    print('control, one wire moved:', 'refused' if problems(p)[0] else 'NOT NOTICED')


if __name__ == '__main__':
    main()
