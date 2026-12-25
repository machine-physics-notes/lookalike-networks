# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""Draws the smallest look-alike pair (nine nodes, fifteen wires) twice, with the exchanged parts and the worst two cuts marked.
Every number in the drawing is computed here.   usage: python draw_smallest_pair.py     writes smallest_pair.svg one folder up"""
from fractions import Fraction as F
from pathlib import Path

from check_pairs import conductance

PLACE = {'A': (70, 210), 'H': (330, 330), 'B': (590, 210), 'x': (230, 90), 'y': (450, 50), 'z': (450, 150)}
CORE = [('A', 'x'), ('x', 'y'), ('x', 'z'), ('y', 'B'), ('z', 'B'), ('x', 'H'), ('y', 'H'), ('z', 'H')]
LEFT, RIGHT = {'k': (180, 262)}, {'k': (480, 262)}                 # the idle-looking helper path stays at port A in both


def path(a, m, b):
    return [(a, m), (m, b)]


BOXES = [
    ('Box 1', {'p': (185, 292), 'q': (440, 300), 'r': (505, 345)}, CORE + path('A', 'p', 'H'), [('A', 'H')], path('H', 'q', 'B') + path('H', 'r', 'B')),
    ('Box 2', {'p': (185, 292), 'q': (150, 345), 'r': (235, 262)}, CORE + path('A', 'p', 'H'), [('H', 'B')], path('A', 'q', 'H') + path('A', 'r', 'H'))]


def main():
    out, facts = [], []
    for k, (name, more, rest, single, double) in enumerate(BOXES):
        at, E = PLACE | more, rest + single + double
        C = conductance(E, 'A', 'B')
        one = sorted((C - conductance([e for e in E if e != x], 'A', 'B') for x in E), reverse=True)
        two = {(x, y): conductance([e for e in E if e not in (x, y)], 'A', 'B') for i, x in enumerate(E) for y in E[:i]}
        low = min(two.values())
        worst = [p for p, v in two.items() if v == low][0]
        facts.append((C, one, low))
        dx, dy = 690 * k + 10, 50
        g = [f'<g transform="translate({dx},{dy})">', f'<text x="330" y="-14" text-anchor="middle" font-size="22" font-weight="600">{name}</text>']
        for e in E:
            (x1, y1), (x2, y2) = at[e[0]], at[e[1]]
            col, wide = ('#c2571a', 7) if e in single else ('#2563a8', 5) if e in double else ('#8a9099', 3)
            g.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{wide}" stroke-linecap="round"/>')
        for e in worst:                                            # a cut mark across the wire
            (x1, y1), (x2, y2) = at[e[0]], at[e[1]]
            mx, my, d = (x1 + x2) / 2, (y1 + y2) / 2, ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
            ux, uy = (x2 - x1) / d, (y2 - y1) / d
            g += [f'<circle cx="{mx:.0f}" cy="{my:.0f}" r="15" fill="#fff" stroke="#b3202a" stroke-width="2.5"/>']
            g += [f'<line x1="{mx - 8:.1f}" y1="{my - 8:.1f}" x2="{mx + 8:.1f}" y2="{my + 8:.1f}" stroke="#b3202a" stroke-width="3.5"/>', f'<line x1="{mx - 8:.1f}" y1="{my + 8:.1f}" x2="{mx + 8:.1f}" y2="{my - 8:.1f}" stroke="#b3202a" stroke-width="3.5"/>']
        for v, (x, y) in at.items():
            big = v in 'AB'
            g.append(f'<circle cx="{x}" cy="{y}" r="{19 if big else 13 if v == "H" else 9}" fill="{"#222" if big else "#fff"}" stroke="#222" stroke-width="2.5"/>')
            if big or v == 'H':
                g.append(f'<text x="{x}" y="{y + 6}" text-anchor="middle" font-size="{17 if big else 14}" font-weight="600" fill="{"#fff" if big else "#222"}">{v if big else "H"}</text>')
        g += [f'<text x="330" y="425" text-anchor="middle" font-size="18">whole {float(C):.3f}, after the worst single cut {float(C - one[0]):.3f}</text>',
              f'<text x="330" y="453" text-anchor="middle" font-size="18" fill="#b3202a" font-weight="600">after the worst two cuts {float(low):.3f}</text>', '</g>']
        out += g
    assert facts[0][0] == facts[1][0] == F(6, 5) and facts[0][1] == facts[1][1] and facts[0][2] == F(15, 37) and facts[1][2] == F(52, 99)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1370 560" font-family="Segoe UI, Arial, sans-serif" fill="#222">', '<desc>AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.</desc>', '<rect width="100%" height="100%" fill="#ffffff"/>', *out,
           '<line x1="300" y1="535" x2="345" y2="535" stroke="#c2571a" stroke-width="7"/><text x="355" y="541" font-size="17">one wire: strength 1</text>',
           '<line x1="560" y1="535" x2="605" y2="535" stroke="#2563a8" stroke-width="5"/><text x="615" y="541" font-size="17">two paths of two wires: strength 1</text>',
           '<circle cx="945" cy="535" r="11" fill="#fff" stroke="#b3202a" stroke-width="2.5"/><text x="965" y="541" font-size="17">the two cuts that hurt most</text>', '</svg>']
    (Path(__file__).resolve().parent.parent / 'smallest_pair.svg').write_text('\n'.join(svg), encoding='utf-8', newline='\n')
    print('single losses, both boxes:', [str(x) for x in facts[0][1]])
    print('left after the worst two cuts:', facts[0][2], facts[1][2])


if __name__ == '__main__':
    main()
