"""Faults planted in copies of one_path.py: which of them does its last line notice?

A referee session (Claude Opus 5.6) planted 39 faults in the first version of one_path.py; 20 of them left its last line at True.
one_path.py was then rebuilt, so the referee's replacements no longer fit its text.  This program makes the same 39 faults again
in the present text, as closely as the changed text allows (numbers 1 to 39, in the referee's order and with the referee's
descriptions; where the place of a fault no longer exists it says so), and ten more aimed at the parts that are new.  Each fault
is one or two replacements of text in a copy of one_path.py; the copy is run with M wires and counts as noticed if it stops with
an error or its last line is not "ALL CHECKS HOLD: True".

The faults were written by the author of one_path.py (Claude Fable 5.2), not by a referee, and no referee has seen this program
or the rebuilt one_path.py.  A fault that only switches off the reporting of a failure in the last step of one_path.py cannot be
noticed in a run in which nothing fails; numbers 46 and 48 are of that kind and are expected to pass.

usage: python one_path_faults.py [-w N] [M, from 4 to 8, default 7]
       (N copies at a time, default 1; about ten minutes on one process with 7; exit 0 only if the unchanged copy ends with True,
       every fault fits the text and exactly the faults named in SILENT pass; output kept in one_path_faults.txt)
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from certificates import low_priority

HERE = Path(__file__).resolve().parent
SILENT = {46, 48}          # the faults expected to pass

WRONG_LOSSES = '''from pairs_by_paths import EXPECTED


def losses(C, h):
    m = len(h)
    K = [1 / h[i][i] for i in range(m)]
    den = [[1 - h[i][j] ** 2 * K[i] * K[j] for j in range(m)] for i in range(m)]
    two = [[K[i] if i == j or den[i][j] == 0 else (K[i] + K[j] - h[i][j] * K[i] * K[j]) / den[i][j] for j in range(m)] for i in range(m)]
    return K, two, False
'''

FAULTS = [
    (1, 'the counter of entries with the same cost always 0 (in same_cost_entries)',
     [("                same += ta[b] == tb[fb]", "                same += 0")]),
    (2, 'the same counter forced to 0 in the loop of Part 3 (the loop is now the function tally, which the controls run too)',
     [("                if not changed:\n                    continue\n", "                same = 0\n                if not changed:\n                    continue\n")]),
    (3, 'the cost table of the second network replaced by one that is never equal',
     [("same_cost_entries(A['hid'], A['twoid'], B['hid'], B['twoid'], f)", "same_cost_entries(A['hid'], A['twoid'], B['hid'], [[-1 - x for x in row] for row in B['twoid']], f)")]),
    (4, 'walk accepts a set of wires in which a point does not have two of them',
     [("    if not at or any(len(v) != 2 for v in at.values()):\n        return None\n", "    if not at:\n        return None\n")]),
    (5, 'the test for opposite points dropped',
     [("        if 2 * (contacts[1] - contacts[0]) != size:\n            return 'a piece joins points that are not opposite', None\n", "")]),
    (6, 'pieces with more than two points not refused',
     [("        if len(contacts) > 2:\n            return 'a piece has more than two points on the closed path', None\n", "")]),
    (7, 'the resistance of the piece of wire 0 taken as 1',
     [("    r0 = resistance(edges, zero[0][0], point[zero[0][1][0]], point[zero[0][1][1]]) + wrong", "    r0 = F(1) + wrong")]),
    (8, 'the list of matchings cut to the first 1000 for each two shapes',
     [("            for choice in itertools.product(*(itertools.permutations(t) for t in theirs)):",
       "            for choice in itertools.islice(itertools.product(*(itertools.permutations(t) for t in theirs)), 1000):")]),
    (9, 'only a shape with itself',
     [("        for B in group:\n            theirs", "        for B in (A,):\n            theirs")]),
    (10, 'the sign test of the two halves dropped',
     [("    if len({s[k] * (1 if t < H else -1) for t, (k, _, _) in enumerate(path)}) != 1:\n        return 'the halves do not run one along and one against the currents', None\n", "")]),
    (11, 'rho compared with the inverse of T instead of M',
     [("        if x != Mi[where[i]][where[l]] / (c * c * w[where[i]] * w[where[l]]):", "        if x != G[where[i]][where[l]] / (c * c * w[where[i]] * w[where[l]]):")]),
    (12, 'changed entries counted with a wrong comparison: > instead of !=',
     [("            if ra[b] != rb[fb]:", "            if ra[b] > rb[fb]:")]),
    (13, 'Part 1 compares the formula with itself',
     [("            bad[a == m] += j != want", "            bad[a == m] += want != want")]),
    (14, 'the comparison (12) compares nothing',
     [("for i in SA for l in SA if i != l):\n            out.append('(12) fails')", "for i in SA for l in SA if i != i):\n            out.append('(12) fails')")]),
    (15, 'the currents in the changed wires not compared',
     [("        if any(fa['v'][i] != fb['v'][f[i]] for i in SA):", "        if any(fa['v'][i] != fa['v'][i] for i in SA):")]),
    (16, 'the sign test for rho_ii - rho_il dropped',
     [("        diff = rho[i, i] - x\n        if diff < 0 or (diff == 0) != (where[i] == where[l]):\n            return '(16) fails', None\n", "        pass\n")]),
    (17, 'inequality (b) of step 6 dropped',
     [("    if not all(G[x][x] * w[y] > G[y][x] * w[x] for x in range(D) for y in range(D) if x != y):\n        return '(b) of step 6 fails', G, w\n", "")]),
    (18, 'positivity of G and w dropped',
     [("    if not all(g > 0 for row in G for g in row):\n        return 'G is not positive', G, w\n    if not all(x > 0 for x in w):\n        return 'w is not positive', G, w\n", "")]),
    (19, 'structure looks at the first network only',
     [("    for X, SX in ((A, SA), (B, SB)):", "    for X, SX in ((A, SA),):"),
      ("    fa, fb = cache[(id(A), SA)][1], cache[(id(B), SB)][1]", "    fa, fb = cache[(id(A), SA)][1], cache[(id(A), SA)][1]")]),
    (20, 'a piece with fewer than two points not refused (skipped as if it were as asked)',
     [("        if len(contacts) < 2:\n            return 'a piece has fewer than two points on the closed path', None\n", "        if len(contacts) < 2:\n            continue\n")]),
    (21, 'the answer of structure taken as ok in Part 3',
     [("        if cache[key][0] != 'ok':\n            out.append(cache[key][0])", "        if False:\n            out.append(cache[key][0])")]),
    (22, 'the formula for the cost of two cuts wrong: h in place of 2h',
     [("from pairs_by_paths import EXPECTED, losses\n", WRONG_LOSSES)]),
    (23, 'the cost of two cuts replaced by h itself, so that a different h always has a different cost',
     [("        X['hid'], X['twoid'] = coded(X['h'], book), coded(X['two'], book)", "        X['hid'], X['twoid'] = coded(X['h'], book), coded(X['h'], book)")]),
    (24, 'groups by the K_i in the order of the wires instead of sorted',
     [("groups.setdefault((one['C'], tuple(sorted(one['K']))), []).append(one)", "groups.setdefault((one['C'], tuple(one['K'])), []).append(one)")]),
    (25, 'the last shape of each number of wires left out',
     [("    for edges, n in shapes:\n        one = net(edges, n)", "    for edges, n in list(shapes)[:-1]:\n        one = net(edges, n)")]),
    (26, 'the resistances of the other pieces taken as 1',
     [("            inner[min((c - start) % size for c in contacts)] = resistance(edges, ks, point[contacts[0]], point[contacts[1]])",
       "            inner[min((c - start) % size for c in contacts)] = F(1)")]),
    (27, 'two wires side by side refused as a closed path',
     [("    first = min(S)\n", "    if len(at) < 3:\n        return None\n    first = min(S)\n")]),
    (28, 'the independent closed paths of the second network taken from the first',
     [("                ra, rb = rank(A['edges'], SA), rank(B['edges'], SB)", "                ra, rb = rank(A['edges'], SA), rank(A['edges'], SA)")]),
    (29, 'in the place of the referee\'s fault 29, whose line no longer exists (a comparison of the costs under equal tables): the count of matchings that agree after two cuts '
         'compared with itself instead of with pairs_by_paths.py',
     [("    if m not in EXPECTED or two_cuts != EXPECTED[m][4]:", "    if m not in EXPECTED or EXPECTED[m][4] != EXPECTED[m][4]:")]),
    (30, 'l_x in place of 2 l_x on the diagonal of T',
     [("        T[x][x] += 2 * lengths[x]", "        T[x][x] += lengths[x]")]),
    (31, 'the borders of the arcs off by one',
     [("    arc = [max(x for x in range(D) if marks[x] <= t % H) for t in range(size)]", "    arc = [max(x for x in range(D) if x == 0 or marks[x] < t % H) for t in range(size)]")]),
    (32, '1/C in place of 1/(1+C) in the common part',
     [("    rho = {(i, l): h[i][l] - 1 / (1 + C) - F(s[i] * s[l], size)", "    rho = {(i, l): h[i][l] - 1 / C - F(s[i] * s[l], size)")]),
    (33, 'failures of a step in the second network not reported',
     [("        if cache[key][0] != 'ok':\n            out.append(cache[key][0])", "        if cache[key][0] != 'ok' and (X is A):\n            out.append(cache[key][0])")]),
    (34, '(12) with the matching left out on the side of the second network',
     [("        if any(B['h'][f[i]][f[l]] - A['h'][i][l] != F(", "        if any(B['h'][i][l] - A['h'][i][l] != F(")]),
    (35, 'equal numbers of independent closed paths not asked',
     [("    if any(a != b for a, b in ranks):\n        no.append('not as many independent closed paths in the one network as in the other')\n", "")]),
    (36, 'the cost of two cuts computed with 1/C in place of h_ij, so that it depends on K_i and K_j only',
     [("    K, two, _ = losses(C, h)\n    return {'edges': edges", "    K, two, _ = losses(C, [[h[i][j] if i == j else 1 / C for j in range(len(h))] for i in range(len(h))])\n    return {'edges': edges")]),
    (37, 'every shape in which a single cut reverses a current skipped without a word',
     [("    K, two, _ = losses(C, h)\n    return {'edges': edges", "    K, two, rev = losses(C, h)\n    if rev:\n        return None\n    return {'edges': edges")]),
    (38, 'the step checks skipped for closed paths of six wires',
     [("                words, fa, fb = one_path_case(A, B, f, SA, SB, cache)", "                if len(SA) == 6:\n                    continue\n                words, fa, fb = one_path_case(A, B, f, SA, SB, cache)")]),
    (39, 'Part 1 compares only the diagonal',
     [("            bad[a == m] += j != want", "            bad[a == m] += a == b and j != want")]),
    (40, 'new: the same-cost counter forced to 0 only where a network is drawn, so that the control with the bare tables is untouched',
     [("                if not changed:\n                    continue\n", "                if A['edges'] is not None:\n                    same = 0\n                if not changed:\n                    continue\n")]),
    (41, 'new: the costs of two cuts not held against the node equations',
     [("    return all(C - solve(edges, frozenset((a, b)))[0] == two[a][b] == two[b][a] for a in range(m) for b in range(a))", "    return True")]),
    (42, 'new: the formula for the inverse of M not compared',
     [("    if any(Mi[x][y] != G[x][y] - r0 * w[x] * w[y] / (1 + r0 * total) for x in range(D) for y in range(D)):\n        return 'the formula for the inverse of M fails', None\n", "")]),
    (43, 'new: (15) not compared',
     [("        if rho[i, i] - x != (G[a][a] * w[b] - G[a][b] * (w[b] if misprint == '(15)' else w[a])) / (c * c * w[a] * w[a] * w[b]):\n            return '(15) fails', None\n", "        pass\n")]),
    (44, 'new: the judgment of a line does not look at failures of a step',
     [("    if fails:\n        no.append('a step of the proof fails')\n", "")]),
    (45, 'new: the judgment of a line does not compare with the counts of the referee\'s program',
     [("    if got != REFEREE.get(m):\n        no.append(\"not the counts of the referee's program\")\n", "")]),
    (46, 'new: the last line does not look at Part 3',
     [("        checks.append((f'Part 3 with {m} wires', not no))", "        checks.append((f'Part 3 with {m} wires', True))")]),
    (47, 'new: entries that differ with the same cost not asked to be none',
     [("    if count['of these with the same cost']:\n        no.append('an entry that differs with the same cost')\n", "")]),
    (48, 'new: the last line does not look at the words that structure returns in Part 2',
     [("    checks.append(('Part 2', set(words) == {'ok'} and (drawn, idle, by_arcs, other, span) == PART2))", "    checks.append(('Part 2', (drawn, idle, by_arcs, other, span) == PART2))")]),
    (49, 'new: the cost of two cuts in the second network read from the table of the first',
     [("        rb, tb = hB[fa], twoB[fa]", "        rb, tb = hB[fa], twoA[fa]")]),
]


def run(folder, number, text, M):
    """Runs one copy.  Returns (number, outcome, detail, seconds)."""
    copy = folder / f'copy_{number:02d}.py'
    copy.write_text(text, encoding='utf-8', newline='\n')
    env = dict(os.environ, PYTHONPATH=str(HERE), PYTHONIOENCODING='utf-8')
    start = time.time()
    try:
        done = subprocess.run([sys.executable, '-X', 'utf8', str(copy), str(M), str(folder / f'out_{number:02d}.txt')], cwd=str(folder), env=env,
                              capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=3600)
    except subprocess.TimeoutExpired:
        return number, 'stopped', 'no end within an hour', time.time() - start
    out = done.stdout.strip().splitlines()
    last = out[-1] if out else ''
    if done.returncode == 0 and last == 'ALL CHECKS HOLD: True':
        return number, 'passes', '', time.time() - start
    if last == 'ALL CHECKS HOLD: False':
        told = next((x.split(' | ')[1] for x in reversed(out) if x.startswith('networks with up to ')), '')
        controls = sum('<<< ASKED FOR' in x for x in out)
        return number, 'noticed', told + (f' ({controls} of the controls)' if controls else ''), time.time() - start
    err = done.stderr.strip().splitlines()
    return number, 'noticed', 'stops with an error: ' + (err[-1][:120] if err else 'no message'), time.time() - start


def main():
    args = sys.argv[1:]
    workers = 1
    if '-w' in args:
        k = args.index('-w')
        workers = int(args[k + 1])
        del args[k:k + 2]
    M = int(args[0]) if args else 7
    low_priority()
    source = (HERE / 'one_path.py').read_text(encoding='utf-8')
    lines = []

    def say(text):
        print(text, flush=True)
        lines.append(text)

    began = time.time()
    jobs, misfits = [(0, source)], []
    for number, what, pairs in FAULTS:
        text = source
        for old, new in pairs:
            if source.count(old) != 1:
                misfits.append(number)
            text = text.replace(old, new)
        jobs.append((number, text))
    folder = Path(tempfile.mkdtemp(prefix='one_path_faults_'))
    try:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            results = {r[0]: r for r in pool.map(lambda job: run(folder, job[0], job[1], M), jobs)}
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    base = results[0][1] == 'passes'
    say(f'one_path.py unchanged, with {M} wires: ' + ('ALL CHECKS HOLD: True' if base else 'NOT True: ' + results[0][2]) + f' ({results[0][3]:.0f} s)')
    passes = []
    for number, what, pairs in FAULTS:
        _, outcome, detail, seconds = results[number]
        if number in misfits:
            outcome, detail = 'DOES NOT FIT THE TEXT', ''
        elif outcome == 'passes':
            passes.append(number)
        say(f'{number:2d}. {what}: {outcome}' + (f' | {detail}' if detail else '') + f' ({seconds:.0f} s)')
    old = [n for n in passes if n <= 39]
    say(f'faults planted: {len(FAULTS)} | noticed: {len(FAULTS) - len(passes) - len(misfits)} | pass with the last line at True: {passes if passes else "none"} | of the 39 of the referee, made '
        f'again: {39 - len(old)} noticed, {len(old)} pass (in the first version of one_path.py, with the referee\'s own replacements: 19 noticed, 20 passed)')
    ok = base and not misfits and set(passes) == SILENT
    say(f'asked for: the unchanged copy ends with True, every fault fits the text, and exactly the faults {sorted(SILENT)} pass (they only switch off the reporting of a failure in the '
        f'last step, which changes nothing in a run in which nothing fails) | run time {time.time() - began:.0f} s with {workers} at a time')
    say(f'ALL CHECKS HOLD: {ok}')
    (HERE.parent / 'one_path_faults.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
