"""Partie à deux téléphones : deux navigateurs, vrais QR codes lus par une caméra imitée, manches jouées, coupure, reprise, mode sans caméra.
Usage : python3 outils/mahjong/duo_test.py [dossier_captures]"""
import http.server, threading, functools, sys, pathlib, tempfile, base64, json
from playwright.sync_api import sync_playwright
rac = pathlib.Path(__file__).resolve().parents[2]; cap = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()); cap.mkdir(exist_ok=True, parents=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(rac))); threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_port}/mahjong/'; err = []
# caméra imitée : une image posée de travers sur un fond gris, comme un écran filmé
CAM = """(()=>{if(!navigator.mediaDevices)return;const o=navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);window.__poser=u=>{const i=new Image();i.onload=()=>window.__img=i;i.src=u};
navigator.mediaDevices.getUserMedia=async c=>{const v=await o(c);const k=document.createElement('canvas');k.width=1280;k.height=720;const x=k.getContext('2d');const t=setInterval(()=>{x.fillStyle='#556';x.fillRect(0,0,1280,720);if(window.__img){x.save();x.translate(660,350);x.rotate(.12);x.filter='blur(1.2px)';x.drawImage(__img,-210,-210,420,420);x.restore()}},60);const s=k.captureStream(20);s.getTracks()[0].addEventListener('ended',()=>clearInterval(t));window.__v=v;return s}})()"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
    def tel(nom):
        c = b.new_context(viewport={'width': 844, 'height': 390}, device_scale_factor=2, has_touch=True, is_mobile=True, permissions=['camera'], reduced_motion='reduce'); c.add_init_script(CAM); g = c.new_page()
        g.on('pageerror', lambda e: err.append(nom + ' ' + str(e))); g.on('console', lambda m: m.type == 'error' and err.append(nom + ' ' + m.text)); g.goto(url); g.add_style_tag(content=':root{--sl:59px!important;--sr:59px!important;--sb:21px!important}'); g.wait_for_timeout(400); return g
    h, i = tel('hôte'), tel('invité')
    def photo(g, n): g.screenshot(path=cap / f'duo-{n}.png')
    def montre(de, a): a.evaluate('u=>__poser(u)', 'data:image/png;base64,' + base64.b64encode(de.locator('.qr').screenshot()).decode())
    def relier(attente=0):
        h.wait_for_selector('.qr', timeout=9000); photo(h, '1-invitation'); montre(h, i); i.wait_for_selector('.qr', timeout=9000); photo(i, '2-reponse'); h.wait_for_timeout(attente)
        h.tap('[data-a=duo-scan]'); h.wait_for_timeout(300); photo(h, '3-scan'); montre(i, h); i.wait_for_selector('#jeu:not([hidden])', timeout=15000); i.evaluate('window.__img=null'); h.evaluate('window.__img=null')
    VIT = "for(const k in __game.DELAI)__game.DELAI[k]=15"
    def jouer(manches, stop=None):
        n = 0; faits = [0, 0]; k = 0
        while n < manches and k < 6000:
            k += 1; fini = h.evaluate("()=>__game.etat.phase==='fin'&&document.querySelector('#voile').classList.contains('on')")
            if fini:
                i.wait_for_function("__game.etat.phase==='fin'&&document.querySelector('#voile').classList.contains('on')", timeout=5000); photo(h, f'6-bilan-hote{n}'); photo(i, f'6-bilan-invite{n}')
                assert h.evaluate("__game.verifier(__game.etat).ok"); sh = h.evaluate("__game.etat.scores"); assert i.evaluate("__game.etat.scores") == sh[2:] + sh[:2]; assert i.locator('[data-a=suite]').count() == 0
                n += 1
                if n < manches: h.tap('[data-a=suite]'); h.wait_for_timeout(200)
                continue
            for q, g in enumerate((h, i)):
                e = g.evaluate("()=>{const s=__game.etat;if(!s||!__game.attend)return null;const c=JSON.stringify([s.j[1],s.j[2],s.j[3]].map(j=>j.main));return{a:__game.decider(s,0),ph:s.phase,cache:s.phase==='fin'||!/[0-9]/.test(c.replace(/-1/g,'')),f:s.j[0].fige}}")
                if not e: continue
                if q: assert e['cache'], 'main visible'
                a = e['a']; faits[q] += 1
                if faits[q] in (1, 2, 5): photo(g, f'5-{"invite" if q else "hote"}-{e["ph"]}')
                try:
                    if e['ph'] == 'echange':
                        for t in a['t']: g.locator(f"#main button[data-t='{t}']:not(.leve)").first.tap(timeout=1500)
                        g.tap('[data-act=donner]', timeout=1500)
                    elif e['ph'] == 'que': g.tap(f"[data-q='{a['que']}']", timeout=1500)
                    elif a['a'] == 'jeter' and not e['f']: s = f"#main button[data-t='{a['t']}']"; g.locator(s).last.tap(timeout=1500); g.locator(s + '.leve').tap(timeout=1500)
                    else: g.locator(f"[data-act={a['a']}]").first.tap(timeout=1500)
                except Exception as x: print('tap manqué', q, e['ph'], a, str(x)[:90])
            h.wait_for_timeout(10)
            if stop and faits[1] >= stop: return n, faits
        return n, faits
    # 1. deux scans, réponse lue 20 s plus tard
    h.tap('[data-a=duo]'); photo(h, '0-accueil'); i.tap('[data-a=duo]'); h.tap('[data-a=duo-inviter]'); h.tap('[data-mode=liu]'); h.tap('[data-a=commencer]'); i.tap('[data-a=duo-rejoindre]'); i.wait_for_timeout(500); photo(i, '1-rejoindre'); relier(20000); print('liaison par QR codes : ok')
    h.evaluate(VIT); i.evaluate(VIT); print('manches, décisions [hôte, invité] :', jouer(3))
    # 2. l'invité disparaît en pleine manche, puis reprise à l'identique
    h.tap('[data-a=suite]'); h.wait_for_timeout(300); jouer(1, stop=4); av = h.evaluate("JSON.stringify(__game.etat.scores.concat(__game.etat.mur.length))"); i.goto('about:blank'); h.wait_for_selector('#coupe.on', timeout=20000); photo(h, '7-coupure'); h.wait_for_timeout(4000); av = h.evaluate("JSON.stringify([__game.etat.scores,__game.etat.manche,__game.etat.j[2].main])")
    i.goto(url); i.wait_for_timeout(300); i.tap('[data-a=duo]'); i.tap('[data-a=duo-rejoindre]'); h.tap('#bRelier'); relier(); ap = h.evaluate("JSON.stringify([__game.etat.scores,__game.etat.manche,__game.etat.j[2].main])"); print(av, ap, h.evaluate('__game.etat.phase')) if av != ap else 0; assert av == ap; print('coupure puis reprise : ok'); h.evaluate(VIT); i.evaluate(VIT); print(jouer(1))
    # 3. coups falsifiés ou périmés envoyés par l'invité : ignorés
    h.tap('[data-a=suite]'); h.wait_for_timeout(300); h.wait_for_timeout(1200); av = h.evaluate("JSON.stringify(__game.etat)")
    i.evaluate("()=>{const c=cleCoup(__game.etat);for(const a of [{a:'hu'},{a:'jeter',t:3},{t:[1,1,1]},{t:'abc'},{t:[]},{que:9},{a:'finir'},{}])lien.envoyer({t:'coup',a,cle:c});lien.envoyer({t:'coup',a:{t:[0,1,2]},cle:'vieux'});lien.envoyer({t:'coup'});lien.envoyer(null);lien.envoyer({t:'etat',v:{}})}"); h.wait_for_timeout(800); assert av == h.evaluate("JSON.stringify(__game.etat)"); print('coups illégaux ou périmés : ignorés')
    # 4. départ de l'invité ; la partie seule de l'hôte n'est pas touchée ; code texte
    i.tap('#bMenu'); photo(i, '8-menu-invite'); i.tap('#volet [data-a=accueil]'); h.wait_for_selector('#coupe.on', timeout=5000); assert 'a quitté' in h.inner_text('#coupeTxt'); h.tap('#bLaisser'); assert not h.is_visible('#bReprendre')
    h.tap('[data-a=duo]'); photo(h, '9-reprendre'); h.tap('[data-a=duo-reprendre]'); h.wait_for_selector('.qr'); h.tap('[data-a=duo-texte]'); photo(h, '9-texte'); i.tap('[data-a=duo]'); i.tap('[data-a=duo-rejoindre]'); i.tap('[data-a=duo-texte]'); i.fill('#recu', 'faux'); i.tap('#bValider'); assert 'pas le bon' in i.inner_text('#msg'); i.fill('#recu', h.input_value('#code')); i.tap('#bValider'); i.wait_for_selector('.qr'); i.tap('[data-a=duo-texte]'); h.fill('#recu', i.input_value('#code')); h.tap('#bValider'); i.wait_for_selector('#jeu:not([hidden])', timeout=15000); print('liaison par texte : ok')
    # 5. lien ouvert par l'appareil photo
    i.tap('#bMenu'); i.tap('#volet [data-a=accueil]'); h.wait_for_selector('#coupe.on'); h.tap('#bRelier'); h.wait_for_selector('.qr'); inv = h.evaluate("__game.invitation"); j = tel('photo'); j.goto('about:blank'); j.goto(inv); j.wait_for_selector('.qr'); h.tap('[data-a=duo-scan]'); h.evaluate('window.__img=null'); montre(j, h); j.wait_for_selector('#jeu:not([hidden])', timeout=15000); print('invitation ouverte par l’appareil photo : ok')
    b.close()
print('erreurs :', err)
