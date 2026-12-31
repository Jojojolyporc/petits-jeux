"""Tutoriel au doigt : les 10 leçons (une erreur puis la bonne réponse), puis les 4 manches guidées, avec mesures d'écran.
Usage : python3 outils/mahjong/tuto_test.py [dossier_captures]"""
import http.server, threading, functools, sys, pathlib, tempfile, re
from playwright.sync_api import sync_playwright
rac = pathlib.Path(__file__).resolve().parents[2]; cap = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()); cap.mkdir(exist_ok=True, parents=True)
MES = re.search(r'MES = """(.*?)"""', (pathlib.Path(__file__).parent / 'ecran.py').read_text(), re.S)[1]
LEC = """()=>{const o=[],e=document.querySelector('#lecon'),H=innerHeight,z=['.haut','#lDis','#lVue','#lMain','#lBas'].map(q=>[q,e.querySelector(q)]).filter(x=>x[1].offsetParent).map(([q,x])=>[q,x.getBoundingClientRect(),x]);
 for(const[q,r,x]of z){if(r.bottom>H-21)o.push('trop bas '+q+' '+Math.round(r.bottom));if(x.scrollHeight>x.clientHeight+3&&q!=='#lMain')o.push('déborde '+q);if(x.scrollWidth>x.clientWidth+3)o.push('trop large '+q)}
 for(let i=0;i<z.length-1;i++)if(z[i][1].bottom>z[i+1][1].top+1)o.push('chevauche '+z[i][0]);for(const b of e.querySelectorAll('button')){const r=b.getBoundingClientRect();if(b.offsetParent&&(r.width<43.5||r.height<43.5))o.push('petit '+(b.id||b.className)+Math.round(r.width)+'x'+Math.round(r.height));if(r.right>innerWidth)o.push('sort '+b.textContent)}return o}"""
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(rac))); threading.Thread(target=srv.serve_forever, daemon=True).start()
err = []; soucis = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for (w, h), Z in (((844, 390), ':root{--sl:59px!important;--sr:59px!important;--sb:21px!important}'), ((812, 375), ':root{--sl:50px!important;--sr:50px!important;--sb:21px!important}'), ((667, 375), '')):
        g = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, has_touch=True, is_mobile=True, reduced_motion='reduce').new_page(); g.on('pageerror', lambda e: err.append(str(e))); g.on('console', lambda m: m.type == 'error' and err.append(m.text))
        g.goto(f'http://127.0.0.1:{srv.server_port}/mahjong/'); Z and g.add_style_tag(content=Z); g.wait_for_timeout(400)
        def photo(n): g.screenshot(path=cap / f'{w}-{n}.png')
        def note(l, n):
            for x in l:
                if f'{w} {x}' not in soucis: soucis[f'{w} {x}'] = n; photo('souci-' + n)
        photo('titre'); note(g.evaluate(MES), 'titre'); g.tap('#titre [data-a=tuto]'); photo('liste'); note(g.evaluate(MES), 'liste'); g.tap('.tete .p'); n = 0
        while g.is_visible('#lecon'):
            n += 1; nom = g.inner_text('#lTitre')[:2].strip('. ') + '-' + g.inner_text('#lPas')[0]; note(g.evaluate(LEC), nom); photo('L' + nom)
            t = g.evaluate("""()=>{const e=__game.lecon,T=[...document.querySelectorAll('#lMain button')].map(b=>+b.dataset.t);if(e.opts)return{o:e.juste,f:(e.juste+1)%e.opts.length};if(!e.choisir&&!e.jeter)return null;const n=e.choisir||1;let ok=null,ko=null;(function f(i,a){if(a.length===n){if(e.ok(a.map(x=>T[x])))ok=ok||a;else ko=ko||a;return}for(let k=i;k<T.length;k++)f(k+1,[...a,k])})(0,[]);return{ok,ko,j:!!e.jeter}}""")
            if t:
                def tuiles(l):
                    for x in l:
                        g.tap(f"#lMain [data-i='{x}']")
                        if t['j']: g.tap(f"#lMain [data-i='{x}']")
                g.tap(f"[data-o='{t['f']}']") if 'o' in t else tuiles(t['ko']); assert g.locator('#lMsg.non').count() and not g.locator('#lSuite').count(), nom; note(g.evaluate(LEC), nom + '-faux')
                g.tap(f"[data-o='{t['o']}']") if 'o' in t else tuiles(t['ok']); assert g.locator('#lMsg.oui').count(), nom; note(g.evaluate(LEC), nom + '-bon'); photo('L' + nom + '-bon')
            g.tap('#lSuite')
        print(w, 'étapes', n, 'leçons faites', g.evaluate("JSON.parse(localStorage['mahjong-sichuan:save']).tuto.lecons.length")); vus = {}
        for m in range(1, 5):
            photo(f'G{m}-0'); g.tap('[data-a=guider]'); g.evaluate("for(const k in __game.DELAI)__game.DELAI[k]=15"); k = 0; rem = 0
            while True:
                e = g.evaluate("()=>{const s=__game.etat;return{ph:s.phase,at:__game.attend,g:s.guide,v:document.querySelector('#voile').classList.contains('on'),d:document.querySelector('#dire').innerText,n:document.querySelectorAll('#jeu .conseil').length,s:s.j[0].sorti}}"); k += 1; assert e['g'] == m
                if e['v']: break
                rem += 'te servait' in e['d']
                if 'Tu attends' in e['d'] and f'{m}a' not in vus: vus[f'{m}a'] = 1; photo(f'G{m}-attente')
                if 'te servait' in e['d'] and 'r' not in vus: vus['r'] = 1; photo('G2-remarque')
                if not e['at']: g.wait_for_timeout(15); continue
                if m == 2 and k % 3 == 0 and g.locator('[data-act=conseil]').count(): note(g.evaluate(MES), 'G2'); g.tap('[data-act=conseil]'); assert g.locator('#jeu .conseil').count() and not g.locator('[data-act=conseil]').count(); e['n'] = 1; photo('G2-conseil') if 'c' not in vus else 0; vus['c'] = 1
                assert (e['n'] > 0) == (m == 1 or (m == 2 and e['n'] > 0)), (m, e)
                cle = f"{m}{e['ph']}"
                if cle not in vus or k % 25 == 0: vus[cle] = 1; photo(f"G{m}-{e['ph']}{k // 25}"); note(g.evaluate(MES), cle)
                if m == 1: a = g.evaluate("__game.conseil(__game.etat).a")
                elif m == 2: a = g.evaluate("()=>{const s=__game.etat;if(s.phase!=='tour')return __game.conseil(s).a;const o=__game.options(s,0);return{a:'jeter',t:o.def[o.def.length>>1]}}")
                else: a = g.evaluate("__game.decider(__game.etat,0)")
                if e['ph'] == 'echange':
                    for x in a['t']: g.locator(f"#main button[data-t='{x}']:not(.leve)").first.tap()
                    g.tap('[data-act=donner]')
                elif e['ph'] == 'que': g.tap(f"[data-q='{a['que']}']")
                elif a['a'] == 'jeter': q = f"#main button[data-t='{a['t']}']"; g.locator(q).last.tap(); g.locator(q + '.leve').tap()
                else: g.locator(f"#actions [data-act={a['a']}]" + (f"[data-t='{a['t']}']" if a.get('t') is not None else '')).first.tap()
                if m == 2 and k > 5 and 'reprise' not in vus: vus['reprise'] = 1; g.wait_for_timeout(200); g.reload(); Z and g.add_style_tag(content=Z); g.tap('#titre [data-a=tuto]'); g.tap('[data-n="0"]'); g.evaluate("for(const k in __game.DELAI)__game.DELAI[k]=15")
            photo(f'G{m}-bilan'); note(g.evaluate(MES), 'bilan'); print('  manche guidée', m, 'finie, remarques vues', rem); g.tap('[data-a=suite]')
        photo('fin'); g.tap('[data-a=fermer]'); assert not g.is_visible('#bReprendre'); g.tap('#titre [data-a=tuto]'); photo('liste-fin')
    b.close()
print('constats :', *([f'{k} ({v})' for k, v in soucis.items()] or ['aucun']), sep='\n  '); print('erreurs :', err)
