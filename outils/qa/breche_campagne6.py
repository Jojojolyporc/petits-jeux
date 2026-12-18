"""Niveau 6 de la campagne : nef, démon colossal à membres (éveil, coups en ligne, cœur protégé), victoire, Seconde peau,
cinématique de fin ; puis la Seconde peau en mode classique. Usage : python3 outils/qa/breche_campagne6.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8781; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp6"; os.makedirs(OUT, exist_ok=True)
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
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 6 }; s.campDone = [1, 2, 3, 4, 5]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1200)
        R["depart"] = pg.evaluate("[document.querySelector('#objline').textContent, __game.state.colossus.awake, __game.state.enemies.filter(e => ['bras','tete','coeur'].includes(e.k)).length]")
        pg.screenshot(path=f"{OUT}/01_depart.png")
        pg.evaluate("(() => { const S = __game.state; S.god = true; S.player.x = 15 * 40; S.player.y = 12 * 40; })()"); pg.wait_for_timeout(1500); pick(pg)
        R["eveil"] = pg.evaluate("[__game.state.colossus.awake, document.querySelector('#objline').textContent]")
        pg.evaluate("(() => { const S = __game.state; S.player.x = 15 * 40; S.player.y = 17 * 40; })()")
        for k in range(12):
            pg.wait_for_timeout(400); pick(pg)
            if pg.evaluate("__game.state.lines.length > 0"): break
        pg.screenshot(path=f"{OUT}/02_combat.png")
        R["coeur_protege"] = pg.evaluate("(() => { const S = __game.state, h = S.enemies.find(e => e.k === 'coeur'); const hp = h.hp; S.player.x = h.x; S.player.y = h.y + 70; return hp; })()")
        pg.wait_for_timeout(1500); pick(pg)
        R["coeur_apres_coups"] = pg.evaluate("Math.round(__game.state.enemies.find(e => e.k === 'coeur').hp)")
        pg.evaluate("__game.state.enemies.filter(e => e.k === 'bras').forEach(e => e.hp = 0)"); pg.wait_for_timeout(600); pick(pg)
        R["sans_bras"] = pg.evaluate("document.querySelector('#objline').textContent")
        pg.screenshot(path=f"{OUT}/03_coeur.png")
        pg.evaluate("(() => { const S = __game.state, h = S.enemies.find(e => e.k === 'coeur'); h.hp = 2; S.player.x = h.x; S.player.y = h.y + 60; })()")
        R["apres_victoire"] = wait_mode(pg, ("cine", "over"))
        for k in range(3):
            pg.screenshot(path=f"{OUT}/04_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        wait_mode(pg, ("over",)); pg.wait_for_timeout(300); pg.screenshot(path=f"{OUT}/05_ecran_fin.png")
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.evaluate("JSON.stringify(__game.save.camp)")]
        pg.click("#sOver [data-act=title]"); pg.click("#sTitle [data-act=play]"); pg.click("[data-char=veilleur]"); pg.click("#sCharD [data-act=toMaps]"); pg.click("#mapList [data-map='0']"); pg.wait_for_timeout(800)
        pg.evaluate("(() => { const S = __game.state; S.player.hp = 3; S.player.inv = 0; for (let k = 0; k < 8; k++) __game.spawnAround('brute', 1); })()")
        for k in range(20):
            pg.wait_for_timeout(300); pick(pg)
            if pg.evaluate("!!__game.state.peauUsed || __game.mode() === 'over'"): break
        R["seconde_peau"] = pg.evaluate("[__game.mode(), !!__game.state.peauUsed, Math.round(__game.state.player.hp)]")
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
