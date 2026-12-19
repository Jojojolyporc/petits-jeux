"""Niveau 9 de la campagne : église assiégée, tenir 4:00, vagues de tous côtés, Cloche d'alarme donnée à la fin (puis son onde), cinématique de fin.
Usage : python3 outils/qa/breche_campagne9.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8785; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp9"; os.makedirs(OUT, exist_ok=True)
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
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 9 }; s.campDone = [1, 2, 3, 4, 5, 6, 7, 8]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1500)
        R["depart"] = pg.evaluate("document.querySelector('#objline').textContent")
        pg.screenshot(path=f"{OUT}/01_depart.png")
        # première vague (0:30) : elle arrive de tous côtés
        R["vague"] = pg.evaluate("""(() => { const S = __game.state; S.god = true; S.t = 29.9; const n0 = S.enemies.length; __game.step(1/30, 3, 0, 0);
          const b = S.enemies.filter(e => e.k === 'brute'); const p = S.player; return [b.length, b.filter(e => e.y < p.y).length, b.filter(e => e.y > p.y).length]; })()""")
        pg.evaluate("__game.state.t = 200"); pg.wait_for_timeout(1500); pick(pg); pg.screenshot(path=f"{OUT}/02_siege.png")
        R["fin_proche"] = pg.evaluate("document.querySelector('#objline').textContent")
        pg.evaluate("__game.state.t = 239.5")
        R["apres_victoire"] = wait_mode(pg, ("cine", "over"))
        R["cloche"] = pg.evaluate("JSON.stringify(__game.save.items.cloche || null)")
        for k in range(2):
            pg.screenshot(path=f"{OUT}/03_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        wait_mode(pg, ("over",)); pg.wait_for_timeout(300); pg.screenshot(path=f"{OUT}/04_ecran_fin.png")
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.evaluate("JSON.stringify(__game.save.camp)")]
        # l'onde de la Cloche d'alarme, en mode classique
        pg.click("#sOver [data-act=title]"); pg.click("#sTitle [data-act=play]"); pg.click("[data-char=veilleur]"); pg.click("#sCharD [data-act=toMaps]"); pg.click("#mapList [data-map='0']"); pg.wait_for_timeout(800)
        R["onde"] = pg.evaluate("""(() => { const S = __game.state; S.god = true; S.weapons = []; S.enemies = []; __game.spawnAround('imp', 12, 120); const p = S.player;
          const d = () => Math.round(S.enemies.reduce((a, e) => a + Math.hypot(e.x - p.x, e.y - p.y), 0) / S.enemies.length);
          __game.step(1/30, 1, 0, 0); const d0 = d(); S.clocheT = 0.01; __game.step(1/30, 6, 0, 0); return [S.items.includes('cloche'), d0, d()]; })()""")
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
