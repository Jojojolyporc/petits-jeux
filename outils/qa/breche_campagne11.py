"""Niveau 11 de la campagne : longue galerie, ponts sur la lave, groupes postés, deux objets (Sceau du bûcher, Cœur de givre),
le cœur de la Terre (sortie visible), cinématique de fin. Usage : python3 outils/qa/breche_campagne11.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8787; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp11"; os.makedirs(OUT, exist_ok=True)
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
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 11 }; s.campDone = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1500)
        R["depart"] = pg.evaluate("[document.querySelector('#objline').textContent, !!__game.objTarget(), __game.state.enemies.filter(e => e.guard).length]")
        pg.screenshot(path=f"{OUT}/01_depart.png")
        def niche(dx, y, rx):
            pg.evaluate(f"(() => {{ const S = __game.state, M = __game.map; S.god = true; S.rub = S.rub || {{}}; for (const yy of [{y} - 1, {y}, {y} + 1]) S.rub[yy * M.C + {dx}] = 1; S.weapons = [{{ id: 'lame', lvl: 1, cd: 0, ang: 0 }}]; S.enemies = []; S.player.x = ({dx} - 1) * 40 + 20; S.player.y = {y} * 40 + 20; }})()")
            for k in range(6): pg.evaluate("__game.step(1/30, 10, 1, 0)"); pick(pg)
            pg.evaluate(f"(() => {{ const S = __game.state; S.player.x = {rx} * 40 + 20; S.player.y = {y} * 40 + 20; }})()"); pg.wait_for_timeout(500); pick(pg)
        niche(17, 205, 21); niche(8, 95, 12)
        R["objets"] = pg.evaluate("[JSON.stringify(__game.save.items.sceau || null), JSON.stringify(__game.save.items.givre || null), __game.state.items]")
        pg.screenshot(path=f"{OUT}/02_niche.png")
        R["sceau"] = pg.evaluate("""(() => { const S = __game.state; S.enemies = []; __game.spawnAround('imp', 6, 30); const p = S.player; S.weapons = []; S.enemies.forEach((e, k) => { e.x = p.x - 40 + k * 12; e.y = p.y; e.guard = 0; });
          const a = S.enemies[0]; a.burnT = 2; a.burnD = 5; a.hp = 0.01; const n0 = S.enemies.length; __game.step(1/30, 20, 0, 0); return [n0, S.enemies.length, a.hp, S.enemies.map(e => [Math.round(e.x - p.x), Math.round(e.y - p.y), +(e.burnT || 0).toFixed(2)])]; })()""")
        pg.evaluate("(() => { const S = __game.state; S.enemies = []; S.player.x = 19 * 40 + 20; S.player.y = 8 * 40 + 20; })()"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"{OUT}/03_coeur.png")
        R["pres_du_coeur"] = pg.evaluate("document.querySelector('#objline').textContent")
        pg.evaluate("(() => { const S = __game.state; S.player.x = 19 * 40 + 20; S.player.y = 3 * 40 + 20; })()")
        R["apres_victoire"] = wait_mode(pg, ("cine", "over"))
        for k in range(2):
            pg.screenshot(path=f"{OUT}/04_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        wait_mode(pg, ("over",)); pg.wait_for_timeout(300)
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.evaluate("JSON.stringify(__game.save.camp)")]
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
