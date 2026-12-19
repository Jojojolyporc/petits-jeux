"""Niveau 12 de la campagne : le Diable (colosse à membres), hordes, seconde phase (invulnérabilité, onde, lave), Pacte infernal,
cinématique de fin. Usage : python3 outils/qa/breche_campagne12.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8788; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp12"; os.makedirs(OUT, exist_ok=True)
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
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 12 }; s.campDone = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1800)
        R["depart"] = pg.evaluate("[document.querySelector('#objline').textContent, __game.state.colossus.awake, __game.state.enemies.filter(e => e.k === 'bras').length]")
        pg.evaluate("(() => { const S = __game.state; S.god = true; S.player.y = 16 * 40; })()"); pg.wait_for_timeout(1500)
        pg.screenshot(path=f"{OUT}/01_diable.png")
        R["vague"] = pg.evaluate("(() => { const S = __game.state; const n0 = S.enemies.length; S.boss.awokeAt = S.t - 35.5; __game.step(1/30, 2, 0, 0); return [S.wavesDone, S.enemies.length - n0]; })()")
        R["phase2"] = pg.evaluate("""(() => { const S = __game.state, M = __game.map; S.enemies.filter(e => e.k === 'bras').forEach(e => e.hp = 0); __game.step(1/30, 2, 0, 0);
          const h = S.enemies.find(e => e.k === 'coeur'), hp0 = h.hp; let lava = 0; for (let i = 0; i < M.t.length; i++) if (M.t[i] === 8) lava++;
          return [!!S.colossus.ph2, lava, Math.round(S.colossus.invT - S.t), hp0]; })()""")
        pg.wait_for_timeout(1200); pg.screenshot(path=f"{OUT}/02_phase2.png")
        pg.evaluate("(() => { const S = __game.state; S.enemies.filter(e => e.k === 'tete').forEach(e => e.hp = 0); const h = S.enemies.find(e => e.k === 'coeur'); h.hp = 1; S.colossus.invT = 0; S.player.x = h.x; S.player.y = h.y + 60; S.player.fx = 0; S.player.fy = -1; })()")
        R["apres_victoire"] = wait_mode(pg, ("cine", "over"))
        R["pacte"] = pg.evaluate("JSON.stringify(__game.save.items.pacte || null)")
        for k in range(3):
            pg.screenshot(path=f"{OUT}/03_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        wait_mode(pg, ("over",)); pg.wait_for_timeout(300)
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.evaluate("JSON.stringify(__game.save.camp)")]
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
