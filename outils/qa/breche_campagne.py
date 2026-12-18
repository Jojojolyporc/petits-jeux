"""Parcours de la campagne (lot 1) : écran Campagne → perso → cinématique d'ouverture → niveau 1 → victoire → cinématique de fin → écran de fin.
Captures de chaque étape. Usage : python3 outils/qa/breche_campagne.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8772; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp"; os.makedirs(OUT, exist_ok=True)
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=os.path.dirname(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8); R = {}; errs = []
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = br.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(URL); pg.wait_for_timeout(900)
        pg.screenshot(path=f"{OUT}/00_titre.png")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200); pg.screenshot(path=f"{OUT}/01_campagne.png")
        pg.click("#sCamp [data-act=campNew]"); pg.wait_for_timeout(200)
        pg.click("[data-char=veilleur]"); pg.wait_for_timeout(200)
        R["bouton_depart"] = pg.inner_text("#sCharD [data-act=toMaps]")
        pg.click("#sCharD [data-act=toMaps]"); pg.wait_for_timeout(400)
        for k in range(3):
            pg.screenshot(path=f"{OUT}/02_ouverture_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        pg.wait_for_timeout(500)
        R["mode_apres_ouverture"] = pg.evaluate("__game.mode()")
        R["niveau"] = pg.evaluate("[__game.state.level, __game.state.campRun, __game.state.phase, __game.state.enemies.filter(e => e.k === 'portail').length]")
        pg.wait_for_timeout(1500); pg.screenshot(path=f"{OUT}/03_depart.png")
        # avance avec le robot (invulnérable) jusqu'à la phase 2 puis l'éveil du boss
        pg.evaluate("__game.setBot(true)")
        R["avance"] = pg.evaluate("""() => { const G = __game, S = G.state; S.god = true; const log = []; let last = -1;
            for (let i = 0; i < 30 * 600 && !S.over; i++) { G.step(1 / 30, 1, ...G.botInput()); while (S.pending > 0) G.applyChoice(G.botPick(G.buildChoices()));
              if (S.phase !== last) { last = S.phase; log.push([+S.t.toFixed(1), S.phase]); } if (S.boss.awake) break; }
            return { log, t: +S.t.toFixed(1), portails: S.enemies.filter(e => e.k === 'portail').length, coffres: S.chests.filter(c => c.open).length, objet: S.itemFound || null, lvl: S.player.lvl }; }""")
        pg.wait_for_timeout(1200); pg.screenshot(path=f"{OUT}/04_boss.png")
        # fluidité en plein niveau : robot actif, foule ajoutée autour du joueur
        pg.evaluate("__game.setBot(true); __game.spawnAround('imp', 150)")
        fps = "() => new Promise(r => { let n = 0, t0 = performance.now(), per = [], last = t0; const f = (t) => { n++; if (t - last >= 1000) { per.push(n); n = 0; last = t; } if (t - t0 < 6000) requestAnimationFrame(f); else r(per); }; requestAnimationFrame(f); })"
        R["fps_par_seconde"] = pg.evaluate(fps); R["ennemis_pendant_fps"] = pg.evaluate("__game.state.enemies.length")
        cdp = ctx.new_cdp_session(pg); cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4})
        R["fps_cpu_x4"] = pg.evaluate(fps); cdp.send("Emulation.setCPUThrottlingRate", {"rate": 1})
        # victoire en jeu réel
        pg.evaluate("(() => { const S = __game.state; S.boss.hp = 5; S.player.x = S.boss.x; S.player.y = S.boss.y + 95; })()")
        pg.evaluate("__game.setBot(false)")
        pg.wait_for_timeout(3500)
        R["mode_apres_victoire"] = pg.evaluate("__game.mode()")
        for k in range(3):
            pg.screenshot(path=f"{OUT}/05_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        pg.wait_for_timeout(500); pg.screenshot(path=f"{OUT}/06_ecran_fin.png")
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.is_disabled("#againBtn")]
        R["sauvegarde"] = pg.evaluate("[__game.save.camp, __game.save.campDone, __game.save.items]")
        # code de sauvegarde : export, effacement, import → campagne et objets retrouvés
        code = pg.evaluate("__game.exportCode()")
        pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(800)
        R["apres_effacement"] = pg.evaluate("[__game.save.camp, __game.save.campDone]")
        pg.evaluate("(c) => __game.importCode(c)", code); pg.reload(); pg.wait_for_timeout(800)
        R["apres_import"] = pg.evaluate("[__game.save.camp, __game.save.campDone, __game.save.chars.veilleur.lvl]")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200); pg.screenshot(path=f"{OUT}/07_campagne_apres.png")
        br.close()
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
