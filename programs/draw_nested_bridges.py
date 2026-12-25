# AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.
"""Draws the two ladders of the theorem for k = 2.  The percentages in the drawing are computed here.
usage: python draw_nested_bridges.py     writes nested_bridges.svg one folder up"""
from fractions import Fraction as F
from pathlib import Path

from nested_bridges import fuses, kinds, left, theorem

K, L, H = 2, 487, 12698
TOP, LOW = 60, 230
X = {'S': 60, 'a2': 330, 'a1': 570, 'a0': 810, 'b2': 330, 'b1': 570, 'b0': 810}
AT = {p: (x, TOP if p[0] in 'Sa' else LOW) for p, x in X.items()}
RAILS = [('S', 'a2', 'H'), ('a2', 'a1', 'L'), ('a1', 'a0', 'L'), ('b2', 'b1', 'L'), ('b1', 'b0', 'L')]
GREY, RED, INK, ONE, TWO = '#c3c8cf', '#b3202a', '#222', '#c2571a', '#2563a8'


def line(a, b, col, wide, more=''):
    (x1, y1), (x2, y2) = a, b
    return f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="{wide}" stroke-linecap="round"{more}/>'


def between(a, b, part):
    return AT[a][0] + part * (AT[b][0] - AT[a][0]), AT[a][1] + part * (AT[b][1] - AT[a][1])


def text(x, y, words, size=17, col=INK, more=''):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" font-size="{size}" fill="{col}"{more}>{words}</text>'


def cross(x, y):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="#fff" stroke="{RED}" stroke-width="2.5"/>'
            f'<path d="M{x - 7:.0f} {y - 7:.0f}l14 14m0 -14l-14 14" stroke="{RED}" stroke-width="3.2" stroke-linecap="round"/>')


def panel(box, share):
    g = [text(60, -12, f'Network {box}', 21, INK, ' font-weight="600"')]
    for i in (2, 1):                                                           # the rungs of gate i: a long thin arm and the fuse
        g.append(line(AT[f'a{i}'], AT[f'b{i - 1}'], '#8a9099', 1.6, ' stroke-dasharray="7 5"'))
        g.append(line(AT[f'b{i}'], AT[f'a{i - 1}'], RED, 3))
        x, y = between(f'a{i}', f'b{i - 1}', 0.66)
        g.append(text(x + 32, y - 2, 'L · L', 16, '#555'))
    g += [line(AT[a], AT[b], GREY, 15) for a, b, _ in RAILS]
    g += [text((AT[a][0] + AT[b][0]) / 2, AT[a][1] - 15 if AT[a][1] == TOP else AT[a][1] + 29, n, 17, '#555') for a, b, n in RAILS]
    (x, y1), (_, y2) = AT['a0'], AT['b0']
    if box == 1:
        g.append(line((x, y1), (x, y2), ONE, 4))
        g += [line((x, y2), (x + 75, y2 + d), '#8a9099', 2, ' stroke-dasharray="4 5"') for d in (-13, 0, 13)]
        g.append(text(x + 66, (y1 + y2) / 2 + 6, 'one wire', 17, ONE))
    else:
        g += [line((x + d, y1), (x + d, y2), TWO, 3) for d in (-9, -3, 3, 9)]
        g.append(text(x + 66, (y1 + y2) / 2 + 6, '4 paths', 17, TWO))
    g += [cross(*between(f'b{i}', f'a{i - 1}', 0.3)) for i in (2, 1)] + [cross(x if box == 1 else x - 9, y1 + 0.3 * (y2 - y1))]
    for p, (px, py) in AT.items():
        port = p in ('S', 'b2')
        g.append(f'<circle cx="{px}" cy="{py}" r="{17 if port else 7}" fill="{INK if port else "#fff"}" stroke="{INK}" stroke-width="2.5"/>')
        if port:
            g.append(text(px, py + 6, 'A' if p == 'S' else 'B', 17, '#fff', ' font-weight="600"'))
    g.append(text(170, 150, 'after any one or two cuts:', 17))
    g.append(text(170, 172, 'the same reading in both', 17))
    g.append(text(170, 204, 'after the three marked cuts:', 17, RED, ' font-weight="600"'))
    g.append(text(170, 226, f'{100 * float(share):.0f}% is left', 17, RED, ' font-weight="600"'))
    return g


def main():
    worst = theorem(K, L, H)
    whole = next(kinds(K, L, H, 0))
    marked = fuses(K, L, H), left(K, L, H, [p for p in whole if not (p[0][0] == 'b' and p[1][0] == 'a')], F(K + 1, K + 2))
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 690" font-family="Segoe UI, Arial, sans-serif">', '<desc>AI-generated (model: Claude Opus 5.6, by Anthropic), not checked by a person.</desc>', '<rect width="100%" height="100%" fill="#ffffff"/>']
    for box, share in zip((1, 2), marked):
        svg += [f'<g transform="translate(10,{50 + 310 * (box - 1)})">', *panel(box, share), '</g>']
    svg += [line((60, 662), (100, 662), GREY, 15), f'<text x="112" y="668" font-size="16" fill="{INK}">strong line</text>', line((225, 662), (265, 662), RED, 3), f'<text x="277" y="668" font-size="16" fill="{INK}">single wire (fuse)</text>',
            line((440, 662), (480, 662), '#8a9099', 1.6, ' stroke-dasharray="7 5"'), f'<text x="492" y="668" font-size="16" fill="{INK}">one long path of L · L wires</text>',
            f'<text x="720" y="668" font-size="16" fill="{INK}">L = {L}, H = {H:,}</text>', '</svg>']
    (Path(__file__).resolve().parent.parent / 'nested_bridges.svg').write_text('\n'.join(svg), encoding='utf-8', newline='\n')
    print(f'worst three cuts: {float(worst[0]):.4f} and {float(worst[1]):.4f}; the marked three: {float(marked[0]):.4f} and {float(marked[1]):.4f}')


if __name__ == '__main__':
    main()
