# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""Networks of eight nodes: what single failures say about double failures.  The second census, written by another AI session from the
definitions alone, before it saw the first program or any result.

Conductances come from the node-voltage equations L v = i, solved by Gauss-Jordan
elimination in exact reduced int64 fractions with an overflow alarm. No residues, no floats
in any decision (floats are used only for the overflow alarm).

usage: python second_census.py full | test | deep | confirm      `full` takes a few minutes; needs numpy and numba
"stratum I" are the port placements that survive any two cuts.  "raw" counts every pair of ports, "collapsed" counts pairs once that a symmetry
of the graph maps onto each other.  Q1: groups with different worst two cuts.  Q4: groups on two or more graphs.
"""
import sys, os, json, time, hashlib, random, itertools
from fractions import Fraction as F
from math import gcd, factorial, comb
os.environ.setdefault("NUMBA_NUM_THREADS", "4")
import numpy as np
from numba import config, njit, prange, set_num_threads
set_num_threads(min(4, config.NUMBA_NUM_THREADS))
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- graphs
# a graph = array of n neighbour bit masks

@njit(cache=False)
def canon(n, adj, best):
    """largest row sequence over all vertex orders compatible with an isomorphism-invariant
    colouring. best[] receives the rows. Returns the number of orders that attain it (= |Aut|)."""
    col = np.zeros(n, np.int64)
    sig = np.zeros(n, np.int64)
    for _ in range(n + 1):
        for v in range(n):
            s = col[v] << 27
            for u in range(n):
                if adj[v] >> u & 1:
                    s += 1 << (3 * col[u])
            sig[v] = s
        for v in range(n):                      # rank among the distinct signatures
            r = 0
            for u in range(n):
                if sig[u] < sig[v]:
                    first = True
                    for w in range(u):
                        if sig[w] == sig[u]:
                            first = False
                    if first:
                        r += 1
            col[v] = r
    seq = np.sort(col)
    best[:] = -1
    cnt = 0
    order = np.zeros(n, np.int64)
    nxt = np.zeros(n + 1, np.int64)
    st = np.zeros(n + 1, np.int64)
    cur = np.zeros(n, np.int64)
    used = 0
    d = 0
    while d >= 0:
        if d == n:
            if st[n] == 1:
                best[:] = cur
                cnt = 1
                st[:] = 0
            else:
                cnt += 1
            d -= 1
            used &= ~(1 << order[d])
            continue
        v = nxt[d]
        if v == n:
            nxt[d] = 0
            d -= 1
            if d >= 0:
                used &= ~(1 << order[d])
            continue
        nxt[d] = v + 1
        if used >> v & 1 or col[v] != seq[d]:
            continue
        row = 0
        for i in range(d):
            row = row * 2 + (adj[v] >> order[i] & 1)
        s = st[d]
        if s == 0:
            if row < best[d]:
                continue
            if row > best[d]:
                s = 1
        cur[d] = row
        order[d] = v
        used |= 1 << v
        st[d + 1] = s
        d += 1
        if d < n:
            nxt[d] = 0
    return cnt


@njit(cache=False)
def rows_to_code(n, rows):
    c = 0
    for i in range(n):
        c = (c << i) | rows[i]
    return c


@njit(cache=False)
def code_to_adj(n, code, adj):
    adj[:] = 0
    for i in range(n - 1, 0, -1):
        row = code & ((1 << i) - 1)
        code >>= i
        for j in range(i):                      # row bit order: vertex 0 is the highest bit
            if row >> (i - 1 - j) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i


@njit(cache=False)
def extend(n, codes, maxdeg):
    """all one-vertex extensions of the n-vertex graphs, canonical codes and |Aut|"""
    N = 1 << n
    out = np.zeros((len(codes) * N, 2), np.int64)
    a = np.zeros(n, np.int64)
    b = np.zeros(n + 1, np.int64)
    rows = np.zeros(n + 1, np.int64)
    k = 0
    for g in range(len(codes)):
        code_to_adj(n, codes[g], a)
        for S in range(N):
            z = 0
            for i in range(n):
                z += S >> i & 1
            if z > maxdeg:
                continue
            for i in range(n):
                b[i] = a[i] | ((S >> i & 1) << n)
            b[n] = S
            au = canon(n + 1, b, rows)
            out[k, 0] = rows_to_code(n + 1, rows)
            out[k, 1] = au
            k += 1
    return out[:k]


def all_graphs(n, mutant=""):
    codes = np.array([0], np.int64)
    aut = {0: 1}
    for k in range(1, n):
        out = extend(k, codes, k - 2 if (mutant == "gen" and k == n - 1) else k)
        aut = {}
        for c, a in out.tolist():
            if aut.setdefault(c, a) != a:
                raise RuntimeError("canonical form inconsistent")
        codes = np.array(sorted(aut), np.int64)
    return codes, aut


@njit(cache=False)
def connected(n, adj, alive):
    if alive == 0:
        return True
    seen = alive & -alive
    while True:
        new = seen
        for v in range(n):
            if seen >> v & 1:
                new |= adj[v] & alive
        if new == seen:
            return seen == alive
        seen = new


@njit(cache=False)
def two_connected(n, adj):
    full = (1 << n) - 1
    if not connected(n, adj, full):
        return False
    for v in range(n):
        if not connected(n, adj, full & ~(1 << v)):
            return False
    return True


@njit(cache=False)
def pair_orbits(n, adj, perms, pidx, rep):
    """automorphisms by trying every permutation; rep[pair] = smallest pair in its orbit.
    Returns |Aut| and the sum of the numbers of fixed pairs (for Burnside)."""
    P = len(rep)
    for i in range(P):
        rep[i] = i
    cnt = 0
    fix = 0
    for q in range(len(perms)):
        p = perms[q]
        ok = True
        for i in range(1, n):
            for j in range(i):
                if (adj[i] >> j & 1) != (adj[p[i]] >> p[j] & 1):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            cnt += 1
            for i in range(1, n):
                for j in range(i):
                    x = pidx[i, j]
                    y = pidx[p[i], p[j]]
                    if x == y:
                        fix += 1
                    if y < rep[x]:
                        rep[x] = y              # group: the direct images are the whole orbit
    return cnt, fix


# ---------------------------------------------------------------- independent counts
def partitions(n, m=None):
    m = m or n
    if n == 0:
        yield []
        return
    for k in range(min(n, m), 0, -1):
        for r in partitions(n - k, k):
            yield [k] + r


def burnside(n):
    """(number of graphs, number of graph+unordered pair) up to isomorphism"""
    g = p = F(0)
    for t in partitions(n):
        z = 1
        for k in set(t):
            z *= k ** t.count(k) * factorial(t.count(k))
        cyc = sum(k // 2 for k in t) + sum(gcd(a, b) for a, b in itertools.combinations(t, 2))
        g += F(2 ** cyc, z)
        p += F(2 ** cyc * (comb(t.count(1), 2) + t.count(2)), z)
    assert g.denominator == p.denominator == 1
    return int(g), int(p)


def labelled_blocks(n):
    """number of labelled two-connected graphs on n vertices from R = x exp(B'(R)), R = x C'(x)"""
    conn = [0] * (n + 1)
    for k in range(1, n + 1):
        conn[k] = 2 ** comb(k, 2) - sum(comb(k - 1, j - 1) * conn[j] * 2 ** comb(k - j, 2) for j in range(1, k))
    mul = lambda a, b: [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(n)]
    q = [F(conn[k + 1], factorial(k)) for k in range(n)]                       # R/x
    h = [F(0)] * n                                                             # log(R/x)
    for k in range(1, n):
        h[k] = q[k] - sum(F(j, k) * h[j] * q[k - j] for j in range(1, k))
    R = [F(0)] + q[:n - 1]
    pw = [[F(1)] + [F(0)] * (n - 1)]
    for k in range(1, n):
        pw.append(mul(pw[-1], R))
    b = [F(0)] * n                                                             # B'(y) = sum b_k y^k
    for k in range(1, n):
        b[k] = (h[k] - sum(b[j] * pw[j][k] for j in range(1, k))) / pw[k][k]
    v = b[n - 1] * factorial(n - 1)
    assert v.denominator == 1
    return int(v)


# ---------------------------------------------------------------- exact fractions in int64
LIM = 9.0e18


@njit(cache=False)
def g_(a, b):
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


@njit(cache=False)
def fmul(an, ad, bn, bd, bad):
    if an == 0 or bn == 0:
        return 0, 1
    g = g_(an, bd)
    h = g_(bn, ad)
    an //= g
    bd //= g
    bn //= h
    ad //= h
    if abs(float(an) * float(bn)) > LIM or float(ad) * float(bd) > LIM:
        bad[0] += 1
    return an * bn, ad * bd


@njit(cache=False)
def fsub(an, ad, bn, bd, bad):
    if bn == 0:
        return an, ad
    g = g_(ad, bd)
    u = bd // g
    w = ad // g
    if abs(float(an) * float(u)) + abs(float(bn) * float(w)) > LIM or float(ad) * float(u) > LIM:
        bad[0] += 1
    x = an * u - bn * w
    if x == 0:
        return 0, 1
    y = ad * u
    g = g_(x, y)
    return x // g, y // g


@njit(cache=False)
def green(n, adj, N, D, comp, bad):
    """One node of every component is held at 0 volt. Column j of the result holds the node
    voltages when 1 ampere enters at j and leaves at the held node of j's component."""
    for v in range(n):
        comp[v] = -1
    for v in range(n):
        if comp[v] < 0:
            comp[v] = v                          # v = smallest vertex = the held node
            seen = 1 << v
            while True:
                new = seen
                for u in range(n):
                    if seen >> u & 1:
                        new |= adj[u]
                if new == seen:
                    break
                seen = new
            for u in range(n):
                if seen >> u & 1:
                    comp[u] = v
    for i in range(n):
        for j in range(n):
            N[i, j] = 0
            D[i, j] = 1
            if comp[i] != i and comp[j] != j:
                if i == j:
                    for u in range(n):
                        N[i, i] += adj[i] >> u & 1
                elif adj[i] >> j & 1:
                    N[i, j] = -1
    for k in range(n):                           # Gauss-Jordan inversion in place
        if comp[k] == k:
            continue
        pn = N[k, k]
        pd = D[k, k]
        if pn <= 0:
            bad[1] += 1                          # cannot happen: positive definite
            return
        for i in range(n):
            if i == k or N[i, k] == 0:
                continue
            fn, fd = fmul(N[i, k], D[i, k], pd, pn, bad)
            for j in range(n):
                if j != k and N[k, j] != 0:
                    xn, xd = fmul(fn, fd, N[k, j], D[k, j], bad)
                    N[i, j], D[i, j] = fsub(N[i, j], D[i, j], xn, xd, bad)
            N[i, k] = -fn
            D[i, k] = fd
        for j in range(n):
            if j != k:
                N[k, j], D[k, j] = fmul(N[k, j], D[k, j], pd, pn, bad)
        N[k, k] = pd
        D[k, k] = pn


@njit(cache=False)
def conductances(n, adj, out, N, D, comp, bad, mutant):
    """out[pair] = C as a reduced fraction, 0/1 when the ports are separated"""
    green(n, adj, N, D, comp, bad)
    q = 0
    for s in range(n):
        for t in range(s + 1, n):
            if comp[s] != comp[t]:
                out[q, 0] = 0
                out[q, 1] = 1
            else:
                # voltage between s and t for 1 A from s to t: (G_ss - G_st) - (G_ts - G_tt)
                an, ad = fsub(N[s, s], D[s, s], N[s, t], D[s, t], bad)
                if mutant != 2:
                    bn, bd = fsub(N[t, s], D[t, s], N[t, t], D[t, t], bad)
                else:
                    bn, bd = -N[t, t], D[t, t]
                an, ad = fsub(an, ad, bn, bd, bad)
                if an <= 0:
                    bad[1] += 1
                    an = 1
                out[q, 0] = ad
                out[q, 1] = an
            q += 1


@njit(parallel=True, cache=False)
def solve_all(n, adjs, mutant):
    G = len(adjs)
    P = n * (n - 1) // 2
    C = np.zeros((G, P, 2), np.int64)
    S = np.zeros((G, P, P, 2), np.int64)         # loss of edge number e (graph's own edge order)
    W = np.zeros((G, P, 2), np.int64)            # worst double loss
    WS = np.zeros((G, P, 2), np.int64)
    bad = np.zeros((G, 2), np.int64)
    nsolve = np.zeros(G, np.int64)
    for g in prange(G):
        adj = adjs[g].copy()
        N = np.zeros((n, n), np.int64)
        D = np.ones((n, n), np.int64)
        comp = np.zeros(n, np.int64)
        tmp = np.zeros((P, 2), np.int64)
        lo1 = np.ones((P, 2), np.int64)
        lo2 = np.ones((P, 2), np.int64)
        lo1[:, 0] = 1 << 20
        lo2[:, 0] = 1 << 20
        b = bad[g]
        eu = np.zeros(P, np.int64)
        ev = np.zeros(P, np.int64)
        m = 0
        for i in range(n):
            for j in range(i + 1, n):
                if adj[i] >> j & 1:
                    eu[m] = i
                    ev[m] = j
                    m += 1
        conductances(n, adj, C[g], N, D, comp, b, mutant)
        nsolve[g] += 1
        for e in range(m):
            adj[eu[e]] ^= 1 << ev[e]
            adj[ev[e]] ^= 1 << eu[e]
            conductances(n, adj, tmp, N, D, comp, b, mutant)
            nsolve[g] += 1
            for q in range(P):
                x, y = tmp[q, 0], tmp[q, 1]
                if x * lo1[q, 1] < lo1[q, 0] * y:
                    lo1[q, 0] = x
                    lo1[q, 1] = y
                rn, rd = fmul(x, y, C[g, q, 1], C[g, q, 0], b)
                S[g, q, e, 0], S[g, q, e, 1] = fsub(1, 1, rn, rd, b)
            for f in range(e + 1, m):
                adj[eu[f]] ^= 1 << ev[f]
                adj[ev[f]] ^= 1 << eu[f]
                conductances(n, adj, tmp, N, D, comp, b, mutant)
                nsolve[g] += 1
                for q in range(P):
                    x, y = tmp[q, 0], tmp[q, 1]
                    if mutant == 1 and x == 0:
                        continue                 # deliberately wrong: forgets the cuts
                    if x * lo2[q, 1] < lo2[q, 0] * y:
                        lo2[q, 0] = x
                        lo2[q, 1] = y
                adj[eu[f]] ^= 1 << ev[f]
                adj[ev[f]] ^= 1 << eu[f]
            adj[eu[e]] ^= 1 << ev[e]
            adj[ev[e]] ^= 1 << eu[e]
        for q in range(P):
            rn, rd = fmul(lo1[q, 0], lo1[q, 1], C[g, q, 1], C[g, q, 0], b)
            WS[g, q, 0], WS[g, q, 1] = fsub(1, 1, rn, rd, b)
            rn, rd = fmul(lo2[q, 0], lo2[q, 1], C[g, q, 1], C[g, q, 0], b)
            W[g, q, 0], W[g, q, 1] = fsub(1, 1, rn, rd, b)
    return C, S, WS, W, bad, nsolve


# ---------------------------------------------------------------- pipeline
def ports_of(n):
    return [(s, t) for s in range(n) for t in range(s + 1, n)]


def edges_of(n, adj):
    return [(i, j) for i in range(n) for j in range(i + 1, n) if int(adj[i]) >> j & 1]


def baselines(n, adj, mutant=""):
    """(degree list, traces) and per port pair the exchange-normalised blocks; python integers"""
    a = [int(x) for x in adj]
    L = np.array([[bin(a[i]).count("1") if i == j else -(a[i] >> j & 1) for j in range(n)] for i in range(n)], np.int64)
    pw = []                                      # |entries of L^k| <= 14^8 < 2^63
    M = np.eye(n, dtype=np.int64)
    for _ in range(8):
        M = M @ L
        pw.append(M)
    deg = tuple(sorted(int(L[i, i]) for i in range(n)))
    tr = tuple(int(np.trace(M)) for M in pw)
    pl = [M.tolist() for M in pw]
    out = []
    for s, t in ports_of(n):
        ss = tuple(M[s][s] for M in pl)
        tt = tuple(M[t][t] for M in pl)
        st = tuple(M[s][t] for M in pl)
        out.append((deg, tr, (ss, tt, st) if mutant == "swap" else min((ss, tt, st), (tt, ss, st))))
    return out


def summarise(idx, base, C, single, wd, graph_of):
    """all counts for a list of configurations idx"""
    res = {}
    for name, usesingle in (("with_single_list", True), ("baseline_and_C_only", False)):
        groups = {}
        for i in idx:
            k = (base[i], C[i], single[i]) if usesingle else (base[i], C[i])
            groups.setdefault(k, []).append(i)
        r = dict(groups=len(groups), groups_with_two_or_more_configurations=0, stratum_I_groups=0,
                 groups_with_both_strata=0, ambiguous_all=0, ambiguous_stratum_I=0,
                 configurations_in_ambiguous_groups_all=0, stratum_I_configurations_in_ambiguous_groups=0,
                 groups_on_two_graphs_all=0, groups_on_two_graphs_stratum_I=0,
                 ambiguous_on_two_graphs_all=0, ambiguous_on_two_graphs_stratum_I=0,
                 gap_all=F(0), gap_stratum_I=F(0))
        amb = {"all": [], "stratum_I": []}
        pick = {"all": None, "stratum_I": None}
        for mem in groups.values():
            r["groups_with_two_or_more_configurations"] += len(mem) > 1
            inner = [i for i in mem if wd[i] < 1]
            r["stratum_I_groups"] += bool(inner)
            r["groups_with_both_strata"] += 0 < len(inner) < len(mem)
            for lab, mm in (("all", mem), ("stratum_I", inner)):
                if not mm:
                    continue
                two = len({graph_of[i] for i in mm}) > 1
                r["groups_on_two_graphs_" + lab] += two
                lo = min(mm, key=lambda i: (wd[i], i))
                hi = min(mm, key=lambda i: (-wd[i], i))
                if wd[lo] != wd[hi]:
                    r["ambiguous_" + lab] += 1
                    r["ambiguous_on_two_graphs_" + lab] += two
                    r["configurations_in_ambiguous_groups_all" if lab == "all"
                      else "stratum_I_configurations_in_ambiguous_groups"] += len(mm)
                    amb[lab].append((lo, hi))
                    gap = wd[hi] - wd[lo]
                    m = len(single[lo])
                    key = (-gap, m, min(lo, hi), max(lo, hi))
                    if pick[lab] is None or key < pick[lab][0]:
                        pick[lab] = (key, lo, hi)
                        r["gap_" + lab] = gap
        res[name] = dict(counts=r, pick=pick, amb=amb)
    return res


def pipeline(n, mutant="", verbose=False):
    t0 = time.time()
    say = (lambda *a: print(f"[{time.time()-t0:7.1f}s]", *a, flush=True)) if verbose else (lambda *a: None)
    codes, aut = all_graphs(n, mutant)
    ng, np_ = burnside(n)
    chk = {"graphs_all": len(codes), "graphs_all_burnside": ng,
           "labelled_all": sum(factorial(n) // aut[int(c)] for c in codes), "labelled_all_expected": 2 ** comb(n, 2)}
    adj = np.zeros((len(codes), n), np.int64)
    perms = np.array(list(itertools.permutations(range(n))), np.int64)
    P = comb(n, 2)
    ports = ports_of(n)
    pidx = np.zeros((n, n), np.int64)
    for q, (s, t) in enumerate(ports):
        pidx[s, t] = pidx[t, s] = q
    keep, reps, tot_orb, lab2, autbad = [], [], 0, 0, 0
    orb2 = 0
    for g, c in enumerate(codes):
        code_to_adj(n, int(c), adj[g])
        rep = np.zeros(P, np.int64)
        a, fix = pair_orbits(n, adj[g], perms, pidx, rep)
        autbad += a != aut[int(c)]
        o = len(set(rep.tolist()))
        assert fix == o * a                      # Burnside inside one graph
        tot_orb += o
        if two_connected(n, adj[g]):
            keep.append(g)
            reps.append(rep)
            lab2 += factorial(n) // a
            orb2 += o
    chk.update(pairs_all=tot_orb, pairs_all_burnside=np_, aut_disagreements=autbad,
               two_connected=len(keep), labelled_two_connected=lab2,
               labelled_two_connected_expected=labelled_blocks(n), collapsed=orb2)
    chk["ok"] = (len(codes) == ng and chk["labelled_all"] == chk["labelled_all_expected"] and tot_orb == np_
                 and autbad == 0 and lab2 == chk["labelled_two_connected_expected"])
    say("graphs", chk)
    # own fixed order: number of edges, then canonical code
    keep = sorted(zip(keep, reps), key=lambda x: (len(edges_of(n, adj[x[0]])), int(codes[x[0]])))
    if mutant in ("relabel", "swap"):            # tests only: random new vertex names in every graph
        rng = random.Random(7)
        for k, (g, _) in enumerate(keep):
            p = rng.sample(range(n), n)
            old = edges_of(n, adj[g])
            adj[g] = 0
            for u, v in old:
                adj[g][p[u]] |= 1 << p[v]
                adj[g][p[v]] |= 1 << p[u]
            rep = np.zeros(P, np.int64)
            pair_orbits(n, adj[g], perms, pidx, rep)
            keep[k] = (g, rep)
    A = np.array([adj[g] for g, _ in keep])
    Cn, S, WS, W, bad, ns = solve_all(n, A, {"cut": 1, "volt": 2}.get(mutant, 0))
    say("solved", int(ns.sum()), "networks; overflow/pivot alarms", bad.sum(0).tolist())
    if bad.any() and not mutant:
        raise RuntimeError("overflow alarm")
    base, C, single, wd, ws, graph_of, raw, col = [], [], [], [], [], [], [], []
    edges = [edges_of(n, a) for a in A]
    for g in range(len(A)):
        b = baselines(n, A[g], mutant)
        m = len(edges[g])
        rep = keep[g][1]
        for q in range(P):
            i = len(C)
            base.append(b[q])
            C.append(tuple(Cn[g, q].tolist()))
            ls = S[g, q, :m].tolist()
            # reduced fractions, so equal multisets <=> equal lists after any fixed total order
            single.append(tuple(sorted(map(tuple, ls))))
            wd.append(F(*W[g, q].tolist()))
            ws.append(F(*WS[g, q].tolist()))
            graph_of.append(g)
            raw.append(i)
            if rep[q] == q:
                col.append(i)
    out = {"raw": summarise(raw, base, C, single, wd, graph_of), "collapsed": summarise(col, base, C, single, wd, graph_of)}
    say("grouped")
    lines = sorted(f"{len(edges[i // P])} {C[i][0]}/{C[i][1]} {ws[i].numerator}/{ws[i].denominator} "
                   f"{wd[i].numerator}/{wd[i].denominator}" for i in raw)
    return dict(n=n, chk=chk, A=A, edges=edges, ports=ports, P=P, base=base, C=C, S=S, single=single, wd=wd, ws=ws,
                raw=raw, col=col, out=out, lines=lines, nsolve=int(ns.sum()), seconds=time.time() - t0)


# ---------------------------------------------------------------- naive second path (python Fractions, literal definition)
def lit_C(n, edges, s, t):
    """1 volt at s, 0 volt at t, Kirchhoff's current law at every other node joined to the ports"""
    nb = [[] for _ in range(n)]
    for u, v in edges:
        nb[u].append(v)
        nb[v].append(u)
    seen, todo = {s}, [s]
    while todo:
        for w in nb[todo.pop()]:
            if w not in seen:
                seen.add(w)
                todo.append(w)
    if t not in seen:
        return F(0)
    free = [v for v in sorted(seen) if v not in (s, t)]
    pos = {v: i for i, v in enumerate(free)}
    M = []
    for v in free:
        row = [F(0)] * (len(free) + 1)
        row[pos[v]] = F(len(nb[v]))
        for w in nb[v]:
            if w in pos:
                row[pos[w]] -= 1
            elif w == s:
                row[-1] += 1
        M.append(row)
    k = len(free)
    for i in range(k):
        r = next(x for x in range(i, k) if M[x][i] != 0)
        M[i], M[r] = M[r], M[i]
        for x in range(i + 1, k):
            if M[x][i] != 0:
                f = M[x][i] / M[i][i]
                M[x] = [a - f * b if b else a for a, b in zip(M[x], M[i])]
    V = {s: F(1), t: F(0)}
    for i in range(k - 1, -1, -1):
        V[free[i]] = (M[i][-1] - sum(M[i][j] * V[free[j]] for j in range(i + 1, k) if M[i][j])) / M[i][i]
    return sum(1 - V[w] for w in nb[s])


def lit_config(n, edges, s, t):
    C = lit_C(n, edges, s, t)
    sing = [1 - lit_C(n, edges[:e] + edges[e + 1:], s, t) / C for e in range(len(edges))]
    dbl = {(e, f): 1 - lit_C(n, [x for i, x in enumerate(edges) if i not in (e, f)], s, t) / C
           for e, f in itertools.combinations(range(len(edges)), 2)}
    return C, sing, dbl


def lit_base(n, edges, s, t):
    L = [[0] * n for _ in range(n)]
    for u, v in edges:
        L[u][u] += 1
        L[v][v] += 1
        L[u][v] -= 1
        L[v][u] -= 1
    M = [r[:] for r in L]
    tr, x, y, z = [], [], [], []
    for k in range(8):
        if k:
            M = [[sum(M[i][h] * L[h][j] for h in range(n)) for j in range(n)] for i in range(n)]
        tr.append(sum(M[i][i] for i in range(n)))
        x.append(M[s][s])
        y.append(M[t][t])
        z.append(M[s][t])
    return sorted(L[i][i] for i in range(n)), tr, {(tuple(x), tuple(y), tuple(z)), (tuple(y), tuple(x), tuple(z))}


def naive(n):
    """labelled enumeration of all graphs, classes by orbit marking, literal losses, own grouping"""
    pr = ports_of(n)
    ix = {p: i for i, p in enumerate(pr)}
    maps = [[1 << ix[tuple(sorted((p[a], p[b])))] for a, b in pr] for p in itertools.permutations(range(n))]
    seen = bytearray(1 << len(pr))
    labelled2, reps = 0, []

    def conn(vs, es):
        vs = set(vs)
        got, todo = set(), [min(vs)]
        while todo:
            v = todo.pop()
            if v in got:
                continue
            got.add(v)
            todo += [b if a == v else a for a, b in es if v in (a, b) and a in vs and b in vs]
        return got == vs
    for c in range(1 << len(pr)):
        if seen[c]:
            continue
        bits = [i for i in range(len(pr)) if c >> i & 1]
        orb = set()
        for mp in maps:
            x = 0
            for i in bits:
                x |= mp[i]
            orb.add(x)
        for x in orb:
            seen[x] = 1
        es = [pr[i] for i in bits]
        if conn(range(n), es) and all(conn([u for u in range(n) if u != v], es) for v in range(n)):
            labelled2 += len(orb)
            reps.append(es)
    lines, cfg = [], []
    for gi, es in enumerate(reps):
        for s, t in pr:
            C, sing, dbl = lit_config(n, es, s, t)
            wd = max(dbl.values())
            fr = lambda x: f"{x.numerator}/{x.denominator}"
            lines.append(f"{len(es)} {fr(C)} {fr(max(sing))} {fr(wd)}")
            d, tr, bl = lit_base(n, es, s, t)
            cfg.append((repr((d, tr, sorted(bl))), C, sorted(sing), wd, gi))
    ans = {}
    for name, f in (("with_single_list", lambda c: (c[0], c[1], c[2])), ("baseline_and_C_only", lambda c: (c[0], c[1]))):
        srt = sorted(cfg, key=f)
        gr = [list(g) for _, g in itertools.groupby(srt, key=f)]
        inn = [[c for c in g if c[3] < 1] for g in gr]
        dif = lambda g: len({c[3] for c in g}) > 1
        two = lambda g: len({c[4] for c in g}) > 1
        gap = lambda gs: max([max(c[3] for c in g) - min(c[3] for c in g) for g in gs if g] + [F(0)])
        ans[name] = dict(groups=len(gr), stratum_I_groups=sum(map(bool, inn)), ambiguous_all=sum(map(dif, gr)),
                         ambiguous_stratum_I=sum(map(dif, inn)), groups_on_two_graphs_all=sum(map(two, gr)),
                         groups_on_two_graphs_stratum_I=sum(map(two, inn)),
                         ambiguous_on_two_graphs_all=sum(two(g) and dif(g) for g in gr),
                         ambiguous_on_two_graphs_stratum_I=sum(two(g) and dif(g) for g in inn),
                         gap_all=gap(gr), gap_stratum_I=gap(inn))
    return dict(graphs=len(reps), labelled=labelled2, lines=sorted(lines), ans=ans)


def same_as_naive(n, nv, mutant=""):
    r = pipeline(n, mutant)
    ok = r["chk"]["ok"] and r["chk"]["two_connected"] == nv["graphs"] and r["lines"] == nv["lines"]
    for name, a in nv["ans"].items():
        for k, v in a.items():
            for cnt in ("raw", "collapsed"):
                ok = ok and r["out"][cnt][name]["counts"][k] == v
    return ok


# ---------------------------------------------------------------- tests
def tests():
    T = []

    def add(name, expected, got):
        T.append(dict(name=name, expected=str(expected), got=str(got)))
        print("PASS" if str(expected) == str(got) else "FAIL ****", name, "| expected", expected, "| got", got, flush=True)

    def fast(n, es, mutant=0):
        a = np.zeros((1, n), np.int64)
        for u, v in es:
            a[0, u] |= 1 << v
            a[0, v] |= 1 << u
        C, S, WS, W, bad, _ = solve_all(n, a, mutant)
        ix = ports_of(n)
        return lambda s, t: (str(F(*C[0, ix.index((s, t))].tolist())), str(F(*WS[0, ix.index((s, t))].tolist())),
                             str(F(*W[0, ix.index((s, t))].tolist())))
    c4 = [(0, 1), (1, 2), (2, 3), (0, 3)]
    add("4-cycle, neighbouring ports, by hand (C, worst single, worst double)", ("4/3", "3/4", "1"), fast(4, c4)(0, 1))
    add("4-cycle, opposite ports, by hand", ("1", "1/2", "1"), fast(4, c4)(0, 2))
    k4 = ports_of(4)
    # K4: C=2. Without port edge st: C=1, loss 1/2. Without st and sa: 1 ohm (sb) then 1 + 1/2 siemens
    # (bt beside b-a-t): R = 1 + 2/3, C = 3/5, loss 7/10. Without sa and sb: C=1, loss 1/2.
    add("K4 by hand", ("2", "1/2", "7/10"), fast(4, k4)(0, 1))
    k8 = fast(8, ports_of(8))(2, 5)
    add("K8 by hand: C = n/2 = 4, port edge carries 1 A of 4 A so worst single 1/4", ("4", "1/4"), k8[:2])
    add("Burnside numbers of graphs n=1..5, small ones by hand (1,2,4,11,34)", [1, 2, 4, 11, 34], [burnside(k)[0] for k in range(1, 6)])
    nv = {}
    for n in (4, 5, 6):
        nv[n] = naive(n)
        add(f"n={n}: labelled two-connected graphs, series vs counting all 2^{comb(n,2)}", nv[n]["labelled"], labelled_blocks(n))
        add(f"n={n}: whole pipeline = naive literal pipeline (graphs, all lines, all counts, gaps)", True, same_as_naive(n, nv[n]))
    add("n=6 with random vertex names: still equal to the naive pipeline", True, same_as_naive(6, nv[6], "relabel"))
    print("   naive n=6:", nv[6]["graphs"], nv[6]["ans"])
    for mu, what in (("cut", "cut pairs forgotten"), ("volt", "one voltage term dropped"), ("gen", "generator skips joining the new node to nearly all others"),
                     ("swap", "port exchange not normalised (random vertex names)")):
        add(f"MUTANT must fail at n=6: {what}", False, same_as_naive(6, nv[6], mu))
    add("MUTANT 'cut' on the 4-cycle must not give 1", True, fast(4, c4, 1)(0, 1)[2] != "1")
    # K8 minus nothing / random 8-node graphs against the literal solver
    rng = random.Random(20261223)
    codes, _ = all_graphs(8)
    badc = n_done = 0
    while n_done < 60:
        a = np.zeros(8, np.int64)
        code_to_adj(8, int(rng.choice(codes.tolist())), a)
        if not two_connected(8, a):
            continue
        es = edges_of(8, a)
        s, t = sorted(rng.sample(range(8), 2))
        C, si, db = lit_config(8, es, s, t)
        badc += fast(8, es)(s, t) != (str(C), str(max(si)), str(max(db.values())))
        n_done += 1
    add("60 random 8-node configurations, C and both worst losses, literal solver: disagreements", 0, badc)
    return T


# ---------------------------------------------------------------- reporting
def describe(r, i):
    g, q = divmod(i, r["P"])
    es = r["edges"][g]
    s, t = r["ports"][q]
    C, si, db = lit_config(r["n"], es, s, t)                    # independent recomputation in python Fractions
    assert C == F(*r["C"][i]) and max(si) == r["ws"][i] and max(db.values()) == r["wd"][i]
    assert [(x.numerator, x.denominator) for x in si] == [tuple(x) for x in r["S"][g, q, :len(es)].tolist()]
    return dict(graph_number=g, edges=[list(e) for e in es], ports=[s, t], m=len(es), C=str(C),
                worst_single=str(max(si)), worst_double=str(max(db.values())),
                single_list_sorted=[str(x) for x in sorted(si)],
                single_losses=[[list(es[e]), str(x)] for e, x in enumerate(si)],
                double_losses=[[list(es[e]), list(es[f]), str(x)] for (e, f), x in db.items()]), (C, sorted(si))


def confirmed_pair(r, pick, need_single=True):
    if pick is None:
        return None
    _, lo, hi = pick
    (a, ka), (b, kb) = describe(r, lo), describe(r, hi)
    ba = lit_base(8, [tuple(e) for e in a["edges"]], *a["ports"])
    bb = lit_base(8, [tuple(e) for e in b["edges"]], *b["ports"])
    assert ba == bb and ka[0] == kb[0] and (ka[1] == kb[1] or not need_single)
    gap = F(b["worst_double"]) - F(a["worst_double"])
    return dict(gap=str(gap), same_graph=a["graph_number"] == b["graph_number"], confirmed_with_fractions=True,
                degree_list=ba[0], laplacian_traces=ba[1], port_blocks_ss_tt_st=[list(map(list, x)) for x in sorted(ba[2])],
                low=a, high=b)


def full():
    r = pipeline(8, verbose=True)
    assert r["chk"]["ok"], r["chk"]
    data = ("\n".join(r["lines"]) + "\n").encode()
    with open(os.path.join(HERE, "configs_raw.txt"), "wb") as fh:
        fh.write(data)
    sha = hashlib.sha256(data).hexdigest()
    js = dict(specification="definitions.txt", generation_checks=r["chk"], networks_solved=r["nsolve"],
              residues_used=False, configs_raw_sha256=sha, configs_raw_lines=len(r["lines"]))
    strI = {"raw": r["raw"], "collapsed": r["col"]}
    for cnt in ("raw", "collapsed"):
        d = {"configurations": len(strI[cnt]), "configurations_stratum_I": sum(r["wd"][i] < 1 for i in strI[cnt])}
        for name, x in r["out"][cnt].items():
            d[name] = {k: (str(v) if isinstance(v, F) else v) for k, v in x["counts"].items()}
        w, o = d["with_single_list"], d["baseline_and_C_only"]
        d["answers"] = {
            "Q1": {"stratum_I": w["ambiguous_stratum_I"], "all": w["ambiguous_all"]},
            "Q2": {"largest_gap_stratum_I": w["gap_stratum_I"], "largest_gap_all": w["gap_all"]},
            "Q3": {"stratum_I": o["ambiguous_stratum_I"], "all": o["ambiguous_all"],
                   "largest_gap_stratum_I": o["gap_stratum_I"], "largest_gap_all": o["gap_all"]},
            "Q4": {"groups_on_two_graphs": w["groups_on_two_graphs_all"], "Q1_groups_on_two_graphs": w["ambiguous_on_two_graphs_all"],
                   "stratum_I_groups_on_two_graphs": w["groups_on_two_graphs_stratum_I"],
                   "stratum_I_Q1_groups_on_two_graphs": w["ambiguous_on_two_graphs_stratum_I"]}}
        js[cnt] = d
        js["Q2_pairs_" + cnt] = {lab: confirmed_pair(r, r["out"][cnt]["with_single_list"]["pick"][lab]) for lab in ("stratum_I", "all")}
        js["Q3_pairs_" + cnt] = {lab: confirmed_pair(r, r["out"][cnt]["baseline_and_C_only"]["pick"][lab], False) for lab in ("stratum_I", "all")}
    info, lst = audit_zero(r)
    w = js["collapsed"]["with_single_list"]
    assert (info["multi_member_groups"], info["on_two_graphs"], info["different_worst_double"]) == (
        w["groups_with_two_or_more_configurations"], w["groups_on_two_graphs_all"], w["ambiguous_all"])
    js["second_path_collapsed"] = info
    js["groups_with_inequivalent_members"] = lst
    js["Q2_note"] = "null = no such pair exists: no group of Q1 is ambiguous, the largest gap is 0" if w["ambiguous_all"] == 0 else ""
    js["seconds"] = round(r["seconds"], 1)
    return r, js


def audit_zero(r):
    """second path to Q1/Q4: group by C and single list alone (no baseline), then compare baselines
    computed again in python integers from the definition; every configuration that shares a group
    with a non-equivalent one is recomputed completely by the literal solver"""
    pre = {}
    for i in r["col"]:
        pre.setdefault((r["C"][i], r["single"][i]), []).append(i)
    info = dict(groups_by_C_and_single_list_only=len(pre), of_these_with_different_worst_doubles=0,
                multi_member_groups=0, on_two_graphs=0, different_worst_double=0, different_full_double_list=0,
                literal_recomputations=0)
    lst = []
    for mem in pre.values():
        if len(mem) < 2:
            continue
        info["of_these_with_different_worst_doubles"] += len({r["wd"][i] for i in mem}) > 1
        cls = []
        for i in mem:
            g, q = divmod(i, r["P"])
            b = lit_base(r["n"], r["edges"][g], *r["ports"][q])
            for c in cls:
                if c[0] == b:
                    c[1].append(i)
                    break
            else:
                cls.append((b, [i]))
        for _, mm in cls:
            if len(mm) < 2:
                continue
            info["multi_member_groups"] += 1
            info["on_two_graphs"] += len({i // r["P"] for i in mm}) > 1
            full_ = []
            for i in mm:
                d, (C, si) = describe(r, i)
                info["literal_recomputations"] += 1
                full_.append((C, si, F(d["worst_double"]), sorted(F(x[2]) for x in d["double_losses"])))
            assert all(x[:2] == full_[0][:2] for x in full_)
            info["different_worst_double"] += len({x[2] for x in full_}) > 1
            info["different_full_double_list"] += any(x[3] != full_[0][3] for x in full_)
            lst.append(dict(m=len(r["edges"][mm[0] // r["P"]]), C=str(full_[0][0]), worst_double=str(full_[0][2]),
                            members=[dict(edges=r["edges"][i // r["P"]], ports=r["ports"][i % r["P"]]) for i in mm]))
    return info, lst


def write(js):
    with open(os.path.join(HERE, "nets_result.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(js, fh, indent=1)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "full"
    t0 = time.time()
    if mode == "test":
        T = tests()
        json.dump(T, open(os.path.join(HERE, "tests.json"), "w"), indent=1)
        print("all as expected:", all(t["expected"] == t["got"] for t in T))
    elif mode == "deep":
        nv = naive(7)
        print("naive n=7", nv["graphs"], nv["labelled"], labelled_blocks(7), nv["ans"], flush=True)
        print("pipeline n=7 equals naive n=7:", same_as_naive(7, nv))
    elif mode in ("full", "confirm"):
        r, js = full()
        if mode == "full":
            write(js)
        for cnt in ("raw", "collapsed"):
            print(cnt, json.dumps(js[cnt], indent=1))
            for q in ("Q2", "Q3"):
                for lab in ("stratum_I", "all"):
                    p = js[f"{q}_pairs_{cnt}"][lab]
                    print(q, cnt, lab, p and (p["gap"], "same graph", p["same_graph"], *[(x["m"], x["edges"], x["ports"], x["C"], x["worst_single"], x["worst_double"]) for x in (p["low"], p["high"])]))
        print("sha", js["configs_raw_sha256"], js["configs_raw_lines"])
        print("second path", js["second_path_collapsed"])
        if mode == "confirm":
            x = pipeline(8, "relabel")
            print("random vertex names: lines equal", x["lines"] == r["lines"], "| counts equal",
                  all(x["out"][c][k]["counts"] == r["out"][c][k]["counts"] for c in x["out"] for k in x["out"][c]), flush=True)
            amb = r["out"]["collapsed"]["baseline_and_C_only"]["amb"]
            todo = sorted(set(amb["all"]) | set(amb["stratum_I"]))
            done = 0
            for lo, hi in todo:
                if time.time() - t0 > 440:
                    break
                confirmed_pair(r, (None, lo, hi), False)
                done += 1
            print(f"Q3 groups: extreme pairs confirmed with the literal solver: {done} of {len(todo)}", flush=True)
            rng, k = random.Random(1), 0
            while time.time() - t0 < 530:
                describe(r, rng.choice(r["raw"]))
                k += 1
            print("further random configurations recomputed literally, all equal:", k)
    print("seconds", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
