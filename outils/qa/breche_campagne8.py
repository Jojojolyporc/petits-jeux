"""Niveau 8 de la campagne : église noire, six prêtres démoniaques (gardent leurs distances, salves, renforts), sacristie (Chapelet noir :
une élite abattue rend 10 PV), victoire, cinématique de fin. Usage : python3 outils/qa/breche_campagne8.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8784; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp8"; os.makedirs(OUT, exist_ok=True)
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
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 8 }; s.campDone = [1, 2, 3, 4, 5, 6, 7]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1500)
        R["depart"] = pg.evaluate("[document.querySelector('#objline').textContent, __game.state.enemies.filter(e => e.k === 'pretre').length]")
        pg.screenshot(path=f"{OUT}/01_depart.png")
        # un prêtre : il garde ses distances (on se colle à lui, il recule)
        R["recul"] = pg.evaluate("""(() => { const S = __game.state; S.god = true; const q = S.enemies.find(e => e.k === 'pretre'); S.player.x = q.x + 60; S.player.y = q.y; const d0 = Math.hypot(q.x - S.player.x, q.y - S.player.y);
          S.weapons = []; for (let k = 0; k < 60; k++) __game.step(1/30, 1, 0, 0); return [Math.round(d0), Math.round(Math.hypot(q.x - S.player.x, q.y - S.player.y)), S.orbs.length]; })()""")
        pg.wait_for_timeout(300); pg.screenshot(path=f"{OUT}/02_pretre.png")
        # sacristie : décombres au fond, à gauche de l'autel ; Chapelet noir
        pg.evaluate("(() => { const S = __game.state; S.rub = S.rub || {}; const M = __game.map; for (let y = 1; y <= 3; y++) { const i = y * M.C + 20; S.rub[i] = 1; } S.weapons = [{ id: 'lame', lvl: 1, cd: 0, ang: 0 }]; S.player.x = 21 * 40 + 20; S.player.y = 2 * 40 + 20; S.player.fx = -1; S.player.fy = 0; })()")
        for k in range(6): pg.evaluate("__game.step(1/30, 10, -1, 0)"); pick(pg)
        pg.evaluate("(() => { const S = __game.state; S.player.x = 18 * 40 + 20; S.player.y = 2 * 40 + 20; })()"); pg.wait_for_timeout(500); pick(pg)
        R["chapelet"] = pg.evaluate("[JSON.stringify(__game.save.items.chapelet || null), __game.state.items.includes('chapelet')]")
        R["soin_elite"] = pg.evaluate("""(() => { const S = __game.state; S.player.hp = 50; const n = S.enemies.length; __game.spawnAround('elite', 1, 10); const e = S.enemies[S.enemies.length - 1]; e.hp = 1; e.x = S.player.x + 30; e.y = S.player.y; S.player.fx = 1; S.player.fy = 0;
          S.enemies = S.enemies.filter(o => o === e || o.k === 'pretre'); for (let k = 0; k < 120 && e.hp > 0; k++) { e.x = S.player.x + 30; e.y = S.player.y; __game.step(1/30, 1, 0.01, 0); } return [e.k, e.hp <= 0, Math.round(S.player.hp)]; })()""")
        pg.evaluate("__game.state.enemies.filter(e => e.k === 'pretre').slice(1).forEach(e => e.hp = 0)"); pg.wait_for_timeout(600); pick(pg)
        R["un_restant"] = pg.evaluate("document.querySelector('#objline').textContent")
        pg.screenshot(path=f"{OUT}/03_un_restant.png")
        pg.evaluate("(() => { const S = __game.state, q = S.enemies.find(e => e.k === 'pretre'); q.hp = 1; S.player.x = q.x + 30; S.player.y = q.y; })()")
        R["apres_victoire"] = wait_mode(pg, ("cine", "over"))
        for k in range(3):
            pg.screenshot(path=f"{OUT}/04_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        wait_mode(pg, ("over",)); pg.wait_for_timeout(300); pg.screenshot(path=f"{OUT}/05_ecran_fin.png")
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.evaluate("JSON.stringify(__game.save.camp)")]
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
