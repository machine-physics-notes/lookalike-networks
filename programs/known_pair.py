"""Statement 3 of EXCLUSIONS.md held against two pairs that agree after any two cuts and differ after three.

Statement 3 (proof by GPT-6, by OpenAI, in Codex, an AI model; this program by Claude Fable 5.2, by Anthropic, also an AI model) says
that such a pair is impossible if in one of the two networks every wire carries current and no single cut reverses a current.  So
each pair must break that condition in both of its networks, and the program looks how.  It also tries the remark on idle wires: if
no cut of a wire with current reverses another wire with current, the two networks agree after every set of cuts without an idle wire.
Last, it counts the sets of cuts that stop one network of a pair and not the other, and the fewest cuts that stop each network: a
pair is a stopping pair for two failures only if three cuts can stop the first network and no three cuts stop the second.

Pair 1 has 14 equal wires (README, under "More failures at a time"; nested_bridges.py checks it in its part 2): eight outer wires that
form a balanced bridge between the terminals A and B, and six inner wires across that bridge, arranged differently in the two networks.
Pair 2 has 8 wires and was found by a referee of the proof (Claude Opus 5.6, by Anthropic, an AI model): a balanced square between
the terminals, and across it two wires side by side followed by two more side by side.  Its two networks are the same network; only
the matching differs, which pairs one of the wires across with a wire of the other pair of wires across.

Every number comes from the node equations in exact fractions (exact.py).
usage: python known_pair.py      (a few seconds; exit 0 only if everything is as the statement and the earlier counts say; output kept in known_pair.txt)
"""
import datetime
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from exact import solve, reversals, is_series_parallel  # noqa: E402

OUTSIDE = [('A', 'p'), ('A', 'q'), ('B', 'p'), ('B', 'q'), ('p', 'm'), ('p', 'n'), ('q', 'm'), ('q', 'n')]
ONE = OUTSIDE + [('m', 'x'), ('x', 'n'), ('m', 'y'), ('y', 'n'), ('m', 'z'), ('z', 'n')]                 # three paths of two wires
TWO = OUTSIDE + [('m', 'n'), ('m', 'x'), ('x', 'y'), ('y', 'n'), ('x', 'z'), ('z', 'n')]                 # one wire beside (one wire, then two paths of two)
NUMBER = {'A': 0, 'B': 1, 'p': 2, 'q': 3, 'm': 4, 'n': 5, 'x': 6, 'y': 7, 'z': 8}
SQUARE = [(0, 2), (0, 3), (1, 2), (1, 3)]
EIGHT_ONE = SQUARE + [(2, 4), (2, 4), (4, 3), (4, 3)]
EIGHT_TWO = SQUARE + [(2, 4), (4, 3), (2, 4), (4, 3)]


def look(title, nets, triples_expected, total_expected, one_sided_expected, say):
    m = len(nets[0])
    say(title)
    tables = [[solve(e, frozenset(i for i in range(m) if s >> i & 1))[0] for s in range(1 << m)] for e in nets]
    facts = []
    for name, e in zip(('first', 'second'), nets):
        idle, strict, zero = reversals(e)
        facts.append((idle, strict))
        say(f'    {name} network: series-parallel {is_series_parallel(e)} | wires without current {idle} | single cuts that strictly reverse a current: {len(strict)} {strict[:6]}')
    by_size = {}
    for s in range(1 << m):
        size = bin(s).count('1')
        equal, different = by_size.get(size, (0, 0))
        same = tables[0][s] == tables[1][s]
        by_size[size] = (equal + same, different + (not same))
    say('    sets of cuts with different conductance, by number of cuts: ' + ', '.join(f'{k}: {d} of {e + d}' for k, (e, d) in sorted(by_size.items())))
    idle = set(facts[0][0])
    same_idle = facts[0][0] == facts[1][0]
    active = [i for i in range(m) if i not in idle]
    differing = [s for s in range(1 << m) if tables[0][s] != tables[1][s]]
    without_idle = sum(not any(s >> i & 1 for i in idle) for s in differing)
    only_idle = sum(not any(s >> i & 1 for i in active) for s in differing)
    say(f'    the same wires are idle in both: {same_idle} | sets of cuts with different conductance: {len(differing)} | of these without an idle wire: {without_idle}, '
        f'without a wire that carries current: {only_idle} | sets of cuts made of wires with current only: {1 << len(active)}, all equal: {without_idle == 0}')
    calm = [not strict for _, strict in facts]
    say(f'    no single cut reverses a current: first network {calm[0]}, second network {calm[1]}')
    agrees = by_size[0][1] == by_size[1][1] == by_size[2][1] == 0
    as_counted = by_size[3][1] == triples_expected and len(differing) == total_expected
    idle_as_said = same_idle and len(idle) > 0 and without_idle == 0 and only_idle == 0
    if agrees and as_counted:
        say(f'    reading: the pair agrees after up to two cuts and differs after three ({by_size[3][1]} sets of three, {len(differing)} sets in all, as counted before).')
    else:
        say(f'    NOT AS EXPECTED: agreement after up to two cuts: {agrees}; {by_size[3][1]} sets of three and {len(differing)} sets in all differ, expected {triples_expected} and {total_expected}.')
    one_sided = {}
    for s in range(1 << m):
        if (tables[0][s] == 0) != (tables[1][s] == 0):
            size = bin(s).count('1')
            one_sided[size] = one_sided.get(size, 0) + 1
    fewest = [min(bin(s).count('1') for s in range(1 << m) if t[s] == 0) for t in tables]
    say(f'    sets of cuts that stop one of the two networks and not the other: {sum(one_sided.values())} (by number of cuts: {dict(sorted(one_sided.items()))}) | '
        f'fewest cuts that stop the first network: {fewest[0]}, the second: {fewest[1]} | a stopping pair for two failures: {fewest[0] <= 3 < fewest[1] or fewest[1] <= 3 < fewest[0]}')
    stops_as_counted = sum(one_sided.values()) == one_sided_expected and fewest == [2, 2]
    if idle_as_said and all(calm):
        say('    reading: it does not contradict Statement 3, because both networks have idle wires.  Every set of cuts after which they differ contains an idle wire and a wire with '
            'current, as the remark on idle wires says.  So the condition that EVERY wire carries current cannot be left out: here a network without any reversal has a partner that '
            'differs after three cuts.')
    else:
        say(f'    NOT AS EXPECTED: idle wires as the remark says: {idle_as_said}; without reversal: {calm}.')
    return agrees and as_counted and idle_as_said and all(calm) and stops_as_counted


def main():
    out = []

    def say(line):
        out.append(line)
        print(line, flush=True)
    say(f'Two pairs with idle wires against Statement 3, run {datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}, Python {sys.version.split()[0]}')
    fourteen = [[(NUMBER[a], NUMBER[b]) for a, b in x] for x in (ONE, TWO)]
    ok14 = look('pair 1, 14 wires (a bridge inside a bridge):', fourteen, 80, 1584, 64, say)
    ok8 = look('pair 2, 8 wires (one network, matched in two ways):', [EIGHT_ONE, EIGHT_TWO], 16, 24, 8, say)
    after = [solve(e, frozenset([0, 4, 5]))[0] for e in (EIGHT_ONE, EIGHT_TWO)]
    example = after == [Fraction(1, 2), Fraction(4, 7)]
    say(f'    pair 2 after the cuts of its wires 1, 5 and 6: {after[0]} and {after[1]} (expected 1/2 and 4/7: {example})')
    four = [solve(e, frozenset([1, 2, 4, 5]))[0] for e in (EIGHT_ONE, EIGHT_TWO)]
    example4 = four == [Fraction(0), Fraction(1, 4)]
    say(f'    pair 2 after the cuts of its wires 2, 3, 5 and 6: {four[0]} and {four[1]} (expected 0 and 1/4: {example4})')
    ok = ok14 and ok8 and example and example4
    say(f'ALL CHECKS HOLD: {ok}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
