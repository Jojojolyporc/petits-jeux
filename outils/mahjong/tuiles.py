"""Dessine les 27 tuiles (symboles SVG) et l'icône. Entrée : dossier du paquet npm @fontsource/noto-serif-sc (OFL) pour les caractères.
Usage : python3 tuiles.py <noto-serif-sc> ; écrit tuiles.svg.txt"""
import sys, glob
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
R, V, B, N = '#c8321f', '#1f7a4d', '#1f4e96', '#1b2333'
F = {}
for f in glob.glob(sys.argv[1] + '/files/noto-serif-sc-chinese-simplified-900-normal-*.woff2'):
    t = TTFont(f)
    for u in t.getBestCmap(): F.setdefault(chr(u), t)
def glyphe(c, x, y, w, h, coul):
    """caractère c ajusté dans la boîte x,y,w,h"""
    t = F[c]; gs = t.getGlyphSet(); g = gs[t.getBestCmap()[ord(c)]]; b = BoundsPen(gs); g.draw(b); x0, y0, x1, y1 = b.bounds
    sx, sy = w / (x1 - x0), h / (y1 - y0)
    if c == '一': sy = sx = w / (x1 - x0); y += (h - (y1 - y0) * sy) / 2
    p = SVGPathPen(gs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')); g.draw(TransformPen(p, (sx, 0, 0, -sy, x - x0 * sx, y + y1 * sy)))
    return f'<path fill="{coul}" d="{p.getCommands()}"/>'
def rond(x, y, r, c):
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x}" cy="{y}" r="{r*.68:.1f}" fill="none" stroke="#fbf7e9" stroke-width="{r*.17:.1f}"/>'
    return o + f'<circle cx="{x}" cy="{y}" r="{r*.2:.1f}" fill="#fbf7e9"/>'
def tige(x, y, c, h=20, a=0, l=8):
    m = f' transform="rotate({a} {x} {y})"' if a else ''; t = y - h / 2
    return (f'<g{m}><rect x="{x-l/2:.1f}" y="{t:.1f}" width="{l}" height="{h}" rx="{l*.45:.1f}" fill="{c}"/>'
            f'<rect x="{x-l*.72:.1f}" y="{y-1.7:.1f}" width="{l*1.44:.1f}" height="3.4" rx="1.6" fill="{c}"/>'
            f'<path d="M{x} {t+3:.1f}V{y-3:.1f}M{x} {y+3:.1f}V{t+h-3:.1f}" stroke="#fbf7e9" stroke-width="1.5" stroke-linecap="round"/></g>')
sym = []
for i, c in enumerate('一二三四五六七八九'): sym.append(glyphe(c, 13, 8, 34, 26, N) + glyphe('萬', 12, 40, 36, 33, R))
# bambous
oiseau = (f'<path d="M30 20c9 1 15 9 14 19-1 11-8 18-16 19-7 0-12-5-12-12 0-8 5-11 6-17 1-5 3-9 8-9z" fill="{V}"/>'
          f'<path d="M20 45c-2 9-7 17-13 23 8 0 14-3 18-8 0 5-1 9-3 13 6-3 10-9 11-17z" fill="{B}"/>'
          f'<path d="M30 33c8 0 12 5 11 12-1 7-7 11-13 10-4-6-3-17 2-22z" fill="{R}"/><path d="M31 38c5 0 7 3 7 7M29 43c4 0 6 3 6 7" stroke="#fbf7e9" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
          f'<circle cx="31" cy="17" r="9" fill="{V}"/><path d="M39 14l10 3-10 4z" fill="{R}"/><circle cx="33.500" cy="15" r="2.200" fill="#fbf7e9"/><path d="M27 9c-1-4-4-5-7-5 1 4 3 6 6 7z" fill="{R}"/>'
          f'<path d="M32 57v12M37 55v14M28 71h14" stroke="{R}" stroke-width="2.200" stroke-linecap="round" fill="none"/>')
G = {2: [(30, 24, V), (30, 56, V)], 3: [(30, 24, V), (19, 56, V), (41, 56, V)], 4: [(19, 24, V), (41, 24, V), (19, 56, V), (41, 56, V)],
     5: [(16, 24, V), (44, 24, V), (30, 40, R), (16, 56, V), (44, 56, V)], 6: [(x, y, V) for y in (24, 56) for x in (15, 30, 45)],
     7: [(30, 15, R)] + [(x, y, V) for y in (40, 65) for x in (15, 30, 45)], 9: [(x, y, R if x == 30 else V) for y in (15, 40, 65) for x in (15, 30, 45)]}
for n in range(1, 10):
    if n == 1: sym.append(oiseau)
    elif n == 8: sym.append(''.join(tige(x, y, V, 25, a, 6.6) for x, y, a in [(12, 23, 0), (48, 23, 0), (24, 23, 28), (36, 23, -28), (12, 57, 0), (48, 57, 0), (24, 57, -28), (36, 57, 28)]))
    else: sym.append(''.join(tige(x, y, c, 21 if n in (7, 9) else 26 if n != 5 else 24) for x, y, c in G[n]))
# cercles
g1 = f'<circle cx="30" cy="40" r="22" fill="{B}"/><circle cx="30" cy="40" r="17.500" fill="#fbf7e9"/>' + ''.join(f'<ellipse cx="30" cy="28.500" rx="3.600" ry="5.500" fill="{V}" transform="rotate({a} 30 40)"/>' for a in range(0, 360, 45)) + f'<circle cx="30" cy="40" r="6.500" fill="{R}"/><circle cx="30" cy="40" r="2" fill="#fbf7e9"/>'
C = {2: [(30, 22, 12, V), (30, 58, 12, B)], 3: [(15, 17, 9.5, B), (30, 40, 9.5, R), (45, 63, 9.5, V)], 4: [(17, 22, 10.5, B), (43, 22, 10.5, V), (17, 58, 10.5, V), (43, 58, 10.5, B)],
     5: [(15, 18, 9.2, B), (45, 18, 9.2, V), (30, 40, 9.2, R), (15, 62, 9.2, V), (45, 62, 9.2, B)], 6: [(18, 16, 9, V), (42, 16, 9, V), (18, 42, 9, R), (42, 42, 9, R), (18, 64, 9, R), (42, 64, 9, R)],
     7: [(13, 11, 7.2, V), (30, 19, 7.2, V), (47, 27, 7.2, V), (18, 47, 8, R), (42, 47, 8, R), (18, 67, 8, R), (42, 67, 8, R)], 8: [(x, y, 8, B) for y in (13, 31, 49, 67) for x in (18, 42)],
     9: [(x, y, 7.6, c) for y, c in ((15, V), (40, R), (65, B)) for x in (12, 30, 48)]}
for n in range(1, 10): sym.append(g1 if n == 1 else ''.join(rond(*q) for q in C[n]))
ici = Path(__file__).parent
(ici / 'tuiles.svg.txt').write_text('<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + ''.join(f'<symbol id="t{i}" viewBox="0 0 60 80">{s}</symbol>' for i, s in enumerate(sym)) + '</svg>')
# icône : une tuile 萬 posée sur l'indigo
an = ''.join(f'<circle cx="256" cy="256" r="{r}" fill="none" stroke="#dfe7ee" stroke-opacity="{o}" stroke-width="{w}" stroke-dasharray="{d}"/>' for r, o, w, d in [(246, .28, 14, '20 12'), (216, .16, 8, '9 9'), (290, .22, 16, '26 16'), (336, .16, 14, '20 16')])
(ici / 'icone.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#1f3d63"/>{an}<rect x="128" y="86" width="256" height="350" rx="34" fill="#1d6b4b"/><rect x="128" y="76" width="256" height="338" rx="34" fill="#d6cba6"/><rect x="128" y="66" width="256" height="334" rx="34" fill="#fbf7e9"/><g transform="translate(103 28) scale(5.1)">{glyphe("中" if False else "川", 13, 13, 34, 26, N)}{glyphe("麻", 11, 41, 38, 29, R)}</g></svg>')
print(len((ici / 'tuiles.svg.txt').read_text()), 'octets')
