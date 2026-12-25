"""Does the last line of partner_search.py notice when the search is broken?  Thirteen faults are planted, one at a time.

A referee of the public text (Claude Opus 5.6, by Anthropic, an AI model) found that the last line of partner_search.py stayed True
when the program lost every network that is not series-parallel, when it never put two shapes into one group, and when it compared a
shape only with itself.  The program was changed (a table of expected counts, controls that pass through the same loop).  This file
plants those three faults again and three more, each in a copy of the program that exists only in memory, runs the copy for up to
6 wires, and prints its last line.  Written by Claude Fable 5.2 (by Anthropic), an AI model.

A referee of the third round (Claude Opus 5.6) then planted 17 faults of its own in the changed program.  Nine left the last line at
True.  Seven of them are faults 7 to 13 below, and the conditions of partner_search.py were extended until each ends with False.
The other two are not planted here, because no condition was added for them: a threshold of 0.02 instead of 0.000001 for a current,
which changes no line of the output (the smallest current up to 8 wires is 1/40), and a fault made to act only up to 7 wires in sets
of more than two cuts, which no control sees because every control has 8 wires or more.

The faults:
  1  every network that is not series-parallel is lost from the list of shapes
  2  no two shapes are ever put into one group
  3  a shape is compared only with itself
  4  sets of exactly three cuts are never compared
  5  the loops are never compared (every matching is said to keep them)
  6  the floating-point step drops every network with a current below 0.09 of the voltage
  7  none of the dropped networks is solved exactly
  8  every second network of the complete list is never looked at
  9  sets of cuts that leave three wires or fewer are never compared
 10  the source is left out when the loops are compared
 11  every list of matchings is cut off after 1,000
 12  where A has a reversal, every matching is called different after more cuts and is said to change the loops
 13  of a dropped network only the first wire is tried as an idle wire

usage: python partner_search_faults.py      (needs numpy; three to five minutes; exit 0 only if the unchanged program ends with True and
       each of the thirteen faulty copies ends with False; output kept in partner_search_faults.txt)
"""
import contextlib
import datetime
import importlib.util
import io
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
SOURCE = HERE / 'partner_search.py'


def copy_of_program(text):
    spec = importlib.util.spec_from_file_location('partner_search_copy', SOURCE)
    module = importlib.util.module_from_spec(spec)
    module.__file__ = str(SOURCE)
    exec(compile(text, str(SOURCE), 'exec'), module.__dict__)
    return module


def last_line(module):
    saved = sys.argv
    sys.argv = ['partner_search.py', '6']
    buffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(buffer):
            code = module.main()
    finally:
        sys.argv = saved
    return buffer.getvalue().strip().splitlines()[-1], code


def changed(text, old, new):
    assert text.count(old) == 1, ('the line to be changed was not found exactly once', old)
    return text.replace(old, new)


def main():
    out = []

    def say(line):
        out.append(line)
        print(line, flush=True)
    say(f'Faults planted in partner_search.py, run {datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}, Python {sys.version.split()[0]}, '
        f'numpy {np.__version__}; every copy is run for up to 6 wires')
    text = SOURCE.read_text(encoding='utf-8')
    results = []

    line, code = last_line(copy_of_program(text))
    say(f'unchanged program: {line} (exit {code})')
    ok = line.endswith('True') and code == 0

    module = copy_of_program(text)
    whole = module.one_of_each_shape

    def lose(pairs, rows, m, first_renumber=True):
        reps = whole(pairs, rows, m, first_renumber)
        return np.array([r for r in reps if module.is_series_parallel([pairs[k] for k in r])])
    module.one_of_each_shape = lose
    results.append(('1  every network that is not series-parallel is lost', last_line(module)))

    module = copy_of_program(text)
    honest = module.describe
    counter = [0]

    def lonely(edges, m):
        x = honest(edges, m)
        counter[0] += 1
        x['key'] = x['key'] + (counter[0],)
        return x
    module.describe = lonely
    results.append(('2  no two shapes are ever put into one group', last_line(module)))

    results.append(('3  a shape is compared only with itself',
                    last_line(copy_of_program(changed(text, '            for b in members:\n', '            for b in [a]:\n')))))
    results.append(('4  sets of exactly three cuts are never compared',
                    last_line(copy_of_program(changed(text, '        bad += ta[s] != tb[moved[s]]\n',
                                                      "        bad += bin(s).count('1') != 3 and ta[s] != tb[moved[s]]\n")))))
    results.append(('5  the loops are never compared',
                    last_line(copy_of_program(changed(text, "    return star_span(B['edges'], m, place) == A['span']\n", '    return True\n')))))
    results.append(('6  the floating-point step drops networks with small currents',
                    last_line(copy_of_program(changed(text, '        good = (full[:, 0] < 1e6) & (np.abs(drop).min(axis=1) > 1e-6)\n',
                                                      '        good = (full[:, 0] < 1e6) & (np.abs(drop).min(axis=1) > 0.09)\n')))))
    results.append(('7  none of the dropped networks is solved exactly',
                    last_line(copy_of_program(changed(text, '        dropped.append(bad if len(bad) <= per_chunk else bad[rng.choice(len(bad), per_chunk, replace=False)])\n',
                                                      '        dropped.append(bad[:0])\n')))))
    results.append(('8  every second network of the complete list is never looked at',
                    last_line(copy_of_program(changed(text, '        chunk = np.array(list(itertools.islice(it, 40000)), dtype=np.int64)\n',
                                                      '        chunk = np.array(list(itertools.islice(it, 40000)), dtype=np.int64)[::2]\n')))))
    results.append(('9  sets of cuts that leave three wires or fewer are never compared',
                    last_line(copy_of_program(changed(text, '        bad += ta[s] != tb[moved[s]]\n',
                                                      "        bad += m - bin(s).count('1') > 3 and ta[s] != tb[moved[s]]\n")))))
    results.append(('10  the source is left out when the loops are compared',
                    last_line(copy_of_program(changed(text, '    star = {0: 1 << m, 1: 1 << m}\n', '    star = {0: 0, 1: 0}\n')))))
    results.append(('11  every list of matchings is cut off after 1,000',
                    last_line(copy_of_program(changed(text, '            if used[b] or tb[1 << b] != ta[1 << i]:\n',
                                                      '            if len(out) >= 1000 or used[b] or tb[1 << b] != ta[1 << i]:\n')))))
    results.append(('12  where A has a reversal, every matching is called different later and with other loops',
                    last_line(copy_of_program(changed(text, "                late = [differs(A['table'], B['table'], sigma, m) > 0 for sigma in found]\n"
                                                            "                loops = [same_loops(A, B, sigma, m) for sigma in found]\n",
                                                      "                late = [differs(A['table'], B['table'], sigma, m) > 0 or not A['calm'] for sigma in found]\n"
                                                      "                loops = [same_loops(A, B, sigma, m) and A['calm'] for sigma in found]\n")))))
    results.append(('13  of a dropped network only the first wire is tried as an idle wire',
                    last_line(copy_of_program(changed(text, '                if x == 0:\n', '                if x == 0 and k == 0:\n')))))
    for name, (line, code) in results:
        say(f'fault {name}: {line} (exit {code})')
        ok &= line.endswith('False') and code == 1
    ok &= len(results) == 13
    say(f'the unchanged program ends with True and every one of the {len(results)} faulty copies with False: {bool(ok)}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
