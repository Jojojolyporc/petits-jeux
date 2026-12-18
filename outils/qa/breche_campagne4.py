"""Niveau 4 de la campagne : couloir enneigé, tenir le temps, mage intouchable qui fait déferler ses légions,
coffre à objet, victoire au chrono, cinématique de fin. Usage : python3 outils/qa/breche_campagne4.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8779; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp4"; os.makedirs(OUT, exist_ok=True)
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
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 4 }; s.campDone = [1, 2, 3]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1200)
        R["depart"] = pg.evaluate("[document.querySelector('#objline').textContent, __game.state.mage, getComputedStyle(document.querySelector('#arrow') || document.body).display]")
        pg.screenshot(path=f"{OUT}/01_depart.png")
        pg.evaluate("__game.state.god = true; __game.setBot(true); __game.fastForward(25, true)"); pg.evaluate("__game.setBot(false)"); pg.wait_for_timeout(600); pick(pg)
        R["vague"] = pg.evaluate("[Math.round(__game.state.t), __game.state.wavesDone, __game.state.enemies.length]")
        pg.screenshot(path=f"{OUT}/02_vague.png")
        # coffre à objet : casser les décombres de la niche
        tgt = pg.evaluate("(() => { const L = __game.CONFIG.levels.find(l => l.camp && l.camp.num === 4); for (let y = 0; y < L.camp.map.length; y++) { const x = L.camp.map[y].indexOf('D'); if (x >= 0) return [x, y, L.camp.map[y].indexOf('R')]; } })()")
        R["niche"] = tgt
        side = 1 if tgt[2] > tgt[0] else -1
        for k in range(40):
            pg.evaluate(f"(() => {{ const S = __game.state; S.enemies.length = 0; S.player.x = ({tgt[0]} - {side}) * 40 + 20; S.player.y = {tgt[1]} * 40 + 20; S.player.fx = {side}; S.player.fy = 0; }})()")
            pg.wait_for_timeout(250); pick(pg)
            if pg.evaluate("__game.state.broken.length > 0"): break
        pg.evaluate(f"(() => {{ const S = __game.state; S.player.x = {tgt[2]} * 40 + 20; S.player.y = {tgt[1]} * 40 + 20; }})()"); pg.wait_for_timeout(500); pick(pg)
        R["bottes"] = pg.evaluate("[JSON.stringify(__game.save.items), __game.state.items]")
        # approcher le mage
        pg.evaluate("(() => { const S = __game.state, M = S.mage; S.enemies.length = 0; S.player.x = M.x; S.player.y = M.y + 420; })()")
        pg.wait_for_timeout(2500); pick(pg)
        R["mage"] = pg.evaluate("[__game.state.mage.warned, __game.state.enemies.length, document.querySelector('#objline').textContent]")
        pg.screenshot(path=f"{OUT}/03_mage.png")
        # victoire au chrono
        pg.evaluate("(() => { const S = __game.state; S.t = __game.CONFIG.levels[S.level].camp.hold - 1; S.enemies.length = 0; S.player.y += 600; })()")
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
