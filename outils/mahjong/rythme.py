"""Rythme réel, réactivité et charge (processeur ralenti ×4). Usage : python3 outils/mahjong/rythme.py"""
import http.server, threading, functools, pathlib, time, statistics as st
from playwright.sync_api import sync_playwright
rac = pathlib.Path(__file__).resolve().parents[2]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(rac))); threading.Thread(target=srv.serve_forever, daemon=True).start()
JS = """async()=>{const G=__game,att=[],ch=[],lon=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>lon.push(Math.round(e.duration)))).observe({entryTypes:['longtask']});let n=0,t0=performance.now(),der=t0;
 const wait=ms=>new Promise(r=>setTimeout(r,ms));
 while(G.etat.phase!=='fin'&&performance.now()-t0<150000){if(!G.attend){await wait(5);continue}att.push(performance.now()-der);const a=G.decider(G.etat,0),p=G.etat.phase,q=s=>[...document.querySelectorAll(s)].pop();let c=performance.now(),b;
 if(p==='echange'){for(const t of a.t)q(`#main button[data-t="${t}"]:not(.leve)`).click();b='[data-act=donner]'}else if(p==='que')b=`[data-q="${a.que}"]`;else if(a.a==='jeter'){b=`#main button[data-t="${a.t}"]`;c=performance.now();q(b)?.click();ch.push(performance.now()-c);b+='.leve'}else b=`[data-act=${a.a}]`;
 q(b).click();n++;der=performance.now();if(document.querySelector('[data-act=finir]')&&0)break}
 return {duree:performance.now()-t0,n,att,ch,lon,hu:G.etat.j[0].hu.length}}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for mode, cpu in (('zhan', 1), ('liu', 1), ('zhan', 4)):
        D, A, C, L, N = [], [], [], [], []
        for k in range(3):
            g = b.new_context(viewport={'width': 844, 'height': 390}, device_scale_factor=3, has_touch=True, is_mobile=True).new_page(); g.context.new_cdp_session(g).send('Emulation.setCPUThrottlingRate', {'rate': cpu}); g.goto(f'http://127.0.0.1:{srv.server_port}/mahjong/'); g.wait_for_timeout(500)
            g.evaluate(f"__game.charger(__game.nouvellePartie({{mode:'{mode}',echange:true}},{k*31+5}))"); r = g.evaluate(JS); D.append(r['duree'] / 1000); A += r['att'][2:]; C += r['ch']; L += r['lon']; N.append(r['n'])
        print(mode, f'cpu x{cpu}', 'manche hors réflexion (s)', [round(x) for x in D], 'décisions', N, '| attente entre deux décisions médiane', round(st.median(A) / 1000, 1), 's, max', round(max(A) / 1000, 1), '| tap→affichage ms max', round(max(C)), '| tâches longues', len(L), 'max', max(L or [0]))
