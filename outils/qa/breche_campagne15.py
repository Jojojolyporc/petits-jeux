"""Niveau 15 de la campagne : l'Ange Suprême (ailes, tête, cœur ; trois phases), cinématique finale, choix de la fin (une fois),
Couronne déchue (niveau 200, plafonds +5), apparence, campagne terminée. Usage : python3 outils/qa/breche_campagne15.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8791; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp15"; os.makedirs(OUT, exist_ok=True)
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=os.path.dirname(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8); R = {}; errs = []
def pick(pg):
    if pg.evaluate("__game.mode()") == "levelup": pg.click("#cards .card")
def wait_mode(pg, modes, n=40):
    for k in range(n):
        m = pg.evaluate("__game.mode()")
        if m == "levelup": pg.click("#cards .card")
        if m in modes: return m
        pg.wait_for_timeout(250)
    return pg.evaluate("__game.mode()")
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = br.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(URL); pg.wait_for_timeout(800)
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 15 }; s.campDone = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1800)
        R["depart"] = pg.evaluate("[document.querySelector('#objline').textContent, __game.state.colossus.awake, JSON.stringify(__game.state.weapons.map(w => [w.id, !!w.angel]))]")
        pg.evaluate("(() => { const S = __game.state; S.god = true; S.player.y = 16 * 40; })()"); pg.wait_for_timeout(1500)
        pg.screenshot(path=f"{OUT}/01_ange.png")
        R["phase2"] = pg.evaluate("""(() => { const S = __game.state; S.enemies.filter(e => e.k === 'bras').forEach(e => e.hp = 0); __game.step(1/30, 70, 0, 0);
          const h = S.enemies.find(e => e.k === 'coeur'), hp0 = h.hp; S.player.x = h.x; S.player.y = h.y + 50; S.player.fx = 0; S.player.fy = -1; __game.step(1/30, 30, 0, -0.01);
          return [!!S.colossus.ph2, Math.round(hp0 - h.hp), document.querySelector('#objline').textContent]; })()""")
        pg.wait_for_timeout(600)
        R["phase2_texte"] = pg.evaluate("document.querySelector('#objline').textContent")
        R["phase3"] = pg.evaluate("""(() => { const S = __game.state; S.enemies.filter(e => e.k === 'tete').forEach(e => e.hp = 0); __game.step(1/30, 2, 0, 0); const l0 = S.lines.length; __game.step(1/30, 120, 0, 0);
          return [!!S.colossus.ph3, S.lines.length >= 0]; })()""")
        pg.wait_for_timeout(1200); pg.screenshot(path=f"{OUT}/02_phase3.png")
        pg.evaluate("(() => { const S = __game.state, h = S.enemies.find(e => e.k === 'coeur'); h.hp = 1; S.colossus.invT = 0; S.player.x = h.x; S.player.y = h.y + 60; S.player.fx = 0; S.player.fy = -1; })()")
        R["apres_victoire"] = wait_mode(pg, ("cine", "over"))
        for k in range(6):
            pg.screenshot(path=f"{OUT}/03_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        pg.wait_for_timeout(500); pg.screenshot(path=f"{OUT}/04_choix.png")
        R["choix"] = pg.evaluate("[...document.querySelectorAll('#endBody [data-end]')].map(b => b.textContent)")
        pg.click("[data-end=demon]"); pg.wait_for_timeout(500); pg.screenshot(path=f"{OUT}/05_fin_demon.png"); pg.mouse.click(195, 300)
        wait_mode(pg, ("over",)); pg.wait_for_timeout(300)
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#againBtn"), pg.evaluate("[document.querySelector('#againBtn').disabled, JSON.stringify(__game.save.camp), JSON.stringify(__game.save.chars.veilleur)]")]
        pg.click("#sOver [data-act=title]"); pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(300)
        R["ecran_campagne"] = pg.inner_text("#campBody")[:300]
        pg.click("#sCamp [data-act=title]"); pg.click("#sTitle [data-act=play]"); pg.click("[data-char=veilleur]"); pg.wait_for_timeout(300)
        R["fiche"] = pg.inner_text("#cdInfo")[:200]
        pg.screenshot(path=f"{OUT}/06_fiche.png")
        pg.click("#sCharD [data-act=toMaps]"); pg.click("#mapList [data-map='0']"); pg.wait_for_timeout(900)
        R["bonus_demon"] = pg.evaluate("[__game.state.mods.dmg, __game.CONFIG.meta.crownLvl]")
        pg.screenshot(path=f"{OUT}/07_apparence.png")
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False))
