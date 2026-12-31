"""Assemble mahjong/ : index.html, polices, icônes, manifest, service worker.
Usage : python3 outils/mahjong/assembler.py [dossier contenant noto-serif-sc/ et alegreya-sans/ (paquets npm @fontsource)]
Sans argument, seul index.html (et la version du cache) est refait."""
import sys, re, glob, shutil, subprocess
from pathlib import Path
ici = Path(__file__).parent; out = ici.parent.parent / 'mahjong'
for d in ('fonts', 'icons'): (out / d).mkdir(parents=True, exist_ok=True)
page = (ici / 'page.src.html').read_text(); mot = ''.join((ici / f).read_text() for f in ('moteur.js', 'ia.js', 'coach.js', 'lecons.js', 'duo.js'))
assert page.count('/*MOTEUR*/') == 1 and page.count('/*TUILES*/') == 1
v = re.search(r'APP_VERSION = (\d+)', page)[1]
html = page.replace('/*MOTEUR*/', mot)
zh = sorted({c for c in html if '\u3400' <= c <= '\u9fff'})
if len(sys.argv) > 1:
    from fontTools.ttLib import TTFont
    from fontTools import subset, merge
    pk = Path(sys.argv[1]); reste = set(zh); bouts = []
    for f in sorted(glob.glob(str(pk / 'noto-serif-sc/files/noto-serif-sc-chinese-simplified-900-normal-*.woff2'))):
        t = TTFont(f); h = {c for c in reste if ord(c) in t.getBestCmap()}
        if h:
            o = subset.Options(); o.layout_features = []; o.drop_tables += ['vhea', 'vmtx', 'VORG', 'GSUB', 'GPOS', 'BASE']; s = subset.Subsetter(o); s.populate(unicodes=[ord(c) for c in h]); s.subset(t); t.flavor = None; n = f'/tmp/zh{len(bouts)}.ttf'; t.save(n); bouts.append(n); reste -= h
    assert not reste, reste
    m = merge.Merger().merge(bouts); m.flavor = 'woff2'; m.save(out / 'fonts/zh-900.woff2')
    for w in (500, 800): shutil.copy(pk / f'alegreya-sans/files/alegreya-sans-latin-{w}-normal.woff2', out / 'fonts')
    import cairosvg
    for n in (180, 192, 512): cairosvg.svg2png(url=str(ici / 'icone.svg'), write_to=str(out / f'icons/icon-{n}.png'), output_width=n, output_height=n)
else:
    from fontTools.ttLib import TTFont
    m = {chr(u) for u in TTFont(out / 'fonts/zh-900.woff2').getBestCmap()}; assert set(zh) <= m, set(zh) - m
(out / 'index.html').write_text(html.replace('/*TUILES*/', (ici / 'tuiles.svg.txt').read_text()))
f = ['./', './index.html', './manifest.webmanifest'] + ['./' + str(x.relative_to(out)) for d in ('icons', 'fonts', 'lib') for x in sorted((out / d).iterdir())]
sw = (ici.parent.parent / 'grand-fond/sw.js').read_text()
sw = re.sub(r"const CACHE = .*?;", f"const CACHE = 'mahjong-v{v}';", sw); sw = re.sub(r"const FILES = \[.*?\];", 'const FILES = [\n' + ''.join(f"  '{x}',\n" for x in f) + '];', sw, flags=re.S)
sw = sw.replace('Grand Fond', 'Mah-jong du Sichuan').replace("'grand-fond-'", "'mahjong-'"); assert 'grand' not in sw.lower()
(out / 'sw.js').write_text(sw)
(out / 'manifest.webmanifest').write_text('''{
  "name": "Mah-jong du Sichuan",
  "short_name": "Mah-jong",
  "lang": "fr",
  "start_url": "./",
  "scope": "./",
  "display": "standalone",
  "orientation": "landscape",
  "background_color": "#1c3352",
  "theme_color": "#1c3352",
  "icons": [
    { "src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
''')
print('version', v, len(html), 'caractères,', len(zh), 'sinogrammes')
