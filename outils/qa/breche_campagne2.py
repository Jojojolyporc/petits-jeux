"""Niveau 2 de la campagne (lot 2) : reprise de campagne au niveau 2, églises, lieutenants, victoire en jeu réel,
cinématique de fin, médaille, écran des objets ; défaite par les églises. Usage : python3 outils/qa/breche_campagne2.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8776; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp2"; os.makedirs(OUT, exist_ok=True)
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=os.path.dirname(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8); R = {}; errs = []
def state(pg): return pg.evaluate("(() => { const S = __game.state; return S ? { mode: __game.mode(), t: Math.round(S.t), L: S.enemies.filter(e => e.k === 'lieutenant' && e.hp > 0).length, E: S.churches.map(c => Math.round(c.hp)), obj: document.querySelector('#objline').textContent, items: S.items } : null; })()")
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = br.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(URL); pg.wait_for_timeout(800)
        # campagne en cours : niveau 1 réussi avec l'Égide équipée
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 2 }; s.campDone = [1]; s.items = { egide: { owner: 'veilleur', found: 4 } }; })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200); pg.screenshot(path=f"{OUT}/00_campagne.png")
        R["bouton_continuer"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1200)
        R["depart"] = state(pg); pg.screenshot(path=f"{OUT}/01_depart.png")
        # robot (invulnérable) jusqu'à voir une église attaquée
        pg.evaluate("__game.setBot(true); __game.state.god = true")
        pg.evaluate("__game.fastForward(70, true)"); pg.wait_for_timeout(400)
        R["a_70s"] = state(pg); pg.screenshot(path=f"{OUT}/02_70s.png")
        fps = "() => new Promise(r => { let n = 0, t0 = performance.now(), per = [], last = t0; const f = (t) => { n++; if (t - last >= 1000) { per.push(n); n = 0; last = t; } if (t - t0 < 6000) requestAnimationFrame(f); else r(per); }; requestAnimationFrame(f); })"
        pg.evaluate("__game.spawnAround('imp', 150)"); R["fps"] = pg.evaluate(fps); R["ennemis_fps"] = pg.evaluate("__game.state.enemies.length")
        cdp = ctx.new_cdp_session(pg); cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4}); R["fps_cpu_x4"] = pg.evaluate(fps); cdp.send("Emulation.setCPUThrottlingRate", {"rate": 1})
        # aller voir l'église la plus abîmée
        pg.evaluate("(() => { const S = __game.state; const c = S.churches.slice().sort((a, b) => a.hp - b.hp)[0]; S.player.x = c.cx; S.player.y = (c.y1 + 2.5) * 40; })()")
        pg.evaluate("__game.setBot(false)"); pg.wait_for_timeout(700); pg.screenshot(path=f"{OUT}/03_eglise.png")
        # près d'un lieutenant
        pg.evaluate("(() => { const S = __game.state; const e = S.enemies.find(o => o.k === 'lieutenant' && o.hp > 0); S.player.x = e.x; S.player.y = e.y + 150; })()")
        pg.wait_for_timeout(900); pg.screenshot(path=f"{OUT}/04_lieutenant.png")
        # victoire : les lieutenants à 1 PV, le joueur sur chacun
        for k in range(3):
            pg.evaluate("(() => { const S = __game.state; const e = S.enemies.find(o => o.k === 'lieutenant' && o.hp > 0); if (!e) return; e.hp = 1; S.player.x = e.x; S.player.y = e.y + 40; })()")
            for j in range(6):
                if pg.evaluate("__game.mode()") == "levelup": pg.click("#cards .card")
                pg.wait_for_timeout(250)
        for k in range(30):
            m = pg.evaluate("__game.mode()")
            if m == "levelup": pg.click("#cards .card")
            if m in ("cine", "over"): break
            pg.wait_for_timeout(300)
        R["mode_apres_victoire"] = pg.evaluate("__game.mode()")
        for k in range(3):
            pg.screenshot(path=f"{OUT}/05_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        pg.wait_for_timeout(500); pg.screenshot(path=f"{OUT}/06_ecran_fin.png")
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.evaluate("__game.mode()"), state(pg)]
        R["sauvegarde"] = pg.evaluate("[__game.save.camp, __game.save.campDone, __game.save.items]")
        # écran des objets : retirer puis remettre l'Égide, donner la médaille à un autre perso
        pg.click("#sOver [data-act=title]"); pg.click("#sTitle [data-act=play]"); pg.click("[data-char=veilleur]"); pg.wait_for_timeout(200)
        R["bouton_objets"] = pg.inner_text("#cdItemsBtn")
        pg.click("#cdItemsBtn"); pg.wait_for_timeout(200); pg.screenshot(path=f"{OUT}/07_objets.png")
        pg.click("[data-item=egide]"); R["egide_retiree"] = pg.evaluate("__game.save.items.egide.owner")
        pg.click("[data-item=egide]"); R["egide_remise"] = pg.evaluate("__game.save.items.egide.owner")
        pg.click("#sItems [data-act=itemsBack]"); pg.click("#sCharD [data-act=charsBack]"); pg.click("[data-char=tireuse]") if pg.query_selector("[data-char=tireuse]:not([disabled])") else None
        R["cibles_objets"] = pg.evaluate("(() => { show('sItems'); return [...document.querySelectorAll('#sItems button')].map(b => { const r = b.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; }); })()") if False else None
        # défaite par les églises
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 2 }; s.run = null; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.goto(URL); pg.wait_for_timeout(700)
        pg.click("#sTitle [data-act=camp]"); pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(800)
        pg.evaluate("__game.state.churches.forEach(c => c.hp = 0)"); pg.wait_for_timeout(1200)
        R["defaite_eglises"] = [pg.evaluate("__game.mode()"), pg.inner_text("#overTitle"), pg.inner_text("#againBtn")]
        pg.screenshot(path=f"{OUT}/08_defaite.png")
        br.close()
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
