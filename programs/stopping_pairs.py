# AI-generated (models: Claude Opus 5.6 and Claude Opus 5.5, by Anthropic), not checked by a person. The runs in stopping_pairs.txt were made with this
# file before its first line named the second model and before its line endings were changed; nothing else differs.
"""Stopping pairs (THEOREM.md, "A single pair is enough"): two networks of equal wires and a one-to-one match of their wires such that every set of at most k
cuts leaves the same conductance in both, while some k + 1 cuts stop the first network completely and no k + 1 cuts stop the second.

    python stopping_pairs.py example      two such pairs with ten wires for k = 1, checked in fractions; about a second (needs numpy and numba, like the rest)
    python stopping_pairs.py K M N        every network with M wires and 3 to N points, the terminals included, for k = K (1 or 2); seconds to minutes

Networks: wires of conductance 1, several between two points allowed, none between the two terminals, and no part that hangs on a single point. The two networks
of a pair have the same number of wires and may have different numbers of points. Every network that survives any k cuts is filed under a fingerprint of its
conductance, the sorted conductances after each single cut and, for k = 2, after each pair of cuts, all exact fractions from numbers of spanning trees (networks
with equal values always share a fingerprint). A stopping pair can only sit in a group that holds a network that some k + 1 cuts stop and one that no k + 1 cuts
stop. Every such pair of networks is then searched for a match, wire by wire, with conductances computed a second way (node equations in fractions).
stopping_pairs.txt lists the runs; README.md says why the two conditions on networks lose nothing up to ten wires (hanging_parts.py).
"""
import sys, itertools, collections, time
from fractions import Fraction as F
import numpy as np, numba as nb

K = int(sys.argv[1]) if len(sys.argv) > 3 else 1


@nb.njit(cache=True)
def mix(a, b):
    h = np.uint64(a) * np.uint64(11400714819323198485) + np.uint64(b) * np.uint64(14029467366897019727)
    h ^= h >> np.uint64(29); h *= np.uint64(1609587929392839161); h ^= h >> np.uint64(32)
    return h


@nb.njit(cache=True)
def det(M0, k):
    """determinant of the k x k integer matrix (Bareiss, exact)"""
    if k == 0:
        return 1
    M = M0[:k, :k].copy(); sign = 1; prev = 1
    for i in range(k - 1):
        if M[i, i] == 0:
            p = -1
            for r in range(i + 1, k):
                if M[r, i] != 0:
                    p = r; break
            if p < 0:
                return 0
            for c in range(k):
                t = M[i, c]; M[i, c] = M[p, c]; M[p, c] = t
            sign = -sign
        for r in range(i + 1, k):
            for c in range(i + 1, k):
                M[r, c] = (M[r, c] * M[i, i] - M[r, i] * M[i, c]) // prev
        prev = M[i, i]
    return sign * M[k - 1, k - 1]


@nb.njit(cache=True)
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


@nb.njit(cache=True)
def reach(ea, eb, m, n, S):
    adj = np.zeros(n, np.int64)
    for e in range(m):
        if not (S >> e) & 1:
            adj[ea[e]] |= 1 << eb[e]; adj[eb[e]] |= 1 << ea[e]
    seen = 1; todo = 1
    while todo:
        x = 0
        while not (todo >> x) & 1:
            x += 1
        todo &= ~(1 << x)
        new = adj[x] & ~seen
        seen |= new; todo |= new
    return seen


@nb.njit(cache=True)
def cond(ea, eb, m, n, S):
    """conductance between points 0 and 1 with the wires in S taken out, as a reduced fraction (numerator, denominator)"""
    seen = reach(ea, eb, m, n, S)
    if not (seen >> 1) & 1:
        return 0, 1
    idx = np.full(n, -1, np.int64); k = 0
    for x in range(1, n):
        if (seen >> x) & 1:
            idx[x] = k; k += 1                     # point 1 gets index 0
    L = np.zeros((k, k), np.int64)
    for e in range(m):
        if not (S >> e) & 1:
            a, b = ea[e], eb[e]
            if not (seen >> a) & 1:
                continue
            ia, ib = idx[a], idx[b]
            if ia >= 0:
                L[ia, ia] += 1
            if ib >= 0:
                L[ib, ib] += 1
            if ia >= 0 and ib >= 0:
                L[ia, ib] -= 1; L[ib, ia] -= 1
    d1 = det(L, k)                                  # spanning trees
    d2 = det(L[1:, 1:].copy(), k - 1)               # spanning forests that separate 0 and 1
    g = gcd(d1, d2)
    return d1 // g, d2 // g


@nb.njit(cache=True)
def connected(adj, n, skip, joined):
    seen = 1 << (0 if skip != 0 else 1); todo = seen
    full = ((1 << n) - 1) & ~(1 << skip) if skip >= 0 else (1 << n) - 1
    while todo:
        x = 0
        while not (todo >> x) & 1:
            x += 1
        todo &= ~(1 << x)
        near = adj[x]
        if joined and x == 0:
            near |= 2
        if joined and x == 1:
            near |= 1
        if skip >= 0:
            near &= ~(1 << skip)
        new = near & ~seen
        seen |= new; todo |= new
    return (seen & full) == full


@nb.njit(cache=True)
def run(first, m, PAIRS, n, K, out, sig, strong):
    """every multiplicity vector with mult[0] = first that passes the filters and survives any K cuts; signature and 'no K + 1 cuts stop it'"""
    P = len(PAIRS); mult = np.zeros(P, np.int64); mult[0] = first; mult[1] = m - first
    count = 0; seen = 0
    adj = np.zeros(n, np.int64); deg = np.zeros(n, np.int64)
    ea = np.zeros(m, np.int64); eb = np.zeros(m, np.int64)
    single = np.zeros(m, np.uint64); double = np.zeros(m * (m - 1) // 2, np.uint64)
    while True:
        deg[:] = 0; adj[:] = 0
        for p in range(P):
            if mult[p]:
                a, b = PAIRS[p]
                deg[a] += mult[p]; deg[b] += mult[p]; adj[a] |= 1 << b; adj[b] |= 1 << a
        ok = deg[0] >= deg[1] and deg[1] >= K + 1
        for x in range(2, n):
            if deg[x] < 2 or (x > 2 and deg[x] > deg[x - 1]):
                ok = False
        if ok:
            ok = connected(adj, n, -1, True)
            x = 0
            while ok and x < n:
                ok = connected(adj, n, x, x > 1); x += 1
        if ok:
            seen += 1
            w = 0
            for p in range(P):
                for r in range(mult[p]):
                    ea[w] = PAIRS[p][0]; eb[w] = PAIRS[p][1]; w += 1
            c0n, c0d = cond(ea, eb, m, n, 0)
            alive = True
            for e in range(m):
                a, b = cond(ea, eb, m, n, 1 << e)
                if a == 0:
                    alive = False
                single[e] = mix(a, b)
            q = 0
            if K == 2 and alive:
                for e in range(m):
                    for f in range(e + 1, m):
                        a, b = cond(ea, eb, m, n, (1 << e) | (1 << f))
                        if a == 0:
                            alive = False
                        double[q] = mix(a, b); q += 1
            if alive:
                # does some set of K + 1 cuts stop it?
                stopped = False
                if K == 1:
                    for e in range(m):
                        for f in range(e + 1, m):
                            if not (reach(ea, eb, m, n, (1 << e) | (1 << f)) >> 1) & 1:
                                stopped = True
                else:
                    for e in range(m):
                        for f in range(e + 1, m):
                            for g in range(f + 1, m):
                                if not (reach(ea, eb, m, n, (1 << e) | (1 << f) | (1 << g)) >> 1) & 1:
                                    stopped = True
                H = mix(c0n, c0d) ^ np.uint64(m)
                s1 = np.sort(single)
                for i in range(m):
                    H = mix(H, s1[i])
                if K == 2:
                    s2 = np.sort(double[:q])
                    for i in range(q):
                        H = mix(H, s2[i] + np.uint64(7))
                if count < len(sig):
                    sig[count] = H; out[count] = mult; strong[count] = not stopped
                count += 1
        # next composition of m - first over places 1..P-1
        last = mult[P - 1]; mult[P - 1] = 0
        i = P - 2
        while i >= 1 and mult[i] == 0:
            i -= 1
        if i < 1:
            break
        mult[i] -= 1; mult[i + 1] = last + 1
    return count, seen


# ---- second method, for the groups that matter: node equations in fractions
def wires_of(n, mult):
    PAIRS = [(a, b) for a, b in itertools.combinations(range(n), 2) if (a, b) != (0, 1)]
    return [PAIRS[p] for p in range(len(PAIRS)) for _ in range(int(mult[p]))]


def conductance(n, wires, gone):
    nb_ = collections.defaultdict(list)
    for i, (a, b) in enumerate(wires):
        if i not in gone:
            nb_[a].append(b); nb_[b].append(a)
    comp, todo = {0}, [0]
    while todo:
        x = todo.pop()
        for y in nb_[x]:
            if y not in comp:
                comp.add(y); todo.append(y)
    if 1 not in comp:
        return F(0)
    inner = sorted(comp - {0, 1}); ix = {x: i for i, x in enumerate(inner)}
    k = len(inner)
    A = [[F(0)] * (k + 1) for _ in range(k)]          # Kirchhoff at every inner point, terminal 0 at 1 volt, terminal 1 at 0
    for i, (a, b) in enumerate(wires):
        if i in gone or a not in comp:
            continue
        for x, y in ((a, b), (b, a)):
            if x in ix:
                A[ix[x]][ix[x]] += 1
                if y in ix:
                    A[ix[x]][ix[y]] -= 1
                elif y == 0:
                    A[ix[x]][k] += 1
    for c in range(k):                                # Gauss-Jordan in fractions
        p = next(r for r in range(c, k) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        for r in range(k):
            if r != c and A[r][c] != 0:
                t = A[r][c] / A[c][c]
                A[r] = [x - t * y for x, y in zip(A[r], A[c])]
    u = {0: F(1), 1: F(0)}
    for x in inner:
        u[x] = A[ix[x]][k] / A[ix[x]][ix[x]]
    return sum(u[0] - u[b if a == 0 else a] for (a, b) in [w for i, w in enumerate(wires) if i not in gone] if 0 in (a, b) and a in comp)


def table(n, wires):
    M = len(wires)
    c0 = conductance(n, wires, set())
    one = [conductance(n, wires, {e}) for e in range(M)]
    two = {(e, f): conductance(n, wires, {e, f}) for e, f in itertools.combinations(range(M), 2)} if K == 2 else {}
    return c0, one, two


def matches(A, B, limit=10 ** 6):
    """matches of the wires of A with those of B that keep the conductance after every set of at most K cuts; stops at the first one"""
    (c0a, oa, ta), (c0b, ob, tb) = A, B
    if c0a != c0b or sorted(oa) != sorted(ob):
        return None, 0
    M = len(oa); order = sorted(range(M), key=lambda i: (oa.count(oa[i]), i)); f = [-1] * M; used = [False] * M; tried = [0]
    def two(t, i, j):
        return t[(i, j) if i < j else (j, i)]
    def go(d):
        if d == M:
            return True
        tried[0] += 1
        if tried[0] > limit:
            raise TimeoutError
        i = order[d]
        for j in range(M):
            if not used[j] and oa[i] == ob[j] and (K == 1 or all(two(ta, i, k) == two(tb, j, f[k]) for k in order[:d])):
                used[j] = True; f[i] = j
                if go(d + 1):
                    return True
                used[j] = False; f[i] = -1
        return False
    return (list(f) if go(0) else None), tried[0]


def example():
    """k = 1, ten wires.  First pair, at most one wire between two points and eight points in each network: the first network is two rows side by side, each a
    square of four wires entered and left at opposite corners, then one wire; the second is a row of two such squares beside a row of two wires.
    Second pair, with double wires: the first is two rows, each a double wire, a single wire and a double wire; the second is a row of four double wires
    beside a row of two wires."""
    S, T = 0, 1
    pairs = [([(S, 2), (2, 3), (S, 4), (4, 3), (3, T), (S, 5), (5, 6), (S, 7), (7, 6), (6, T)],
              [(S, 2), (2, T), (S, 3), (3, 4), (S, 6), (6, 4), (4, 5), (5, T), (4, 7), (7, T)]),
             ([(S, 2), (S, 2), (2, 3), (3, T), (3, T), (S, 4), (S, 4), (4, 5), (5, T), (5, T)],
              [(S, 2), (S, 2), (2, 3), (2, 3), (3, 4), (3, 4), (4, T), (4, T), (S, 5), (5, T)])]
    for first, second in pairs:
        first, second = [tuple(sorted(w)) for w in first], [tuple(sorted(w)) for w in second]
        n = 1 + max(max(w) for w in first + second); M = len(first)
        A, B = table(n, first), table(n, second)
        f, _ = matches(A, B)
        print('conductance', A[0], B[0], '| after one cut, first:', sorted(A[1]), '| second:', sorted(B[1]))
        print('a match of the wires that keeps every single cut:', f is not None)
        two1 = {S2: conductance(n, first, set(S2)) for S2 in itertools.combinations(range(M), 2)}
        two2 = {S2: conductance(n, second, set(S2)) for S2 in itertools.combinations(range(M), 2)}
        stop1 = [S2 for S2 in two1 if two1[S2] == 0]
        print('pairs of cuts that stop the first:', [[first[i] for i in S2] for S2 in stop1], '| the second:', sum(v == 0 for v in two2.values()),
              '| worst two cuts leave the second', min(two2.values()))
        stop3 = sum(conductance(n, second, set(S3)) == 0 for S3 in itertools.combinations(range(M), 3))
        print('sets of three cuts that stop the second:', stop3)
        print()
        assert f is not None and stop1 and min(two2.values()) > 0


if __name__ == '__main__' and sys.argv[1:] == ['example']:
    example()
elif __name__ == '__main__':
    K, m, NMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    t0 = time.time(); groups = collections.defaultdict(list); total = {}
    for n in range(3, NMAX + 1):
        PAIRS = np.array([(a, b) for a, b in itertools.combinations(range(n), 2) if (a, b) != (0, 1)])
        kept = 0; seen_n = 0
        for first in range(m + 1):
            size = 200000
            while True:
                out, sig, strong = np.zeros((size, len(PAIRS)), np.int64), np.zeros(size, np.uint64), np.zeros(size, np.bool_)
                c, s = run(first, m, PAIRS, n, K, out, sig, strong)
                if c <= size:
                    break
                size = c
            seen_n += s; kept += c
            for h, x, st in zip(sig[:c], out[:c], strong[:c]):
                groups[int(h)].append((n, tuple(int(v) for v in x), bool(st)))
        total[n] = (seen_n, kept)
        print(f'n = {n}, m = {m}: {seen_n:,} networks, {kept:,} survive any {K} cuts; {time.time() - t0:.0f} s', flush=True)
    mixed = [g for g in groups.values() if any(s for _, _, s in g) and any(not s for _, _, s in g)]
    many = sum(len(g) > 1 for g in groups.values())
    print(f'{len(groups):,} groups, {many:,} with two or more networks, {len(mixed)} that hold a network some {K + 1} cuts stop and one no {K + 1} cuts stop', flush=True)
    found = cut_short = checked = 0
    for g in mixed:
        weak = [x for x in g if not x[2]]; strong_ = [x for x in g if x[2]]
        for (n1, m1, _), (n2, m2, _) in itertools.product(weak, strong_):
            w1, w2 = wires_of(n1, m1), wires_of(n2, m2)
            A, B = table(n1, w1), table(n2, w2)
            checked += 1
            try:
                f, _ = matches(A, B)
            except TimeoutError:
                cut_short += 1; continue
            if f is not None:
                ok1 = any(conductance(n1, w1, set(S)) == 0 for S in itertools.combinations(range(m), K + 1))
                ok2 = not any(conductance(n2, w2, set(S)) == 0 for S in itertools.combinations(range(m), K + 1))
                found += 1
                if found <= 5:
                    print('   FOUND', n1, w1, '|', n2, w2, '| match', f, '| first stopped:', ok1, 'second never stopped:', ok2, flush=True)
    print(f'{checked} pairs of networks checked match by match, {found} stopping pairs, {cut_short} searches cut short; {time.time() - t0:.0f} s')
