# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""Which extra measurement tells the two members of a look-alike pair apart?   All in fractions.

One volt between the ports, n - 2 inner nodes.  v_e: voltage over wire e.  T_ef: voltage over f when a unit current is pushed in at one end of e and out at the
other while the ports are held at zero.  phi_u: voltage of inner node u.  G: inverse of the inner Laplacian.
    A   inside, intact       list of all v_e^2
    B   inside, intact       list of all pairs (v_e^2, T_ee)
    H1  terminals, intact    sum of v_e^4
    H2  terminals, intact    sum over e, f of v_e^3 T_ef v_f^3
    K1  terminals, intact    the two numbers sum phi_u^2 and sum (1 - phi_u)^2, in order of size
    K2  terminals, intact    the two numbers sum phi_u G_uw phi_w and the same with 1 - phi, in order of size
    X   terminals            the usual shortcut: take out the wire with the largest single loss (each of them, if several tie), leave it out, take out every other wire
                             in turn, and note the largest further loss.  This is made of double cuts.
    N   inside, single cuts  the currents of all other wires after each single cut (a list of lists, without names of wires)
    AC  terminals, single cuts   the three entries of (L + z)^-1 that belong to the terminals, after each single cut, at z = 1; the terminals in either order.  They give the answer to an
                             alternating voltage when every node has the same capacitance to earth (z = i times frequency times capacitance).  If the lists differ at z = 1 they differ at
                             all but finitely many frequencies.
N and AC were added on 24 December 2026 after a review; the others were fixed before the ten-node pairs were measured.  A fixes H1, and the data of the intact network fix K1 and K2, so that
H1, K1 and K2 cannot differ within a look-alike pair with equal A.
H1 and H2 are what a strong current shows: if every wire follows i = v - eps v^3 (it warms up), the current at voltage U is
    I(U) = C U - eps H1 U^3 - 3 eps^2 H2 U^5 + ...     (a further common term k v^5 of the wire law adds k times the sum of v_e^6, which A fixes).
K1 and K2 are what a slow alternating voltage shows if every inner node has the same stray capacitance to one port.

usage: python measure_pairs.py      about a quarter of a minute, plain Python
"""
import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path


def inverse(E, s, t, n):
    """Inverse of the inner Laplacian, as a function of two nodes (zero at the ports), and the node voltages for one volt."""
    keep = [v for v in range(n) if v not in (s, t)]
    at, k = {v: i for i, v in enumerate(keep)}, n - 2
    A = [[F(0)] * k + [F(int(i == j)) for j in range(k)] for i in range(k)]
    feed = [F(0)] * k
    for a, b in E:
        for x, y in ((a, b), (b, a)):
            if x in at:
                A[at[x]][at[x]] += 1
                if y in at:
                    A[at[x]][at[y]] -= 1
                feed[at[x]] += y == s
    for c in range(k):
        p = next((i for i in range(c, k) if A[i][c] != 0), None)
        if p is None:
            return None                                            # a piece without a port
        A[c], A[p] = A[p], A[c]
        q = A[c][c]
        A[c] = [x / q for x in A[c]]
        for i in range(k):
            if i != c and A[i][c] != 0:
                q = A[i][c]
                A[i] = [x - q * y for x, y in zip(A[i], A[c])]
    G = [[F(0)] * n for _ in range(n)]
    for u in keep:
        for w in keep:
            G[u][w] = A[at[u]][k + at[w]]
    phi = [F(int(v == s)) if v not in at else sum(G[v][u] * feed[at[u]] for u in keep) for v in range(n)]
    return G, phi, keep


def alternating(E, s, t, n):
    """Entries ss, tt, st of (L + 1)^-1 after each single cut."""
    M = [[F(int(i == j)) for j in range(n)] + [F(int(i == j)) for j in range(n)] for i in range(n)]
    for a, b in E:
        M[a][a], M[b][b], M[a][b], M[b][a] = M[a][a] + 1, M[b][b] + 1, M[a][b] - 1, M[b][a] - 1
    for c in range(n):
        q = M[c][c]
        M[c] = [x / q for x in M[c]]
        for i in range(n):
            if i != c and M[i][c]:
                q = M[i][c]
                M[i] = [x - q * y for x, y in zip(M[i], M[c])]
    G, out = [row[n:] for row in M], []
    for a, b in E:
        gs, gt, k = G[s][a] - G[s][b], G[t][a] - G[t][b], 1 / (1 - G[a][a] + 2 * G[a][b] - G[b][b])
        out.append((G[s][s] + k * gs * gs, G[t][t] + k * gt * gt, G[s][t] + k * gs * gt))
    return min(sorted(out), sorted((y, x, w) for x, y, w in out))


def numbers(net, n):
    E, (s, t) = [tuple(e) for e in net['wires']], net['ports']
    G, phi, keep = inverse(E, s, t, n)
    v = [phi[a] - phi[b] for a, b in E]
    T = [[G[a][x] - G[a][y] - G[b][x] + G[b][y] for x, y in E] for a, b in E]
    m = range(len(E))
    single = [v[e] ** 2 / (1 - T[e][e]) for e in m]                # two-connected: one cut never separates the ports, so T_ee < 1

    def double(e, f):
        """Loss when e and f are out, from the redistribution T_ef."""
        a, b, x = 1 - T[e][e], 1 - T[f][f], T[e][f]
        d = a * b - x * x
        if d != 0:
            return (v[e] ** 2 * b + v[f] ** 2 * a + 2 * v[e] * v[f] * x) / d
        return single[e]                                           # the two cuts set a piece loose, or cut nothing that carries more: f is idle after e
    top = max(single)
    return {'A': sorted(x * x for x in v), 'B': sorted((x * x, T[e][e]) for e, x in enumerate(v)), 'H1': sum(x ** 4 for x in v),
            'H2': sum(v[e] ** 3 * T[e][f] * v[f] ** 3 for e in m for f in m),
            'K1': sorted([sum(phi[u] ** 2 for u in keep), sum((1 - phi[u]) ** 2 for u in keep)]),
            'K2': sorted([sum(phi[u] * G[u][w] * phi[w] for u in keep for w in keep), sum((1 - phi[u]) * G[u][w] * (1 - phi[w]) for u in keep for w in keep)]),
            'X': sorted({max(double(e, f) for f in m if f != e) for e in m if single[e] == top}),
            'N': sorted(sorted(abs(v[f] + v[e] * T[e][f] / (1 - T[e][e])) for f in m if f != e) for e in m),
            'AC': alternating(E, s, t, n)}


def main():
    pairs = json.loads((Path(__file__).resolve().parent.parent / 'pairs.json').read_text(encoding='utf-8'))
    for n in (9, 10):
        apart, more, plates = Counter(), 0, Counter()
        for g in (g for g in pairs if g['nodes'] == n):
            a, b = numbers(g['weaker'], n), numbers(g['stronger'], n)
            apart.update(q for q in a if a[q] != b[q])
            more += a['H2'] > b['H2']
            plates['pairs'] += 1
            if g['both_ports_wired_to_all_others']:
                plates['both ports wired to all other nodes'] += 1
                plates['of these with H2 = 0 in both networks'] += a['H2'] == b['H2'] == 0
        print(n, 'nodes', dict(plates))
        print('   pairs told apart by', {q: apart[q] for q in ('A', 'B', 'H1', 'H2', 'K1', 'K2', 'X', 'N', 'AC')}, f'; H2 is larger in the weaker network {more} times of {apart["H2"]}', flush=True)


if __name__ == '__main__':
    main()
