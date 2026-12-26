"""Do the costs of one cut and of two cuts tell a network from every other one, up to redrawing?  The search of chains.py by a second route (Statement 6 of EXCLUSIONS.md).

Networks: a core in which no two wires are twins, with a whole-number length r_e >= 1 for every core wire (a chain of r_e equal wires).
Family (MC, R): every core with at most MC wires, every row of lengths up to R.  C is the conductance between the terminals and
K_S = C - C_S the cost of cutting the set S of core wires.  A way is a path from terminal to terminal that passes no point twice.

Two facts carry the argument (they are parts of Statement 6 of EXCLUSIONS.md, proved there):
 (A) A one-to-one map of the wires of one network onto the wires of another that keeps the lengths and carries ways exactly onto ways keeps the
     conductance after every set of matched cuts.
 (B) A map that keeps the cost of every set of cuts carries ways onto ways: a set of cuts costs C exactly if it stops the network, the smallest
     such sets are the smallest cuts between the terminals, and the ways are the smallest sets that meet every one of those.
So "the same network" means here: a renumbering of the core wires that keeps lengths and carries ways onto ways (a redrawing).  By (A) a
redrawing keeps every cost; by (B) any other map that keeps the costs of one and two cuts is an exception to the open question of the note.

What is computed, exactly (whole numbers; fractions as reduced pairs):
  a  the networks of the family with current in every wire, and those with an idle wire (left out, as in chains.py)
  b  the different networks among them: a canonical form of the set of ways over all renumberings of the core wires, then the smallest row of
     lengths over the renumberings that give this form
  f  for every network a number made only from C, the lengths, the costs of single cuts and the costs of cuts of two, in a way that does not
     depend on the numbering of the wires (colour refinement, three rounds, 64 bits).  A matching that keeps one and two cuts keeps f.  So
     if f takes b different values, no two different networks of the family agree up to two cuts.  (Two networks with the same f by an
     accident of the 64 bits lower the count: that shows as a failure to be looked at, never as a pass.)
  c  the redrawings of a network onto itself, summed over the networks
  s  the maps of a network onto itself that keep lengths and the costs of one and two cuts, summed.  Every redrawing is one of them
     (asserted for each); s = c means that there is no other.
If f takes b values and s = c: every matching between two networks of the family that keeps one and two cuts is a redrawing, so it keeps every
cost.  (A matching X -> Y gives f(X) = f(Y), so Y is X redrawn; the matching followed by that redrawing is a map of X onto itself.)

The costs come from spanning trees by deletion and contraction (not the enumeration of chains.py) and are held against the node equations
in the controls.  Shared with chains.py: the list of shapes (certificates.built_by_paths) and nothing else.

usage: python same_ways.py MC R [file for the output]     (default: same_ways_MC_R.txt beside the program; (7,4) takes under a minute on one process)
       python same_ways.py controls                      (the controls alone, a few seconds)
Written by Claude Fable 5.2 (by Anthropic), an AI model.  What referees did with it is said in EXCLUSIONS.md.
"""
import sys, os, time, itertools
from fractions import Fraction as F
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import certificates as cert          # built_by_paths
import exact                         # solve(edges, removed): node equations in fractions, for the controls only

# what chains.py found for the same family: (networks with current in every wire, with an idle wire, classes, maps onto itself)
CHAINS = {(5, 4): (12308, 128, 2836, 27088), (7, 4): (1635504, 23524, 219030, 4535176)}

U = np.uint64
K_A, K_B, K_C, K_D, K_E = U(0x9E3779B97F4A7C15), U(0xD1B54A32D192ED03), U(0xA24BAED4963EE407), U(0x8CB92BA72F3D8DD7), U(0xC2B2AE3D27D4EB4F)
SEED1, SEED2, SEED3 = 0x243F6A8885A308D3, 0x13198A2E03707344, 0xA4093822299F31D0


def low_priority():
    try:
        import ctypes
        k32 = ctypes.windll.kernel32
        k32.GetCurrentProcess.restype = ctypes.c_void_p
        k32.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint]
        k32.SetPriorityClass(k32.GetCurrentProcess(), 0x40)
    except Exception:
        pass


def root(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


# ---------------------------------------------------------------------------------------------------- one core: ways, twins, forms

def ways(edges, n):
    """Every way from terminal 0 to terminal 1 that passes no point twice, as the set of its wires (a bit mask)."""
    adj = [[] for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        adj[a].append((b, i)); adj[b].append((a, i))
    out = set()

    def go(x, seen, mask):
        if x == 1:
            out.add(mask)
            return
        for y, i in adj[x]:
            if not seen >> y & 1:
                go(y, seen | 1 << y, mask | 1 << i)
    go(0, 1, 0)
    return sorted(out)


def twins_by_cuts(edges, n):
    """Pairs of wires without which the network with its terminals joined falls apart, though it holds without either alone."""
    m = len(edges)

    def whole(gone):
        parent = list(range(n)); parent[1] = 0
        for i, (a, b) in enumerate(edges):
            if i not in gone:
                ra, rb = root(parent, a), root(parent, b)
                if ra != rb:
                    parent[ra] = rb
        return len({root(parent, x) for x in range(n)}) == 1
    assert all(whole({e}) for e in range(m))
    return [(f, e) for e in range(m) for f in range(e) if not whole({e, f})]


def twins_by_ways(m, masks):
    """Pairs of wires that lie on exactly the same ways."""
    col = [tuple(w >> e & 1 for w in masks) for e in range(m)]
    return [(f, e) for e in range(m) for f in range(e) if col[e] == col[f]]


def tree_masks(nodes, wires):
    """Every spanning tree of the graph (nodes, wires = [(index, a, b)]) as a bit mask of wire indices."""
    out = []
    for combo in itertools.combinations(wires, len(nodes) - 1):
        parent = {x: x for x in nodes}
        for i, a, b in combo:
            ra, rb = root(parent, a), root(parent, b)
            if ra == rb:
                break
            parent[ra] = rb
        else:
            out.append(sum(1 << i for i, a, b in combo))
    return out


def perm_table(m):
    """All renumberings of m wires, and for each the image of every set of wires."""
    perms = list(itertools.permutations(range(m)))
    P = np.array(perms, dtype=np.int64).reshape(len(perms), m)
    bits = (np.arange(1 << m, dtype=np.int64)[:, None] >> np.arange(m, dtype=np.int64)) & 1
    tab = np.ascontiguousarray((bits @ np.left_shift(np.int64(1), P).T).T)
    return perms, tab


def form(families, tab):
    """Canonical form of one or more families of sets of wires under renumbering: the smallest (sorted images, family after family), and the
    renumberings that give it."""
    img = np.concatenate([np.sort(tab[:, np.array(sorted(fam), dtype=np.int64)], axis=1) for fam in families], axis=1)
    order = np.lexsort(img.T[::-1])
    best = img[order[0]]
    hits = np.nonzero((img == best).all(axis=1))[0]
    return tuple(len(fam) for fam in families) + tuple(best.tolist()), hits


def onto_itself(perms, hits):
    """The renumberings that carry the families onto themselves, from the ones that give the canonical form."""
    p0 = perms[hits[0]]
    m = len(p0)
    inv = [0] * m
    for e in range(m):
        inv[p0[e]] = e
    return {tuple(inv[perms[h][e]] for e in range(m)) for h in hits}


def keeps_ways(p, masks):
    def image(w):
        return sum(1 << p[e] for e in range(len(p)) if w >> e & 1)
    return {image(w) for w in masks} == set(masks)


# ---------------------------------------------------------------------------------------------------- costs, for every row of lengths at once

def tree_poly(wires, nodes, cols):
    """Sum over the spanning trees of the graph (wires = ((index, a, b), ...), `nodes` points) of the product of the lengths of the wires
    outside the tree, for every row at once; None stands for 0 (the graph is not in one piece).  By deletion and contraction: the first
    wire that joins two different points is outside the tree (its length times the sum for the graph without it) or inside (the sum for
    the graph with its two ends made one point).  A wire from a point to itself is outside every tree."""
    k = next((k for k, w in enumerate(wires) if w[1] != w[2]), None)
    if k is None:
        if nodes != 1:
            return None
        out = 1
        for i, a, b in wires:
            out = out * cols[i]
        return out
    i, a, b = wires[k]
    rest = wires[:k] + wires[k + 1:]
    outside = tree_poly(rest, nodes, cols)
    inside = tree_poly(tuple((j, a if x == b else x, a if y == b else y) for j, x, y in rest), nodes - 1, cols)
    if outside is None:
        return inside
    outside = outside * cols[i]
    return outside if inside is None else outside + inside


def conductance(edges, n, gone, cols):
    """(numerator, denominator) of the conductance without the wires `gone`, for every row; None if the terminals are apart."""
    alive = [(i, a, b) for i, (a, b) in enumerate(edges) if i not in gone]
    parent = list(range(n))
    for i, a, b in alive:
        ra, rb = root(parent, a), root(parent, b)
        if ra != rb:
            parent[ra] = rb
    r0 = root(parent, 0)
    if root(parent, 1) != r0:
        return None
    piece = [x for x in range(n) if root(parent, x) == r0]
    H = tuple((i, a, b) for i, a, b in alive if root(parent, a) == r0)
    num = tree_poly(H, len(piece), cols)
    den = tree_poly(tuple((i, 0 if a == 1 else a, 0 if b == 1 else b) for i, a, b in H), len(piece) - 1, cols)
    return num, den


def costs(edges, n, cols):
    """C and the costs of every cut of one wire and of two, as reduced pairs of int64 arrays over the rows."""
    m, N = len(edges), len(cols[0])
    full = lambda x: np.broadcast_to(np.asarray(x, dtype=np.int64), (N,)).copy()
    num0, den0 = map(full, conductance(edges, n, (), cols))
    g = np.gcd(num0, den0)
    Cn, Cd = num0 // g, den0 // g
    limit = float(1 << 62)

    def cost(gone):
        got = conductance(edges, n, gone, cols)
        if got is None:
            return Cn, Cd
        num, den = map(full, got)
        assert float(num0.max()) * float(den.max()) * 2 < limit and float(den0.max()) * float(num.max()) * 2 < limit
        kn, kd = num0 * den - num * den0, den0 * den
        assert (kn >= 0).all() and (kd > 0).all()
        g = np.gcd(kn, kd)
        return kn // g, kd // g
    K1 = [cost((e,)) for e in range(m)]
    K2 = {(f, e): cost((f, e)) for e in range(m) for f in range(e)}
    return Cn, Cd, K1, K2


def columns(m, R):
    """cols[e][k]: the length of wire e in row k; row k has the digits of k to base R, first wire first, each plus 1."""
    k = np.arange(R ** m, dtype=np.int64)
    return [(k // R ** (m - 1 - e)) % R + 1 for e in range(m)]


# ---------------------------------------------------------------------------------------------------- the number f

def mix(x):
    x = x.copy()
    x ^= x >> U(30); x *= U(0xBF58476D1CE4E5B9)
    x ^= x >> U(27); x *= U(0x94D049BB133111EB)
    x ^= x >> U(31)
    return x


def comb(h, x):
    return mix(h * K_A + np.asarray(x).astype(np.uint64) + K_B)


def colour(m, cols, Cn, Cd, K1, K2, rounds=3):
    """A number for every row that depends only on C, the lengths and the costs of one and two cuts, and not on the numbering of the wires."""
    N = len(cols[0])
    A = [comb(comb(comb(np.full(N, SEED1, dtype=np.uint64), cols[e]), K1[e][0]), K1[e][1]) for e in range(m)]
    B = {key: comb(comb(np.full(N, SEED2, dtype=np.uint64), kn), kd) for key, (kn, kd) in K2.items()}
    for _ in range(rounds):
        new = []
        for e in range(m):
            acc = np.zeros(N, dtype=np.uint64)
            for f in range(m):
                if f != e:
                    acc += mix(A[f] * K_C + B[(min(e, f), max(e, f))])
            new.append(mix(A[e] * K_D + acc))
        A = new
    acc = comb(comb(np.full(N, SEED3, dtype=np.uint64), Cn), Cd)
    for e in range(m):
        acc = acc + mix(A[e] * K_E)
    return mix(acc)


# ---------------------------------------------------------------------------------------------------- maps of a network onto itself

GRIDS = {}


def grid(R, k):
    if (R, k) not in GRIDS:
        GRIDS[(R, k)] = np.indices((R,) * k, dtype=np.int64).reshape(k, -1).T.copy()
    return GRIDS[(R, k)]


def self_maps(m, R, perms, redrawings, K1, K2, active, per_row=None, pairs=True):
    """For every renumbering p of the wires: the rows whose lengths p keeps (constant on the cycles of p), and among them those in which p
    keeps the cost of every single cut and (if pairs) of every cut of two.  Returns (all such (p, row), those with p a redrawing, the others)."""
    power = [R ** (m - 1 - e) for e in range(m)]
    total = red = 0
    strange = []
    for p in perms:
        seen, weights = [False] * m, []
        for e in range(m):
            if not seen[e]:
                w, x = 0, e
                while not seen[x]:
                    seen[x] = True; w += power[x]; x = p[x]
                weights.append(w)
        idx = grid(R, len(weights)) @ np.array(weights, dtype=np.int64)
        ok0 = active[idx]
        ok = ok0.copy()
        for e in range(m):
            if p[e] != e and ok.any():
                ok &= (K1[e][0][idx] == K1[p[e]][0][idx]) & (K1[e][1][idx] == K1[p[e]][1][idx])
        if pairs and ok.any():
            for e in range(m):
                for f in range(e):
                    g, h = min(p[e], p[f]), max(p[e], p[f])
                    if (g, h) != (f, e):
                        ok &= (K2[(f, e)][0][idx] == K2[(g, h)][0][idx]) & (K2[(f, e)][1][idx] == K2[(g, h)][1][idx])
                if not ok.any():
                    break
        count = int(ok.sum())
        total += count
        if p in redrawings:
            assert pairs is False or (ok == ok0).all(), 'a redrawing changed a cost'
            red += count
        elif count:
            strange.append((p, count, idx[ok][:3].tolist()))
        if per_row is not None and count:
            np.add.at(per_row, idx[ok], 1)
    return total, red, strange


def maps_one(m, r, K1, K2, masks, pairs=True):
    """One network with costs as fractions, by brute force: the maps that keep its lengths and costs; (all, those that are not redrawings)."""
    found = other = 0
    for p in itertools.permutations(range(m)):
        if any(r[p[e]] != r[e] or K1[p[e]] != K1[e] for e in range(m)):
            continue
        if pairs and any(K2[(min(p[e], p[f]), max(p[e], p[f]))] != K2[(f, e)] for e in range(m) for f in range(e)):
            continue
        found += 1
        other += not keeps_ways(p, masks)
    return found, other


def exact_costs(edges, n, r):
    """C, K of every single core wire and of every two, from the node equations of the network with its chains written out."""
    wires, owner, nxt = [], [], n
    for e, (a, b) in enumerate(edges):
        way = [a] + list(range(nxt, nxt + r[e] - 1)) + [b]
        nxt += r[e] - 1
        for k in range(r[e]):
            wires.append((way[k], way[k + 1])); owner.append(e)
    first = [owner.index(e) for e in range(len(edges))]
    C = exact.solve(wires)[0]
    K1 = [C - exact.solve(wires, frozenset([first[e]]))[0] for e in range(len(edges))]
    K2 = {(f, e): C - exact.solve(wires, frozenset([first[f], first[e]]))[0] for e in range(len(edges)) for f in range(e)}
    return C, K1, K2


def as_arrays(C, K1, K2):
    one = lambda x: (np.array([x.numerator], dtype=np.int64), np.array([x.denominator], dtype=np.int64))
    return one(C) + ([one(x) for x in K1], {key: one(x) for key, x in K2.items()})


# ---------------------------------------------------------------------------------------------------- putting the networks together

def distinct_pairs(a, b):
    o = np.lexsort((b, a))
    a, b = a[o], b[o]
    return 1 + int(((a[1:] != a[:-1]) | (b[1:] != b[:-1])).sum()) if len(a) else 0


def clashes(netkey, f, most=10):
    """Different networks with the same f: (f, key of one network, key of another)."""
    o = np.lexsort((netkey, f))
    k, x = netkey[o], f[o]
    at = np.nonzero((x[1:] == x[:-1]) & (k[1:] != k[:-1]))[0]
    return [(int(x[i]), int(k[i]), int(k[i + 1])) for i in at[:most]], len(at)


def family(MC, R, say, levels=None):
    t0 = time.time()
    assert (2 * R) ** MC < 2 ** 30, 'sums of products could leave 64 bits'
    levels = levels or cert.built_by_paths(MC)
    base = R + 1
    BIG = base ** MC
    forms, rep, parts = {}, {}, []
    a = idle = s = c = ncores = 0
    strange_all, twin_checks, form_checks, tree_forms = [], [0, 0], [0, 0], {}
    for m in range(1, MC + 1):
        perms, tab = perm_table(m)
        cols = columns(m, R)
        N = R ** m
        todo = []
        for edges, n in levels[m]:
            masks = ways(edges, n)
            tw = twins_by_cuts(edges, n)
            twin_checks[0] += 1
            twin_checks[1] += tw == twins_by_ways(m, masks)
            if not tw:
                todo.append((edges, n, masks))
        say(f'{m} core wires: {len(levels[m])} shapes, {len(todo)} of them without twins')
        for edges, n, masks in todo:
            ncores += 1
            key, hits = form([masks], tab)
            fid = forms.setdefault((m,) + key, len(forms))
            coset = [perms[h] for h in hits]
            redraw = onto_itself(perms, hits)
            rep.setdefault(fid, (edges, n, coset[0]))
            # the same classes and the same maps from the two families of spanning trees (of the core, and of the core with its terminals joined)
            E = [(i, x, y) for i, (x, y) in enumerate(edges)]
            tkey, thits = form([tree_masks(list(range(n)), E),
                                tree_masks([x for x in range(n) if x != 1], [(i, 0 if x == 1 else x, 0 if y == 1 else y) for i, x, y in E])], tab)
            form_checks[0] += 1
            form_checks[1] += tree_forms.setdefault((m,) + tkey, fid) == fid and onto_itself(perms, thits) == redraw
            Cn, Cd, K1, K2 = costs(edges, n, cols)
            active = np.ones(N, dtype=bool)
            for e in range(m):
                active &= K1[e][0] > 0
            a += int(active.sum()); idle += int((~active).sum())
            f = colour(m, cols, Cn, Cd, K1, K2)
            code = None
            for p in coset:
                x = sum(cols[e] * base ** p[e] for e in range(m))
                code = x if code is None else np.minimum(code, x)
            total, red, strange = self_maps(m, R, perms, redraw, K1, K2, active)
            s += total; c += red
            strange_all += [(ncores, edges, p, count, rows) for p, count, rows in strange]
            code, f = code[active], f[active]
            u, first = np.unique(code, return_index=True)
            assert distinct_pairs(code, f) == len(u), 'f differs between two drawings of one network'
            parts.append((fid * BIG + u, f[first]))
            if ncores % 20 == 0:
                say(f'   core {ncores}: {a} networks so far, {s} maps onto itself, {s - c} of them no redrawing, {time.time() - t0:.0f} s')
    assert len(tree_forms) == len(forms)
    netkey = np.concatenate([p[0] for p in parts]); f = np.concatenate([p[1] for p in parts])
    b = len(np.unique(netkey))
    assert distinct_pairs(netkey, f) == b, 'f differs between two drawings of one network'
    nf = len(np.unique(f))
    found, nclash = clashes(netkey, f)
    say(f'cores: {ncores}, different ones {len(forms)} | a  networks with current in every wire: {a} | with an idle wire: {idle}')
    say(f'b  different networks among them: {b} | values of f: {nf} | different networks with the same f: {nclash}')
    for x, k1, k2 in found:
        say(f'      f {x}: form {k1 // BIG} code {k1 % BIG} and form {k2 // BIG} code {k2 % BIG} (lengths: digits to base {base}; drawing: rep)')
    say(f'c  redrawings of a network onto itself, summed: {c} | s  maps onto itself that keep lengths and the costs of one and two cuts: {s} | others: {s - c}')
    for item in strange_all[:10]:
        say(f'      core {item[0]} {item[1]}: map {item[2]} in {item[3]} rows, first rows {item[4]}')
    say(f'twins by cuts and twins by ways agree: {twin_checks[1]} of {twin_checks[0]} shapes | classes and maps from ways and from spanning trees agree: {form_checks[1]} of {form_checks[0]} cores')
    inner = twin_checks[0] == twin_checks[1] and form_checks[0] == form_checks[1]
    if (MC, R) in CHAINS:
        same = CHAINS[(MC, R)] == (a, idle, b, s)
        say(f'the numbers of chains.py for this family (networks, with an idle wire, classes, maps onto itself) {CHAINS[(MC, R)]}: equal {same}')
        inner = inner and same
    say(f'run time {time.time() - t0:.0f} s')
    return inner, nf == b and s == c, rep


# ---------------------------------------------------------------------------------------------------- controls

NINE = ([(0, 2), (2, 1), (0, 3), (0, 3), (0, 3), (3, 1), (2, 3)], 4, (3, 1, 1, 1, 1, 1, 1))       # the network with 9 wires of the note: the chain, 41, 05 three times, 51, the wire across
SQUARE = [(0, 2), (0, 3), (1, 2), (1, 3)]
EIGHT = SQUARE + [(2, 4), (2, 4), (4, 3), (4, 3)]                                                 # known_pair.py: idle wires across a balanced square
OUTSIDE = [(0, 2), (0, 3), (1, 2), (1, 3), (2, 4), (2, 5), (3, 4), (3, 5)]
FOURTEEN = (OUTSIDE + [(4, 6), (6, 5), (4, 7), (7, 5), (4, 8), (8, 5)], OUTSIDE + [(4, 5), (4, 6), (6, 7), (7, 5), (6, 8), (8, 5)])


def controls(say):
    ok = True
    # 1  costs from spanning trees against the node equations: every core with up to 4 wires and lengths up to 3, and a sample of larger ones
    levels = cert.built_by_paths(6)
    same = tried = 0
    for m in range(1, 7):
        R = 3 if m <= 4 else 2
        cols = columns(m, R)
        for number, (edges, n) in enumerate(levels[m]):
            if twins_by_cuts(edges, n):
                continue
            Cn, Cd, K1, K2 = costs(edges, n, cols)
            for k in (range(R ** m) if m <= 4 else (0, R ** m // 3, R ** m - 1)):
                r = [int(cols[e][k]) for e in range(m)]
                C, X1, X2 = exact_costs(edges, n, r)
                tried += 1
                same += (F(int(Cn[k]), int(Cd[k])) == C and all(F(int(K1[e][0][k]), int(K1[e][1][k])) == X1[e] for e in range(m))
                         and all(F(int(K2[key][0][k]), int(K2[key][1][k])) == X2[key] for key in X2))
    say(f'control 1, C and the costs of one and two cuts from spanning trees against the node equations: {same} of {tried} networks equal')
    ok &= same == tried and tried > 400
    # 2  the network with 9 wires, by hand
    edges, n, r = NINE
    cols = [np.array([x], dtype=np.int64) for x in r]
    Cn, Cd, K1, K2 = costs(edges, n, cols)
    val = lambda pair: F(int(pair[0][0]), int(pair[1][0]))
    hand = (F(int(Cn[0]), int(Cd[0])) == F(9, 8) and [val(K1[e]) for e in range(7)] == [F(1, 8), F(49, 136), F(1, 8), F(1, 8), F(1, 8), F(121, 200), F(1, 8)]
            and val(K2[(1, 6)]) == F(3, 8) and val(K2[(0, 1)]) == F(3, 8) and val(K2[(5, 6)]) == F(7, 8) and val(K2[(0, 5)]) == F(39, 56) and val(K2[(1, 5)]) == F(9, 8))
    say(f'control 2, the network with 9 wires as a core with 7 (C = 9/8, seven single cuts, five cuts of two, by hand): {hand}')
    ok &= hand
    # 3  a bridge: 4 ways, 4 redrawings onto itself
    bridge = [(0, 2), (0, 3), (2, 1), (3, 1), (2, 3)]
    masks = ways(bridge, 4)
    perms, tab = perm_table(5)
    key, hits = form([masks], tab)
    good = len(masks) == 4 and len(onto_itself(perms, hits)) == 4 and all(keeps_ways(p, masks) for p in onto_itself(perms, hits))
    say(f'control 3, a bridge has 4 ways and 4 redrawings onto itself: {good}')
    ok &= good
    # 4  what the search for other maps finds where such maps are known
    C, X1, X2 = exact_costs(EIGHT, 5, [1] * 8)
    masks = ways(EIGHT, 5)
    found, other = maps_one(8, [1] * 8, X1, X2, masks)
    perms8, tab8 = perm_table(8)
    key, hits = form([masks], tab8)
    arr = as_arrays(C, X1, X2)
    total, red, strange = self_maps(8, 1, perms8, onto_itself(perms8, hits), arr[2], arr[3], np.ones(1, dtype=bool))
    swap = (0, 1, 2, 3, 4, 6, 5, 7)
    good = other > 0 and (total, total - red) == (found, other) and any(p == swap for p, count, rows in strange)
    say(f'control 4, the 8 wires with idle wires of known_pair.py: {found} maps onto itself keep one and two cuts, {other} of them are no redrawings, '
        f'the known one among them, and the fast count says {total} and {total - red}: {good}')
    ok &= good
    # 5  single cuts alone do not do it in the network with 9 wires; cuts of two do.  And the fast count against brute force, row by row.
    edges, n, r = NINE
    masks = ways(edges, n)
    C, X1, X2 = exact_costs(edges, n, r)
    singles, pairs = maps_one(7, r, X1, X2, masks, pairs=False), maps_one(7, r, X1, X2, masks)
    R = 3
    cols = columns(7, R)
    perms7, tab7 = perm_table(7)
    key, hits = form([masks], tab7)
    Cn, Cd, K1, K2 = costs(edges, n, cols)
    active = np.ones(R ** 7, dtype=bool)
    for e in range(7):
        active &= K1[e][0] > 0
    per_row = np.zeros(R ** 7, dtype=np.int64)
    self_maps(7, R, perms7, onto_itself(perms7, hits), K1, K2, active, per_row=per_row)
    rows_ok = 0
    sample = [0, 1458, 1459, 800, 2186, 364]            # 1458 is the row (3, 1, 1, 1, 1, 1, 1)
    assert [int(cols[e][1458]) for e in range(7)] == list(r)
    for k in sample:
        rr = [int(cols[e][k]) for e in range(7)]
        Ck, Y1, Y2 = exact_costs(edges, n, rr)
        expect = maps_one(7, rr, Y1, Y2, masks)[0] if all(x > 0 for x in Y1) else 0
        rows_ok += int(per_row[k]) == expect
    good = singles[1] > 0 and pairs[1] == 0 and rows_ok == len(sample)
    say(f'control 5, the network with 9 wires: {singles[0]} maps keep lengths and single cuts, {singles[1]} of them no redrawings; with cuts of two '
        f'{pairs[0]} and {pairs[1]}; fast count against brute force in {rows_ok} of {len(sample)} rows of lengths: {good}')
    ok &= good
    # 6  f is the same for two different networks that agree up to two cuts (14 wires, idle wires), and the clash is reported
    fs = []
    for net in FOURTEEN:
        C, X1, X2 = exact_costs(net, 9, [1] * 14)
        arr = as_arrays(C, X1, X2)
        fs.append(int(colour(14, [np.ones(1, dtype=np.int64)] * 14, arr[0], arr[1], arr[2], arr[3])[0]))
    C, X1, X2 = exact_costs(FOURTEEN[0], 9, [1] * 14)
    order = list(range(14)); order[8], order[13] = order[13], order[8]; order[0], order[3] = order[3], order[0]
    shuffled = [FOURTEEN[0][i] for i in order]
    C2, Z1, Z2 = exact_costs(shuffled, 9, [1] * 14)
    arr = as_arrays(C2, Z1, Z2)
    again = int(colour(14, [np.ones(1, dtype=np.int64)] * 14, arr[0], arr[1], arr[2], arr[3])[0])
    found, nclash = clashes(np.array([5, 9, 7], dtype=np.int64), np.array([fs[0], fs[1], 12345], dtype=np.uint64))
    triples = [frozenset(t) for t in itertools.combinations(range(14), 3)]
    later = sorted(exact.solve(FOURTEEN[0], t)[0] for t in triples) != sorted(exact.solve(FOURTEEN[1], t)[0] for t in triples)
    good = fs[0] == fs[1] == again and nclash == 1 and found[0][1:] == (5, 9) and later
    say(f'control 6, the two networks with 14 wires that agree up to two cuts and differ later get the same f, also after renumbering, '
        f'and are reported as a clash (they have {len(ways(FOURTEEN[0], 9))} and {len(ways(FOURTEEN[1], 9))} ways; their lists of conductances after three cuts differ: {later}): {good}')
    ok &= good
    # 7  f does tell apart: one changed cost of two cuts changes f
    C, X1, X2 = exact_costs(*NINE)
    arr = as_arrays(C, X1, X2)
    cols = [np.array([x], dtype=np.int64) for x in NINE[2]]
    f0 = int(colour(7, cols, arr[0], arr[1], arr[2], arr[3])[0])
    X2[(2, 3)] += F(1, 1000)
    arr = as_arrays(C, X1, X2)
    good = f0 != int(colour(7, cols, arr[0], arr[1], arr[2], arr[3])[0])
    say(f'control 7, one changed cost of two cuts changes f: {good}')
    return bool(ok and good)


def main():
    low = os.environ.get('LAB_SHORT') != '1'
    if low:
        low_priority()
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)
    t0 = time.time()
    if sys.argv[1] == 'controls':
        say(f'CONTROLS HOLD: {controls(say)} | {time.time() - t0:.0f} s')
        return
    MC, R = int(sys.argv[1]), int(sys.argv[2])
    say(f'networks with at most {MC} classes of wires in a row and at most {R} wires in a class (up to {MC * R} wires)')
    held = controls(say)
    inner, verdict, rep = family(MC, R, say)
    say(f'total time {time.time() - t0:.0f} s' + ('' if low else ' (not at the lowest priority)'))
    say(f'CONTROLS HOLD: {held and inner} | EVERY MATCHING THAT KEEPS ONE AND TWO CUTS IS A REDRAWING: {verdict}')
    with open(sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, f'same_ways_{MC}_{R}.txt'), 'w', encoding='utf-8', newline='\n') as out:
        out.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
