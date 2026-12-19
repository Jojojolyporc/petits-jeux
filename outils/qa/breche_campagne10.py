"""Niveau 10 de la campagne : la capitale, sept élites postées (elles attendent qu'on approche), Carquois sans fond (+1 projectile),
victoire, cinématique de fin. Usage : python3 outils/qa/breche_campagne10.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8786; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp10"; os.makedirs(OUT, exist_ok=True)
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
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 10 }; s.campDone = [1, 2, 3, 4, 5, 6, 7, 8, 9]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1500)
        R["depart"] = pg.evaluate("document.querySelector('#objline').textContent")
        pg.screenshot(path=f"{OUT}/01_depart.png")
        R["postee"] = pg.evaluate("""(() => { const S = __game.state; S.god = true; const e = S.enemies.find(o => o.post); const x0 = e.x, y0 = e.y; __game.step(1/30, 60, 0, 0);
          const moved0 = Math.round(Math.hypot(e.x - x0, e.y - y0)); S.player.x = e.x + 300; S.player.y = e.y; __game.step(1/30, 60, 0, 0); return [e.traits, moved0, Math.round(Math.hypot(e.x - x0, e.y - y0))]; })()""")
        pg.wait_for_timeout(300); pg.screenshot(path=f"{OUT}/02_elite.png")
        # cour du Carquois : décombres en (41, 7) et (41, 8), coffre en (46, 7)
        pg.evaluate("(() => { const S = __game.state, M = __game.map; S.rub = S.rub || {}; for (const y of [7, 8]) S.rub[y * M.C + 41] = 1; S.weapons = [{ id: 'lame', lvl: 1, cd: 0, ang: 0 }]; S.enemies = S.enemies.filter(e => e.post); S.player.x = 40 * 40 + 20; S.player.y = 7.5 * 40; })()")
        for k in range(6): pg.evaluate("__game.step(1/30, 10, 1, 0)"); pick(pg)
        pg.evaluate("(() => { const S = __game.state; S.player.x = 46 * 40 + 20; S.player.y = 7 * 40 + 20; })()"); pg.wait_for_timeout(500); pick(pg)
        R["carquois"] = pg.evaluate("[JSON.stringify(__game.save.items.carquois || null), __game.state.items.includes('carquois')]")
        R["fusil_balles_avec_sans"] = pg.evaluate("""(() => { const S = __game.state, f = () => { S.weapons = [{ id: 'fusil', lvl: 1, cd: 0 }]; S.bullets = []; __game.spawnAround('imp', 1, 100); __game.step(1/30, 1, 0, 0); return S.bullets.length; };
          const a = f(); S.items = S.items.filter(i => i !== 'carquois'); const b = f(); S.items.push('carquois'); S.weapons = [{ id: 'lame', lvl: 1, cd: 0, ang: 0 }]; return [a, b]; })()""")
        pg.evaluate("(() => { const S = __game.state, keep = S.enemies.find(e => e.post); S.enemies = S.enemies.filter(e => !e.post || e === keep); })()"); pg.wait_for_timeout(600); pick(pg)
        R["une_restante"] = pg.evaluate("[document.querySelector('#objline').textContent, __game.state.enemies.filter(e => e.post).map(e => Math.round(e.hp))]")
        pg.evaluate("(() => { const S = __game.state; S.enemies = S.enemies.filter(e => !e.post); })()")
        R["apres_victoire"] = wait_mode(pg, ("cine", "over"))
        for k in range(3):
            pg.screenshot(path=f"{OUT}/03_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        wait_mode(pg, ("over",)); pg.wait_for_timeout(300); pg.screenshot(path=f"{OUT}/04_ecran_fin.png")
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.evaluate("JSON.stringify(__game.save.camp)")]
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
