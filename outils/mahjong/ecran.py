"""Test écran : iPhone simulé en paysage (Chromium), zones sûres imitées, manches jouées au doigt, sauvegarde, hors ligne.
Usage : python3 outils/mahjong/ecran.py [dossier_captures] [zhan|liu]"""
import time, http.server, threading, functools, sys, pathlib, tempfile
from playwright.sync_api import sync_playwright
rac = pathlib.Path(__file__).resolve().parents[2]
cap = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()); cap.mkdir(exist_ok=True, parents=True)
mode = sys.argv[2] if len(sys.argv) > 2 else 'zhan'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(rac.parent)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_port}/{rac.name}/mahjong/'
ZONES = ':root{--sl:59px!important;--sr:59px!important;--sb:21px!important;--st:6px!important}'
MES = """()=>{const v=document.querySelector('#voile').classList.contains('on');const vis=[...document.querySelectorAll(v?'#voile button':'#jeu:not([hidden]) button,#titre:not([hidden]) button')].filter(x=>x.offsetParent);
 const R=vis.map(x=>[x,x.getBoundingClientRect()]);const nom=x=>x.id||x.dataset.act||x.dataset.a||x.className||x.textContent.slice(0,15);const o=[];
 for(const[x,r]of R){if(r.width<43.5||r.height<43.5)o.push('petit '+nom(x)+' '+Math.round(r.width)+'x'+Math.round(r.height));if(!v&&(r.left<0||r.right>innerWidth||r.bottom>innerHeight||r.top<0))o.push('hors écran '+nom(x))}
 for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){const a=R[i][1],b=R[j][1];if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)o.push('chevauche '+nom(R[i][0])+'/'+nom(R[j][0]))}
 if(!v&&!document.querySelector('#jeu').hidden){const M=document.querySelector('#main').getBoundingClientRect();for(const s of['#s0','#s1','#s2','#s3','#d0','#d1','#d2','#d3']){const e=document.querySelector(s),r=e.getBoundingClientRect();if(e.scrollWidth>e.clientWidth+1)o.push('déborde '+s);for(const t of e.querySelectorAll('.t')){const q=t.getBoundingClientRect();if(q.bottom>M.top+12)o.push('sous la main '+s);}}
 const Z=['#d0','#d1','#d2','#d3','#s1','#s3','#s0','#s2','#bMenu'].map(s=>[s,[...document.querySelectorAll(s.startsWith('#d')?s+' .t':s)].map(t=>t.getBoundingClientRect())]);for(let i=0;i<Z.length;i++)for(let j=i+1;j<Z.length;j++)if(Z[i][1].some(a=>Z[j][1].some(b=>a.left<b.right-2&&b.left<a.right-2&&a.top<b.bottom-2&&b.top<a.bottom-2)))o.push('recouvre '+Z[i][0]+'/'+Z[j][0]);}
 return [...new Set(o)]}"""
err = []; soucis = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for (w, h), zones in (((844, 390), ZONES), ((667, 375), ''), ((812, 375), ZONES)):
        c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, has_touch=True, is_mobile=True, reduced_motion='reduce'); g = c.new_page()
        g.on('pageerror', lambda e: err.append(str(e))); g.on('console', lambda m: m.type == 'error' and err.append(m.text)); g.on('response', lambda r: r.status >= 400 and err.append(f'{r.status} {r.url}')); g.on('request', lambda r: url.split('/petits')[0] not in r.url and not r.url.startswith(('data:', 'blob:')) and err.append('externe ' + r.url))
        g.goto(url); zones and g.add_style_tag(content=zones); g.wait_for_timeout(600); n0 = f'{w}-{mode}-'
        def photo(n): g.screenshot(path=cap / f'{n0}{n}.png')
        def mesure(n):
            for s in g.evaluate(MES):
                if f'{w} {s}' not in soucis: soucis[f'{w} {s}'] = n; photo(f'souci{len(soucis)}')
        photo('1-titre'); mesure('titre'); g.tap('#bNouvelle'); g.tap(f'[data-mode={mode}]'); photo('2-reglage'); mesure('reglage'); g.tap('[data-a=commencer]')
        g.evaluate("for(const k in __game.DELAI)__game.DELAI[k]=k==='hu'?300:15"); vus = {}; manches = 0; recharge = False; k = 0; taps = 0
        while manches < (6 if w == 844 else 3) and k < 9000:
            k += 1; e = g.evaluate("()=>{const s=__game.etat;return s&&{ph:s.phase,at:__game.attend,v:document.querySelector('#voile').classList.contains('on'),m:s.mur.length,man:s.manche,hu:s.j[0].hu.length,vol:s.rep&&s.rep.vol}}")
            if e['v']:
                g.wait_for_timeout(60); photo(f'6-bilan{manches}'); mesure('bilan'); g.evaluate("(v=>v.scrollHeight>v.clientHeight+2)(document.querySelector('#volet'))") and soucis.setdefault(f'{w} bilan à faire défiler', manches); assert g.evaluate("__game.verifier(__game.etat).ok"); manches += 1
                if manches < 6: g.tap('[data-a=suite]')
                continue
            if g.locator('.bulle').count() and 'bulle' not in vus: vus['bulle'] = 1; g.wait_for_timeout(250); photo('5-bulle')
            if not e['at']: g.wait_for_timeout(15); continue
            a = g.evaluate("__game.decider(__game.etat,0)"); n = e['ph'] + (str(e['m'] // 14) if e['ph'] == 'tour' else '') + ('hu' if a.get('a') == 'hu' else '')
            if n not in vus: vus[n] = 1; g.wait_for_timeout(250); photo('3-' + n)
            mesure(n)
            if not recharge and manches == 1 and e['ph'] == 'tour' and w == 844:
                recharge = True; av = g.evaluate("JSON.stringify(__game.etat)"); g.reload(); g.add_style_tag(content=zones); g.wait_for_timeout(300); g.tap('#bReprendre'); g.wait_for_timeout(150)
                assert av == g.evaluate("JSON.stringify(__game.etat)"); print('reprise après rechargement : ok'); g.evaluate("for(const k in __game.DELAI)__game.DELAI[k]=k==='hu'?300:15"); continue
            if e['ph'] == 'echange':
                for t in a['t']: g.locator(f"#main button[data-t='{t}']:not(.leve)").first.tap()
                photo('3-echange-choisi') if 'ec' not in vus else 0; vus['ec'] = 1; g.tap('[data-act=donner]')
            elif e['ph'] == 'que': g.tap(f"[data-q='{a['que']}']")
            elif a['a'] == 'jeter' and not (e['hu'] and g.locator('[data-act=jeter]').count()):
                q = f"#main button[data-t='{a['t']}']"; g.locator(q).last.tap()
                if 'leve' not in vus: vus['leve'] = 1; g.wait_for_timeout(150); photo('4-leve')
                g.locator(q + '.leve').tap()
            else: g.locator(f"[data-act={a['a']}]" + (f"[data-t='{a['t']}']" if a['a'] in ('kong', 'jeter') and a.get('t') is not None else '')).first.tap()
            taps += 1
        print(w, 'manches', manches, 'décisions', taps, 'scores', g.evaluate("__game.etat.scores"), 'vus', sorted(vus))
        if w == 844:
            g.tap('[data-a=suite]') if g.locator('[data-a=suite]').count() else 0; g.wait_for_timeout(300); g.tap('#bMenu'); g.wait_for_timeout(100); photo('7-menu'); mesure('menu'); g.tap('#volet [data-a=regles]'); photo('8-regles'); mesure('regles'); g.tap('#volet [data-a=menu]'); g.tap('#volet [data-a=sauvegarde]'); g.wait_for_timeout(300); photo('9-sauvegarde')
            code = g.input_value('#code'); g.fill('#code', 'nimporte'); g.tap('#bImport'); g.wait_for_timeout(100); assert 'pas une sauvegarde' in g.inner_text('#msg')
            av = g.evaluate("JSON.stringify(__game.etat)"); g.evaluate("localStorage.clear()"); g.fill('#code', code)
            with g.expect_navigation(): g.tap('#bImport')
            g.wait_for_timeout(300); g.tap('#bReprendre'); assert g.evaluate("JSON.stringify(__game.etat.scores)") in av; print('export puis import : ok,', len(code), 'caractères')
            g.evaluate("navigator.serviceWorker.ready.then(r=>!!r.active)"); g.wait_for_timeout(500); c.set_offline(True); g.reload(); g.wait_for_timeout(500); g.tap('#bReprendre'); g.wait_for_timeout(500)
            print('hors ligne : ok, polices', g.evaluate("[...document.fonts].filter(f=>f.status==='loaded').length")); g.set_viewport_size({'width': 390, 'height': 844}); g.wait_for_timeout(200); photo('10-portrait')
        c.close()
    b.close()
print('constats :', *([f'{k} ({v})' for k, v in soucis.items()] or ['aucun']), sep='\n  ')
print('erreurs :', [e for e in err if 'ERR_INTERNET' not in e])
