"""Test écran : serveur local, iPhone simulé (Chromium), partie complète au doigt, code, hors ligne.
Usage, depuis la racine du dépôt : python3 outils/grand_fond/ecran.py [dossier_captures]"""
import time, http.server, threading, functools, sys, os, pathlib, tempfile
from playwright.sync_api import sync_playwright
rac = pathlib.Path(__file__).resolve().parents[2]
cap = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()); cap.mkdir(exist_ok=True, parents=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(rac)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_port}/grand-fond/'
err = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    # 2 humains + 4 IA
    def ctx(w=390, h=844): return b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, has_touch=True, is_mobile=True)
    c = ctx(); g = c.new_page()
    g.on('pageerror', lambda e: err.append(str(e))); g.on('console', lambda m: m.type == 'error' and err.append(m.text)); g.on('response', lambda r: r.status >= 400 and err.append(f'{r.status} {r.url}'))
    g.goto(url); g.wait_for_timeout(700); g.screenshot(path=cap / '1-titre.png')
    g.tap('#bNouvelle'); g.tap('#bAjout'); g.tap('#bAjout'); g.locator('.lig').nth(1).locator('[data-t=h]').tap(); g.locator('.lig input').first.fill('Élise'); g.screenshot(path=cap / '2-equipage.png')
    g.tap('#bPlonger'); vus = {}; petits = set(); recharge = False; debut = time.time()
    for k in range(6000):
        e = g.evaluate("""()=>{const s=__game.etat;return s&&{ph:s.phase,h:!s.joueurs[s.tour].ia,v:document.querySelector('#voile').classList.contains('on'),pl:s.plongee,L:s.joueurs[s.tour].charge.length,occ:occupeUI}}""")
        if e['v']:
            n = f"bilan{e['pl']}"
            if n not in vus: vus[n] = 1; g.wait_for_timeout(150); g.screenshot(path=cap / f'4-{n}.png')
            if e['ph'] == 'fin': break
            g.tap('[data-a=suite]'); g.wait_for_timeout(100); continue
        q = g.locator('#bLancer, .opt, [data-case], [data-poser]')
        if q.count() and not e['occ'] and e['h'] and e['ph'] in ('lancer', 'des', 'case'):
            n = e['ph'] + ('-charge' if e['L'] else '')
            if n not in vus and e['pl'] < 3: vus[n] = 1; g.wait_for_timeout(250); g.screenshot(path=cap / f'3-{n}.png')
            petits |= set(g.evaluate("""()=>[...document.querySelectorAll('#jeu button')].filter(x=>x.offsetParent).map(x=>[x,x.getBoundingClientRect()]).filter(([x,r])=>r.width<44||r.height<44||r.right>innerWidth+1||r.bottom>innerHeight+1).map(([x,r])=>(x.id||x.className||x.textContent)+' '+Math.round(r.width)+'x'+Math.round(r.height))"""))
            if not recharge and e['pl'] == 2:
                recharge = True; av = g.evaluate("JSON.stringify(__game.etat)"); g.reload(); g.wait_for_timeout(300); g.tap('#bReprendre'); g.wait_for_timeout(200)
                assert av == g.evaluate("JSON.stringify(__game.etat)"), 'reprise différente'; print('reprise après rechargement : ok'); continue
            a = g.evaluate("__game.decider(__game.etat)")
            try:
                if e['ph'] == 'lancer':
                    if a.get('demi'): g.tap('[data-d="1"]', timeout=800)
                    if a.get('boost'): g.tap('#bBoost', timeout=800)
                    g.tap('#bLancer', timeout=800)
                elif e['ph'] == 'des': g.tap(f".cible[data-n='{a['n']}']" if k % 2 else f".opt[data-n='{a['n']}']", timeout=800)
                elif a.get('poser') is not None: g.tap(f"[data-poser='{a['poser']}']", timeout=800)
                else: g.tap('[data-case=prendre]' if a.get('prendre') else '[data-case=non]', timeout=800)
            except Exception as x: print('tap manqué', e, str(x)[:200])
        elif e['pl'] == 2 and 'ia' not in vus and not e['h']: vus['ia'] = 1; g.screenshot(path=cap / '3-ia.png')
        g.wait_for_timeout(40)
    print(f'durée {time.time() - debut:.0f} s (joueurs humains instantanés)')
    print('partie terminée :', e['ph'], '| écrans vus', sorted(vus), '| cibles hors norme', petits)
    g.tap('[data-a=rejouer]'); g.wait_for_timeout(2500); g.tap('#bMenu'); g.wait_for_timeout(100); g.screenshot(path=cap / '5-menu.png'); g.tap('[data-a=sauvegarde]'); g.wait_for_timeout(300)
    code = g.input_value('#code'); g.fill('#code', 'nimporte'); g.tap('#bImport'); g.wait_for_timeout(100); assert 'pas une sauvegarde' in g.inner_text('#msg')
    g.evaluate("localStorage.clear()"); g.fill('#code', code)
    with g.expect_navigation(): g.tap('#bImport')
    g.wait_for_timeout(400); assert g.is_visible('#bReprendre'); print('export puis import : ok,', len(code), 'caractères')
    print('service worker :', g.evaluate("navigator.serviceWorker.ready.then(r=>!!r.active)")); g.wait_for_timeout(500)
    srv.shutdown(); srv.server_close(); c.set_offline(True); g.reload(); g.wait_for_timeout(500); g.tap('#bReprendre'); g.wait_for_timeout(600)
    print('hors ligne : ok, polices', g.evaluate("[...document.fonts].filter(f=>f.status==='loaded').length"))
    g.set_viewport_size({'width': 375, 'height': 667}); g.wait_for_timeout(500); g.screenshot(path=cap / '6-petit.png')
    b.close()
print('erreurs :', [e for e in err if 'ERR_INTERNET' not in e and 'ERR_CONN' not in e])
