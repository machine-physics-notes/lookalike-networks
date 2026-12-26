"""The open question of the lookalike note on networks with chains, beyond the reach of the search by number of wires.

Open question: two networks of equal wires, current in every wire, a matching of their wires that keeps the conductance C and the cost
K_S = C - C_S of every cut S of one wire and of two wires.  Does it keep the cost of every set of cuts?  (No exception up to 11 wires.)

Family searched here: all networks with at most MC classes of wires "in a row" and at most R wires in each class.  Two wires are in a
row (twins) when no current pattern can use one without the other; a network is then a CORE, in which no two wires are twins, with a
length r_e >= 1 for every core wire e, and cutting any wire of the chain e is cutting e.  So a network with chains is a core whose wire e
has resistance r_e, and its costs are those of the core:
    C_S = (sum over spanning trees T of the part that is left, of the product of r_e over its wires e not in T)
          / (the same sum for the part that is left with the two terminals joined into one point).
A matching of two networks of the family that keeps the costs of one and two cuts carries chains into chains of the same length
(K_ij = K_i = K_j holds exactly for twins), so it is a one-to-one map of the core wires that keeps r_e, K_e and K_ef.  For every network
the program finds every such map onto itself, and for every two networks every such map between them (through a canonical order of the
core wires), and asks whether the whole table of K_S, all 2^m sets, goes over into itself.

Exact throughout: integers in numpy for the sums (asserted to stay below 2^62), reduced fractions as pairs of integers, and 128-bit
digests (blake2b) only to store the canonical tables.  A digest collision could hide an exception with a chance of about 2^-128 per
pair, and can raise a false alarm, which the list at the end would show.

usage: python chains.py MC R [TMAX]        TMAX: only networks with at most TMAX wires in all (the control run: MC = R = TMAX = 7)
       writes chains_MC_R.txt beside the program; (7,4) took about three hours on one process at the lowest priority on a busy machine
Written by Claude Fable 5.2 (by Anthropic), an AI model.  What referees did with it is said in EXCLUSIONS.md.
"""
import sys, os, time, itertools, hashlib
from array import array
from fractions import Fraction as F
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import certificates as cert          # built_by_paths, canonical
import exact                         # solve(edges, removed): node equations in fractions, for the controls only

# from pairs_by_paths.txt of the public note, for 1 to 9 wires
SHAPES = {1: 1, 2: 2, 3: 4, 4: 11, 5: 30, 6: 100, 7: 349, 8: 1353, 9: 5543}            # shapes with current in every wire
GROUPS = {1: 1, 2: 2, 3: 4, 4: 10, 5: 24, 6: 68, 7: 198, 8: 643, 9: 2252}              # groups with the same conductances up to two cuts
MATCHED = {1: 1, 2: 2, 3: 4, 4: 13, 5: 42, 6: 180, 7: 817, 8: 4167, 9: 22311}          # ordered pairs of shapes with a matching


def low_priority():
    try:
        import ctypes
        k32 = ctypes.windll.kernel32
        k32.GetCurrentProcess.restype = ctypes.c_void_p
        k32.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint]
        k32.SetPriorityClass(k32.GetCurrentProcess(), 0x40)
    except Exception:
        pass


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def spanning_trees(nodes, edge_list):
    """Every spanning tree of the graph on `nodes` with the wires `edge_list` = [(index, a, b)], as a frozenset of wire indices."""
    out = []
    for combo in itertools.combinations(edge_list, len(nodes) - 1):
        parent = {v: v for v in nodes}
        for idx, a, b in combo:
            ra, rb = find(parent, a), find(parent, b)
            if ra == rb:
                break
            parent[ra] = rb
        else:
            out.append(frozenset(idx for idx, a, b in combo))
    return out


def connected_after(n, edges, gone, merge):
    """Whether the points stay in one piece without the wires `gone`; merge: the two terminals count as one point."""
    parent = list(range(n))
    if merge:
        parent[1] = 0
    for i, (a, b) in enumerate(edges):
        if i not in gone:
            ra, rb = find(parent, a), find(parent, b)
            if ra != rb:
                parent[ra] = rb
    return len({find(parent, v) for v in range(n)}) == 1


def has_twins(edges, n):
    """Two wires are twins exactly if, with the terminals joined, the network falls apart without the two (and not without one)."""
    m = len(edges)
    return any(not connected_after(n, edges, {e, f}, True) for e in range(m) for f in range(e))


def prepare(edges, n):
    """For every set S of wires: None if the cut separates the terminals, else the lists of wires outside each spanning tree of the part
    that is left (the piece that holds the terminals), once as it is and once with the terminals joined."""
    m = len(edges)
    info = []
    for S in range(1 << m):
        alive = [(i, a, b) for i, (a, b) in enumerate(edges) if not S >> i & 1]
        parent = list(range(n))
        for i, a, b in alive:
            ra, rb = find(parent, a), find(parent, b)
            if ra != rb:
                parent[ra] = rb
        if find(parent, 0) != find(parent, 1):
            info.append(None)
            continue
        root = find(parent, 0)
        nodes = [v for v in range(n) if find(parent, v) == root]
        E = [(i, a, b) for i, a, b in alive if find(parent, a) == root]
        ids = [i for i, a, b in E]
        trees = spanning_trees(nodes, E)
        joined = spanning_trees([v for v in nodes if v != 1], [(i, 0 if a == 1 else a, 0 if b == 1 else b) for i, a, b in E])
        info.append(([[i for i in ids if i not in T] for T in trees], [[i for i in ids if i not in T] for T in joined]))
    return info


def evaluate(info, rows):
    """K_S for every set S and every row of lengths, as two lists of numpy arrays (numerator, denominator), reduced."""
    N, m = rows.shape
    cols = [rows[:, e].copy() for e in range(m)]
    limit = 1 << 62

    def poly(terms):
        total = np.zeros(N, dtype=np.int64)
        for term in terms:
            p = np.ones(N, dtype=np.int64)
            for e in term:
                p = p * cols[e]
            total += p
        return total

    top = int(rows.max())
    num, den = [], []
    for item in info:
        if item is None:
            num.append(np.zeros(N, dtype=np.int64)); den.append(np.ones(N, dtype=np.int64))
        else:
            assert (len(item[0]) + len(item[1])) * top ** m < limit
            num.append(poly(item[0])); den.append(poly(item[1]))
    assert float(num[0].max()) * float(max(d.max() for d in den)) * 2 < limit and float(den[0].max()) * float(max(x.max() for x in num)) * 2 < limit
    Kn, Kd = [], []
    for S in range(len(info)):
        kn = num[0] * den[S] - num[S] * den[0]
        kd = den[0] * den[S]
        assert (kn >= 0).all() and (kd > 0).all()
        g = np.gcd(kn, kd)
        Kn.append(kn // g); Kd.append(kd // g)
    g = np.gcd(num[0], den[0])
    return Kn, Kd, num[0] // g, den[0] // g


def expand(edges, n, r):
    """The network of equal wires: core wire e as a chain of r_e wires.  Returns (wires, number of points, core wire of every wire)."""
    out, owner, nxt = [], [], n
    for e, (a, b) in enumerate(edges):
        way = [a] + list(range(nxt, nxt + r[e] - 1)) + [b]
        nxt += r[e] - 1
        for k in range(r[e]):
            out.append((way[k], way[k + 1])); owner.append(e)
    return out, nxt, owner


def bounded(m, R, total):
    """Every list of m lengths from 1 to R that add up to at most `total`."""
    if m == 0:
        yield ()
        return
    for first in range(1, min(R, total - (m - 1)) + 1):
        for rest in bounded(m - 1, R, total - first):
            yield (first,) + rest


def digest(ints):
    return hashlib.blake2b(array('q', ints).tobytes(), digest_size=16).digest()


class Book:
    """What is kept of every network: under the digest of its canonical costs up to two cuts, the digest of its canonical whole table."""
    def __init__(self):
        self.whole = {}
        self.first = {}
        self.clashes = []

    def add(self, key, value, who):
        old = self.whole.get(key)
        if old is None:
            self.whole[key] = value; self.first[key] = who
        elif old != value:
            self.clashes.append((self.first[key], who))


def walk(edges, n, rows):
    """Every network of one core, one for each row of lengths: (lengths, key, wholes, lists, tried, kept).
    key: digest of the canonical costs up to two cuts (None if a wire is idle); wholes: the digests of the whole table of K_S under
    every order of the wires that gives those canonical costs (more than one digest: a map of the network onto itself keeps one and
    two cuts and not every set); lists: C and the sorted lists of costs wire by wire; tried, kept: orders tried, orders that give
    the canonical costs."""
    m = len(edges)
    info = prepare(edges, n)
    Kn, Kd, Cn, Cd = evaluate(info, rows)
    KnL = [x.tolist() for x in Kn]; KdL = [x.tolist() for x in Kd]
    CnL, CdL = Cn.tolist(), Cd.tolist()
    R = rows.tolist()
    bit = [1 << e for e in range(m)]
    full = 1 << m
    low = [(M & -M).bit_length() - 1 for M in range(full)]                # position of the lowest wire of the set M
    for a in range(len(R)):
        r = tuple(R[a])
        k1 = [(KnL[bit[e]][a], KdL[bit[e]][a]) for e in range(m)]
        if any(x[0] == 0 for x in k1):
            yield r, None, None, None, 0, 0
            continue
        L1 = [(r[e],) + k1[e] for e in range(m)]
        P = [[(KnL[bit[e] | bit[f]][a], KdL[bit[e] | bit[f]][a]) for f in range(m)] for e in range(m)]
        L2 = [(L1[e], tuple(sorted((L1[f], P[e][f]) for f in range(m) if f != e))) for e in range(m)]
        order = sorted(range(m), key=L2.__getitem__)
        classes, start = [], 0
        for k in range(1, m + 1):
            if k == m or L2[order[k]] != L2[order[start]]:
                classes.append(order[start:k]); start = k
        if len(classes) == m:
            ways = [order]
        else:
            ways = [sum(parts, []) for parts in itertools.product(*[[list(q) for q in itertools.permutations(c)] for c in classes])]
        best, best_ways = None, []
        for w in ways:
            t2 = tuple(P[w[i]][w[j]] for i in range(m) for j in range(i + 1, m))
            if best is None or t2 < best:
                best, best_ways = t2, [w]
            elif t2 == best:
                best_ways.append(w)
        wholes = set()
        for w in best_ways:
            actual = [0] * full
            flat = []
            for M in range(1, full):
                actual[M] = actual[M & (M - 1)] | bit[w[low[M]]]
                flat.append(KnL[actual[M]][a]); flat.append(KdL[actual[M]][a])
            wholes.add(digest(flat))
        head = [m, CnL[a], CdL[a]]
        for i in best_ways[0]:
            head.extend(L1[i])
        for pair in best:
            head.extend(pair)
        yield r, digest(head), wholes, (CnL[a], CdL[a], tuple(L2[i] for i in order)), len(ways), len(best_ways)


def go_through(core_id, edges, n, rows, book, stats):
    for r, key, wholes, lists, tried, kept in walk(edges, n, rows):
        if key is None:
            stats['with an idle wire'] += 1
            continue
        stats['networks'] += 1
        if tried > 1:
            stats['networks with wires alike up to two cuts'] += 1
            stats['most orders tried for one network'] = max(stats['most orders tried for one network'], tried)
        stats['maps of a network onto itself that keep one and two cuts'] += kept
        who = (core_id, r)
        if len(wholes) > 1:
            stats['EXCEPTIONS: a network with itself'] += 1
            book.clashes.append((who, who))
        book.add(key, min(wholes), who)


def as_it_is(edges, n):
    """The record of one network of equal wires, taken wire by wire (every length 1)."""
    return next(walk(edges, n, np.ones((1, len(edges)), dtype=np.int64)))


def control_run(say, levels, cores, MC, R, TMAX):
    """All networks with at most `top` wires, twice: every shape of the list of the public note taken wire by wire, and the family of
    this program (cores with chains).  Asked for: the numbers of pairs_by_paths.txt for the first, no exception in it, and the same
    tables in the second as in the first."""
    ok = True
    top = min(TMAX, MC, R, max(SHAPES))
    lab, counts = {}, {}
    for t in range(1, top + 1):
        active, lists, classes, table, bad = 0, set(), {}, {}, 0
        for edges, n in levels[t]:
            r, key, wholes, fp, tried, kept = as_it_is(edges, n)
            if key is None:
                continue
            active += 1
            lists.add(fp)
            classes[key] = classes.get(key, 0) + 1
            bad += len(wholes) > 1 or table.setdefault(key, min(wholes)) != min(wholes)
        lab[t] = table
        counts[t] = (active, len(lists), sum(v * v for v in classes.values()), bad)
    want = {t: (SHAPES[t], GROUPS[t], MATCHED[t], 0) for t in counts}
    say(f'control run, the shapes of the public note wire by wire, by number of wires (shapes with current in every wire, groups with the same lists of costs up to two cuts, '
        f'ordered pairs of shapes with a matching, exceptions): {counts}')
    say(f'   asked for, from pairs_by_paths.txt: {want}: {counts == want}')
    ok &= counts == want
    family = {t: {} for t in lab}
    by_core = {t: set() for t in lab}
    clash = made = 0
    for edges, n in cores:
        m = len(edges)
        rows = np.array(list(bounded(m, R, top)), dtype=np.int64).reshape(-1, m)
        if not len(rows):
            continue
        for r, key, wholes, fp, tried, kept in walk(edges, n, rows):
            if key is None:
                continue
            made += 1
            t = sum(r)
            wires, points, owner = expand(edges, n, r)
            r1, key1, wholes1, fp1, tried1, kept1 = as_it_is(wires, points)
            clash += len(wholes) > 1 or len(wholes1) > 1 or family[t].setdefault(key1, min(wholes1)) != min(wholes1)
            by_core[t].add(key)
    same = {t: family[t] == lab[t] for t in lab}
    one_to_one = {t: len(by_core[t]) == len(family[t]) for t in lab}
    say(f'   the family of this program up to {top} wires: {made} networks; their tables wire by wire are those of the shapes of the note: {same}; '
        f'as many classes by cores as wire by wire: {one_to_one}; exceptions {clash}')
    ok &= all(same.values()) and all(one_to_one.values()) and clash == 0
    return ok


def controls(say):
    ok = True
    # 1. the network with 9 wires of the note, as a core with 7 wires, the chain having 3: the numbers worked out by hand there
    edges, n = [(0, 2), (2, 1), (0, 3), (0, 3), (0, 3), (3, 1), (2, 3)], 4
    rows = np.array([[3, 1, 1, 1, 1, 1, 1]], dtype=np.int64)
    Kn, Kd, Cn, Cd = evaluate(prepare(edges, n), rows)
    K = lambda *S: F(int(Kn[sum(1 << e for e in S)][0]), int(Kd[sum(1 << e for e in S)][0]))
    got = (F(int(Cn[0]), int(Cd[0])), K(0), K(1), K(2), K(5), K(6), K(1, 6), K(1, 0), K(6, 5), K(0, 5), K(1, 5))
    want = (F(9, 8), F(1, 8), F(49, 136), F(1, 8), F(121, 200), F(1, 8), F(3, 8), F(3, 8), F(7, 8), F(39, 56), F(9, 8))
    say(f'control 1, the network with 9 wires as a core with 7 (C, five single cuts, five cuts of two): {got == want}')
    ok &= got == want
    # 2. the same network and three others, every set of up to three core wires, against the node equations of the expanded network
    same = total = 0
    for edges, n, r in (([(0, 2), (2, 1), (0, 3), (0, 3), (0, 3), (3, 1), (2, 3)], 4, [3, 1, 1, 1, 1, 1, 1]),
                        ([(0, 2), (2, 1), (0, 3), (3, 1), (2, 3)], 4, [2, 3, 1, 4, 2]),
                        ([(0, 1), (0, 2), (2, 1), (0, 2)], 3, [4, 1, 2, 3]),
                        ([(0, 2), (2, 3), (3, 1), (0, 3), (2, 1), (0, 1)], 4, [1, 2, 1, 3, 2, 4])):
        m = len(edges)
        Kn, Kd, Cn, Cd = evaluate(prepare(edges, n), np.array([r], dtype=np.int64))
        wires, points, owner = expand(edges, n, r)
        C = exact.solve(wires)[0]
        total += 1; same += C == F(int(Cn[0]), int(Cd[0]))
        for size in (1, 2, 3):
            for S in itertools.combinations(range(m), size):
                cut = frozenset(owner.index(e) for e in S)                 # one wire of each chain
                mask = sum(1 << e for e in S)
                total += 1
                same += C - exact.solve(wires, cut)[0] == F(int(Kn[mask][0]), int(Kd[mask][0]))
    say(f'control 2, costs from spanning trees against the node equations of the network with its chains written out: {same} of {total} equal')
    ok &= same == total
    # 3. a made-up exception has to be noticed: the same costs up to two cuts with another whole table
    book = Book()
    book.add(b'k', b'one', ('made up', 1)); book.add(b'k', b'one', ('made up', 2)); book.add(b'k', b'two', ('made up', 3))
    say(f'control 3, a made-up exception (the same costs up to two cuts, another whole table) is noticed: {len(book.clashes) == 1}')
    ok &= len(book.clashes) == 1
    # 4. twins: wires in a row are twins, wires side by side are not, and neither are the wires of a bridge
    t = (has_twins([(0, 2), (2, 1)], 3), has_twins([(0, 1), (0, 1)], 2), has_twins([(0, 2), (2, 1), (0, 3), (3, 1), (2, 3)], 4),
         has_twins([(0, 2), (2, 3), (3, 1), (2, 3)], 4))
    say(f'control 4, twins (two in a row, two side by side, a bridge, a wire before two side by side and one after): {t}')
    ok &= t == (True, False, False, True)
    return ok


def main():
    low = os.environ.get('LAB_SHORT') != '1'
    if low:
        low_priority()
    began = time.time()
    MC, R = int(sys.argv[1]), int(sys.argv[2])
    TMAX = int(sys.argv[3]) if len(sys.argv) > 3 else None
    lines = []

    def say(text):
        lines.append(text)
        print(text, flush=True)

    say(f'networks with at most {MC} classes of wires in a row and at most {R} wires in a class' + (f', at most {TMAX} wires in all (control run)' if TMAX else f' (up to {MC * R} wires)'))
    ok = controls(say)
    levels = cert.built_by_paths(MC)
    book = Book()
    stats = {k: 0 for k in ('networks', 'with an idle wire', 'networks with wires alike up to two cuts', 'most orders tried for one network',
                            'maps of a network onto itself that keep one and two cuts', 'EXCEPTIONS: a network with itself')}
    cores = []
    for m in range(1, MC + 1):
        kept = [(edges, n) for edges, n in levels[m] if not has_twins(edges, n)]
        cores.extend(kept)
        say(f'{m} core wires: {len(levels[m])} shapes, {len(kept)} of them without twins')
    for cid, (edges, n) in enumerate(cores):
        m = len(edges)
        if TMAX:
            rows = np.array(list(bounded(m, R, TMAX)), dtype=np.int64).reshape(-1, m)
        else:
            rows = np.array(list(itertools.product(range(1, R + 1), repeat=m)), dtype=np.int64)
        if len(rows):
            go_through(cid, edges, n, rows, book, stats)
        if cid % 20 == 19 or cid == len(cores) - 1:
            print(f'   core {cid + 1} of {len(cores)}: {stats["networks"]} networks so far, {len(book.whole)} classes, {len(book.clashes)} exceptions, {time.time() - began:.0f} s', flush=True)
    say(f'cores: {len(cores)} | ' + ' | '.join(f'{k}: {v}' for k, v in stats.items()))
    say(f'classes of networks with the same costs up to two cuts (under a matching): {len(book.whole)}')
    say(f'EXCEPTIONS (a matching that keeps one and two cuts and not every set of cuts): {len(book.clashes)}')
    for one, two in book.clashes[:20]:
        say(f'   core {one[0]} {cores[one[0]] if isinstance(one[0], int) else ""} lengths {one[1]}  against  core {two[0]} {cores[two[0]] if isinstance(two[0], int) else ""} lengths {two[1]}')
    if TMAX:
        ok &= control_run(say, levels, cores, MC, R, TMAX)
    say(f'run time {time.time() - began:.0f} s' + ('' if low else ' (not at the lowest priority)'))
    say(f'CONTROLS HOLD: {ok} | NO EXCEPTION: {len(book.clashes) == 0}')
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'chains_{MC}_{R}' + (f'_{TMAX}' if TMAX else '') + '.txt')
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
