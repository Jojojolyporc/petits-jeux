"""Niveau 7 de la campagne : labyrinthe, salles cachées derrière des murs fissurés (poussés), Boussole tordue, sortie, cinématique de fin.
Usage : python3 outils/qa/breche_campagne7.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8782; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp7"; os.makedirs(OUT, exist_ok=True)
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
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 7 }; s.campDone = [1, 2, 3, 4, 5, 6]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1200)
        R["depart"] = pg.evaluate("[document.querySelector('#objline').textContent, __game.state.hid.join(''), !!document.querySelector('#arrow') && getComputedStyle(document.querySelector('#arrow')).display]")
        pg.screenshot(path=f"{OUT}/01_depart.png")
        def push(x, y, ix, iy, secs=3):
            pg.evaluate(f"(() => {{ const S = __game.state; S.god = true; S.enemies = []; S.player.x = {x} * 40 + 20; S.player.y = {y} * 40 + 20; }})()")
            for k in range(int(secs * 4)):
                pg.evaluate(f"__game.step(1/30, 8, {ix}, {iy})"); pick(pg)
        # salle de l'objet : mur fissuré en colonne 40, lignes 33 à 35 ; on pousse depuis la gauche
        pg.evaluate("(() => { const S = __game.state; S.player.x = 39 * 40 + 20; S.player.y = 34 * 40 + 20; S.enemies = []; })()"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"{OUT}/02_mur_fissure.png")
        push(39, 34, 1, 0)
        R["salle_objet"] = pg.evaluate("__game.state.hid.join('')")
        pg.evaluate("(() => { const S = __game.state; S.player.x = 42 * 40 + 20; S.player.y = 34 * 40 + 20; })()"); pg.wait_for_timeout(600); pick(pg)
        R["boussole"] = pg.evaluate("[JSON.stringify(__game.save.items.boussole || null), __game.state.items.includes('boussole')]")
        pg.screenshot(path=f"{OUT}/03_boussole.png")
        # sortie : mur fissuré en colonne 44, lignes 13 à 15 ; on pousse depuis la gauche
        push(43, 14, 1, 0)
        R["sortie_ouverte"] = pg.evaluate("[__game.state.hid.join(''), document.querySelector('#objline').textContent]")
        pg.evaluate("(() => { const S = __game.state; S.player.x = 44 * 40 + 20; S.player.y = 14 * 40 + 20; })()"); pg.wait_for_timeout(300)
        pg.screenshot(path=f"{OUT}/04_sortie.png")
        pg.evaluate("(() => { const S = __game.state; S.player.x = 46 * 40 + 20; S.player.y = 14 * 40 + 20; })()")
        R["apres_victoire"] = wait_mode(pg, ("cine", "over"))
        for k in range(3):
            pg.screenshot(path=f"{OUT}/05_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        wait_mode(pg, ("over",)); pg.wait_for_timeout(300); pg.screenshot(path=f"{OUT}/06_ecran_fin.png")
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.evaluate("JSON.stringify(__game.save.camp)")]
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
