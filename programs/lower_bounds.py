# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""Exact tests of the steps behind (c) and (d) of THEOREM.md on random networks (fractions, no rounding).

One resistor r with the share th of a unit current from S to T, R with it, L without it:
    fact 1:  L <= R / (1 - th)                         fact 2:  L >= R + th^2 r / (1 - th)
Lower bound (c), for any network and any set F of k+1 wires (all wires equal to 1); R intact, R_F without F, R_e with only the wire e of F put back:
    k/(k+1) (1 - x)^2  <=  max over e of (R_e - R),    x = max over e of R_e / R_F
Lower bound (d), for any frame in which two points m, n have the same voltage, and a resistor r of it; R with r, f(t) without r and with a resistor t between m and n:
    f(t) >= R + r (1 - x)^2 / x  for every t >= 0,  if  x = R / f(t1) <= 1  for some t1 >= t
    f(infinity) >= r X^3  with  X = min( f(infinity) / f(0), R / (f(0) - R) ),  if X >= 2:  X + 1 is the largest N for which this frame can hide anything     (one frame)
    f(t1) - f(t2) <= t1 - t2,      f(t2) - f(0) >= ph^2 t2,      1 - ph <= f(t2) / f(infinity),  ph = share through t2     (two frames)
and the last step of (d), as an inequality between numbers, for N = 3 ... 2000.

usage: python lower_bounds.py        about half a minute, plain Python"""
import random
from fractions import Fraction as Fr
from itertools import combinations


def solve(wires, s, t, joined=()):
    """Resistance between s and t (None if there is no way) and the voltages for a unit current.  wires = [(a, b, conductance)]; joined = (m, n) are one point."""
    same = lambda p: joined[0] if joined and p == joined[1] else p
    s, t, wires = same(s), same(t), [(same(a), same(b), Fr(g)) for a, b, g in wires if same(a) != same(b)]
    if s == t:
        return Fr(0), {}
    near = {}
    for a, b, g in wires:
        near.setdefault(a, []).append((b, g))
        near.setdefault(b, []).append((a, g))
    seen, todo = {s}, [s]
    while todo:
        for q, _ in near.get(todo.pop(), []):
            if q not in seen:
                seen.add(q)
                todo.append(q)
    if t not in seen:
        return None, {}
    pts = sorted(seen - {t})
    at = {p: i for i, p in enumerate(pts)}
    M = [[Fr(0)] * len(pts) + [Fr(p == s)] for p in pts]
    for p in pts:
        for q, g in near[p]:
            M[at[p]][at[p]] += g
            if q != t:
                M[at[p]][at[q]] -= g
    for i in range(len(pts)):
        j = next(r for r in range(i, len(pts)) if M[r][i])
        M[i], M[j] = M[j], M[i]
        M[i] = [x / M[i][i] for x in M[i]]
        for r in range(len(pts)):
            if r != i and M[r][i]:
                M[r] = [x - M[r][i] * y for x, y in zip(M[r], M[i])]
    u = {p: M[at[p]][-1] for p in pts} | {t: Fr(0)}
    if joined:
        u[joined[1]] = u.get(joined[0])
    return u[s], u


def network(rng, n, share, equal):
    g = (lambda: Fr(1)) if equal else (lambda: Fr(rng.randint(1, 9)) * Fr(10) ** rng.randint(-3, 3))
    return [(a, b, g()) for a, b in combinations(range(n), 2) if rng.random() < share]


def facts(rng, networks):
    tried, tight = 0, [0, 0]
    while tried < networks:
        n = rng.randint(3, 7)
        w = network(rng, n, rng.choice((0.4, 0.7, 1)), rng.random() < 0.3)
        s, t = rng.sample(range(n), 2)
        R, u = solve(w, s, t)
        if R is None:
            continue
        i = rng.randrange(len(w))
        a, b, g = w[i]
        if a not in u:
            continue
        th, L = abs(u[a] - u[b]) * g, solve(w[:i] + w[i + 1:], s, t)[0]
        if L is None:
            assert th == 1, 'a wire that everything needs carries everything'
            continue
        assert th < 1 and L <= R / (1 - th) and L >= R + th * th / g / (1 - th)
        tight[0] += L == R / (1 - th)
        tight[1] += L == R + th * th / g / (1 - th)
        tried += 1
    return tried, tight


def bound_c(rng, networks):
    tried, best = 0, Fr(0)
    while tried < networks:
        n = rng.randint(4, 7)
        w = network(rng, n, rng.choice((0.5, 0.7, 1)), True)
        s, t = rng.sample(range(n), 2)
        k = rng.randint(1, 3)
        if len(w) < k + 1 or (R := solve(w, s, t)[0]) is None:
            continue
        for _ in range(4):
            F = rng.sample(w, k + 1)
            RF = solve([e for e in w if e not in F], s, t)[0]
            Re = [solve([e for e in w if e not in F or e == f], s, t)[0] for f in F]
            if None in Re:
                continue
            x = Fr(0) if RF is None else max(Re) / RF
            left, right = Fr(k, k + 1) * (1 - x) ** 2, max(Re) - R
            assert left <= right, (w, s, t, F)
            tried += 1
            if right:
                best = max(best, left / right)
    return tried, best


def balanced(rng):
    """A random frame with one conductance chosen so that two points have the same voltage."""
    while True:
        n = rng.randint(4, 7)
        w = network(rng, n, rng.choice((0.5, 0.7, 1)), rng.random() < 0.3)
        if len(w) < 3:
            continue
        s, t = rng.sample(range(n), 2)
        m, p = rng.sample(range(n), 2)
        i = rng.randrange(len(w))
        a, b, _ = w[i]
        rest = w[:i] + w[i + 1:]

        def gap(g, joined=()):
            R, u = solve(rest + ([(a, b, g)] if g else []), s, t, joined)
            return None if R is None or m not in u or p not in u or u[m] is None or u[p] is None else u[m] - u[p]
        h0, h1, h2 = gap(0), gap(1), gap(2)                                   # gap(g) = (A + B g) / (1 + D g)
        if None in (h0, h1, h2) or 2 * (h2 - h1) == 0:
            continue
        # A = h0;  h1 (1 + D) = h0 + B;  h2 (1 + 2 D) = h0 + 2 B   ->   D (2 h2 - 2 h1) = 2 h1 - h0 - h2
        D = (2 * h1 - h0 - h2) / (2 * h2 - 2 * h1)
        B = h1 * (1 + D) - h0
        if not B or -h0 / B <= 0:
            continue
        w = rest + [(a, b, -h0 / B)]
        assert gap(-h0 / B) == 0
        return w, s, t, m, p


def gate(N):
    """The frame for which (N - 1)^3 is exact: arms N (N - 2) and 1 at m, N (N - 2)(N - 1) and N - 1 at p, and the wire is the arm 1."""
    P, Q = Fr(N * (N - 2)), Fr(N - 1)
    return [('S', 'm', 1 / P), ('m', 'T', Fr(1)), ('S', 'p', 1 / (P * Q)), ('p', 'T', 1 / Q)]


def reach(w, i, s, t, m, p):
    """(X, f(infinity) / r) of a frame with m and p at the same voltage and its resistor i; None if it cannot be judged."""
    frame = w[:i] + w[i + 1:]
    R, L, f0 = solve(w, s, t)[0], solve(frame, s, t)[0], solve(frame, s, t, (m, p))[0]
    return None if None in (L, f0) or f0 == R else (min(L / f0, R / (f0 - R)), L * w[i][2])


def bound_d(rng, networks):
    tried, tight, best, large = 0, 0, Fr(0), 0
    for N in range(3, 12):
        assert reach(gate(N), 1, 'S', 'T', 'm', 'p') == (N - 1, (N - 1) ** 3)
    while tried < networks:
        w, s, t, m, p = balanced(rng)
        R, u = solve(w, s, t)
        i = rng.randrange(len(w))
        a, b, g = w[i]
        if a not in u or u[a] == u[b]:
            continue
        frame = w[:i] + w[i + 1:]
        f = lambda x: solve(frame + ([(m, p, 1 / x)] if x else []), s, t, () if x else (m, p))[0]
        L, f0 = solve(frame, s, t)[0], f(Fr(0))
        if L is None or f0 is None or L == f0:
            continue
        t2 = Fr(rng.randint(1, 9)) * Fr(10) ** rng.randint(-3, 2)
        t1 = t2 * rng.randint(2, 5000)
        f1, f2 = f(t1), f(t2)
        assert R <= f0 <= f2 <= f1 <= L
        for top in (f1, L):
            x = R / top
            assert f0 >= R + (1 - x) ** 2 / x / g
            tight += f0 == R + (1 - x) ** 2 / x / g
            best = max(best, (1 - x) ** 2 / x / g / (f0 - R) if f0 > R else 0)
        v = solve(frame + [(m, p, 1 / t2)], s, t)[1]
        ph = abs(v[m] - v[p]) / t2
        assert f1 - f2 <= t1 - t2 and f2 - f0 >= ph * ph * t2 and 1 - ph <= f2 / L
        tried += 1
        for j in range(len(w)):
            x = reach(w, j, s, t, m, p)
            if x and x[0] >= 2:
                assert x[1] >= x[0] ** 3
                large += 1
    return tried, tight, best, large


def last_step():
    """With rho = R (N-1)/(N-2)^2:  rho >= N-1  and  N (N-2)^3/(N-1)^2 < 1 + 1/rho + rho/4  give  rho > 2 (N-2)^2  (N = 3: rho >= 2), and then  N R (2N-3)/(N-1) >= 4 (N-2)^4."""
    low = None
    for N in range(3, 2001):
        N = Fr(N)
        rho = 2 * (N - 2) ** 2
        if N > 3:                                                              # 1/rho + rho/4 rises from rho = 2 on, so a smaller rho fails as well
            assert N * (N - 2) ** 3 / (N - 1) ** 2 > 1 + 1 / rho + rho / 4 and N - 1 >= 2, N
        R = rho * (N - 2) ** 2 / (N - 1)
        ratio = N * R * (2 * N - 3) / (N - 1) / (4 * (N - 2) ** 4)
        assert ratio >= 1, N
        low = ratio if low is None else min(low, ratio)
    return low


def main():
    rng = random.Random(2412)
    n, tight = facts(rng, 1500)
    print(f'facts 1 and 2: {n:,} networks with one resistor picked out, none violates them; equality in {tight[0]} and {tight[1]} cases')
    n, best = bound_c(rng, 3000)
    print(f'step behind (c): {n:,} sets of 2 to 4 wires, none violates it; the left side reaches {float(best):.3f} of the right side at most')
    n, tight, best, large = bound_d(rng, 1200)
    print(f'steps behind (d): {n:,} frames with two points at the same voltage, none violates them; equality in {tight} cases')
    print(f'   (N - 1)^3 for one frame: tried on {large:,} choices of the wire in frames that can hide a factor of 2 or more; exact for the gate with the arms N(N - 2), 1, N(N - 2)(N - 1), N - 1')
    last_step()
    print('last step of (d): true for N = 3 ... 2000')


if __name__ == '__main__':
    main()
