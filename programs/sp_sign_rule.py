"""Exact test of the sign rule of EXCLUSIONS.md, which GPT-6 (by OpenAI, in Codex), an AI model, reported with a proof on 2026-12-25.
This program was written by Claude Fable 5.2 (by Anthropic), also an AI model.

The rule.  Take a two-terminal series-parallel network of positive conductances.  Write C for its conductance, C_i with wire i cut,
C_ij with wires i and j cut, and D_ij = C - C_i - C_j + C_ij.  Then D_ij > 0 exactly when the smallest sub-network that contains both
wires is a series connection (their lowest common ancestor in the series-parallel tree is a series node), and D_ij <= 0 otherwise.
Consequence: the signs of all D_ij rebuild the tree (with the names of the wires at its leaves), so the conductances after no cut, one
cut and two cuts fix, for unit wires, the conductance after every set of cuts.

What this program does, sharing nothing with the proof.  It draws random series-parallel trees, builds the network as a plain graph,
and gets every conductance from the node equations in exact fractions (net.py), never from the tree.  It then checks
  (a) the sign of every D_ij against the kind of the lowest common ancestor read from the tree;
  (b) that the tree rebuilt from the signs alone is the tree that was drawn (same leaves under the same kinds of nodes);
  (c) for unit wires, that the rebuilt tree gives the same conductance as the node equations for every set of cuts (all sets up to
      10 wires, all sets of at most 4 cuts above that).
Controls: the opposite rule must fail; a bridge network (not series-parallel) is shown for contrast.

usage:  python sp_sign_rule.py      (about a minute; exit 0 only if everything holds; output kept in sp_sign_rule.txt)
"""
import datetime
import random
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from net import conductance  # noqa: E402


def random_tree(rng, n, kind=None):
    """Reduced tree with n leaves: ('L', None) or (kind, [children]); kinds alternate, every inner node has at least two children."""
    if n == 1:
        return ['L', None]
    kind = kind or rng.choice('SP')
    k = rng.randint(2, min(n, 4))
    cuts = sorted(rng.sample(range(1, n), k - 1))
    sizes = [b - a for a, b in zip([0] + cuts, cuts + [n])]
    other = 'P' if kind == 'S' else 'S'
    return [kind, [random_tree(rng, s, other) for s in sizes]]


def leaves(node):
    if node[0] == 'L':
        return [node]
    return [x for c in node[1] for x in leaves(c)]


def build(node, s, t, edges, fresh):
    """Write the network of a tree as a list of wires between numbered nodes."""
    if node[0] == 'L':
        edges[node[1]] = (s, t)
    elif node[0] == 'P':
        for c in node[1]:
            build(c, s, t, edges, fresh)
    else:
        pts = [s] + [next(fresh) for _ in node[1][1:]] + [t]
        for c, a, b in zip(node[1], pts, pts[1:]):
            build(c, a, b, edges, fresh)


def ancestors(node, out):
    """out[(i, j)] = kind of the lowest common ancestor of leaves i < j."""
    if node[0] == 'L':
        return [node[1]]
    groups = [ancestors(c, out) for c in node[1]]
    for a, b in combinations(range(len(groups)), 2):
        for i in groups[a]:
            for j in groups[b]:
                out[(min(i, j), max(i, j))] = node[0]
    return [x for grp in groups for x in grp]


def canon(node):
    if node[0] == 'L':
        return ('L', node[1])
    return (node[0], tuple(sorted(canon(c) for c in node[1])))


def components(items, linked):
    items, out = list(items), []
    left = set(items)
    while left:
        start = left.pop()
        comp, stack = [start], [start]
        while stack:
            u = stack.pop()
            for v in list(left):
                if linked(u, v):
                    left.discard(v)
                    comp.append(v)
                    stack.append(v)
        out.append(sorted(comp))
    return out


def rebuild(items, positive):
    """The tree from the signs alone: 'positive' is the set of pairs with D_ij > 0.  None if the signs fit no such tree."""
    if len(items) == 1:
        return ['L', items[0]]
    def joined(u, v):
        return (min(u, v), max(u, v)) in positive
    comps = components(items, joined)
    kind = 'P'
    if len(comps) == 1:
        comps = components(items, lambda u, v: not joined(u, v))
        kind = 'S'
        if len(comps) == 1:
            return None
    kids = [rebuild(c, positive) for c in comps]
    return None if any(k is None for k in kids) else [kind, kids]


def tree_value(node, g, removed):
    if node[0] == 'L':
        return Fraction(0) if node[1] in removed else g[node[1]]
    vals = [tree_value(c, g, removed) for c in node[1]]
    if node[0] == 'P':
        return sum(vals, Fraction(0))
    return Fraction(0) if any(v == 0 for v in vals) else 1 / sum(1 / v for v in vals)


def study(tree, g):
    n = len(g)
    fresh = iter(range(2, 10**6))
    edges = [None] * n
    build(tree, 0, 1, edges, fresh)
    c0 = conductance(edges, g)
    c1 = [conductance(edges, g, {i}) for i in range(n)]
    lca = {}
    ancestors(tree, lca)
    positive, stats = set(), {'series': 0, 'parallel_negative': 0, 'parallel_zero': 0, 'wrong': 0, 'opposite_rule_wrong': 0}
    for i, j in combinations(range(n), 2):
        d = c0 - c1[i] - c1[j] + conductance(edges, g, {i, j})
        if d > 0:
            positive.add((i, j))
        if lca[(i, j)] == 'S':
            stats['series'] += 1
            stats['wrong'] += d <= 0
            stats['opposite_rule_wrong'] += d > 0
        else:
            stats['parallel_zero' if d == 0 else 'parallel_negative'] += 1
            stats['wrong'] += d > 0
            stats['opposite_rule_wrong'] += d <= 0
    again = rebuild(list(range(n)), positive)
    stats['tree_rebuilt'] = again is not None and canon(again) == canon(tree)
    return edges, again, stats


def main():
    rng = random.Random(20261225)
    out = []
    say = out.append
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    say(f'Exact test of the sign rule for series-parallel networks, run {stamp}, Python {sys.version.split()[0]}, seed 20261225')
    ok = True
    total = {'networks': 0, 'pairs': 0, 'series': 0, 'parallel_negative': 0, 'parallel_zero': 0, 'wrong': 0, 'opposite_rule_wrong': 0,
             'trees_rebuilt': 0, 'cut_sets_compared': 0, 'cut_sets_wrong': 0}
    plans = [('unit wires', range(2, 13), 120, lambda r: Fraction(1)),
             ('random conductances p/q with p, q from 1 to 9', range(2, 11), 80, lambda r: Fraction(r.randint(1, 9), r.randint(1, 9)))]
    for name, sizes, count, draw in plans:
        sub = dict.fromkeys(total, 0)
        for n in sizes:
            for _ in range(count):
                tree = random_tree(rng, n)
                labels = list(range(n))
                rng.shuffle(labels)
                for leaf, lab in zip(leaves(tree), labels):
                    leaf[1] = lab
                g = [draw(rng) for _ in range(n)]
                edges, again, st = study(tree, g)
                sub['networks'] += 1
                sub['pairs'] += n * (n - 1) // 2
                for k in ('series', 'parallel_negative', 'parallel_zero', 'wrong', 'opposite_rule_wrong'):
                    sub[k] += st[k]
                sub['trees_rebuilt'] += st['tree_rebuilt']
                if name == 'unit wires' and again is not None:
                    sets = (s for r in range(0, (n if n <= 10 else 4) + 1) for s in combinations(range(n), r))
                    for s in sets:
                        s = frozenset(s)
                        sub['cut_sets_compared'] += 1
                        sub['cut_sets_wrong'] += tree_value(again, g, s) != conductance(edges, g, s)
        say('')
        say(f'== {name}: sizes {sizes.start} to {sizes.stop - 1} wires, {count} networks per size')
        say(f'networks {sub["networks"]} | pairs of wires {sub["pairs"]}: series ancestor {sub["series"]}, parallel ancestor {sub["parallel_negative"] + sub["parallel_zero"]}'
            f' (D < 0: {sub["parallel_negative"]}, D = 0: {sub["parallel_zero"]})')
        say(f'pairs where the rule fails: {sub["wrong"]} | pairs where the opposite rule fails (control): {sub["opposite_rule_wrong"]}')
        say(f'trees rebuilt from the signs alone: {sub["trees_rebuilt"]} of {sub["networks"]}')
        if sub['cut_sets_compared']:
            say(f'sets of cuts where the rebuilt tree and the node equations were compared: {sub["cut_sets_compared"]}, different: {sub["cut_sets_wrong"]}')
        ok &= sub['wrong'] == 0 and sub['trees_rebuilt'] == sub['networks'] and sub['cut_sets_wrong'] == 0 and sub['opposite_rule_wrong'] == sub['pairs']
        for k in total:
            total[k] += sub[k]
    # contrast: the bridge, which is not series-parallel
    bridge = [(0, 2), (0, 3), (2, 1), (3, 1), (2, 3)]
    g = [Fraction(1)] * 5
    c0 = conductance(bridge, g)
    c1 = [conductance(bridge, g, {i}) for i in range(5)]
    signs = {}
    for i, j in combinations(range(5), 2):
        signs[(i, j)] = c0 - c1[i] - c1[j] + conductance(bridge, g, {i, j})
    positive = {p for p, d in signs.items() if d > 0}
    tree = rebuild(list(range(5)), positive)
    say('')
    say('== contrast: the bridge of five unit wires (not series-parallel); wires 0: a-c, 1: a-d, 2: c-b, 3: d-b, 4: c-d, terminals a and b')
    say('D_ij: ' + ', '.join(f'{i}{j}: {d}' for (i, j), d in signs.items()))
    if tree is None:
        say('the signs fit no series-parallel tree')
    else:
        bad = [s for r in range(6) for s in combinations(range(5), r) if tree_value(tree, g, frozenset(s)) != conductance(bridge, g, frozenset(s))]
        say(f'the signs happen to fit a tree, {canon(tree)}, but that tree gives the wrong conductance for {len(bad)} of 32 sets of cuts'
            + (f', the first of them {bad[0]}' if bad else ''))
        ok &= bool(bad)
    say('')
    say(f'TOTAL: {total["networks"]} networks, {total["pairs"]} pairs, rule wrong on {total["wrong"]}, trees rebuilt {total["trees_rebuilt"]}, '
        f'cut sets compared {total["cut_sets_compared"]}, different {total["cut_sets_wrong"]}')
    say(f'ALL CHECKS HOLD: {ok}')
    print('\n'.join(out))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
