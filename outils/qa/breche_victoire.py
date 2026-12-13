"""Régression : après la mort du boss, l'écran de fin doit s'afficher tout seul (bug v1/v2).
Usage : python3 outils/qa/breche_victoire.py"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8769; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=os.path.dirname(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8); res = {}
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True).new_page()
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(URL); pg.wait_for_timeout(800)
        pg.click("#sTitle [data-act=play]"); pg.click("[data-char=veilleur]"); pg.click("#sCharD [data-act=toMaps]"); pg.click("[data-map='0']")
        pg.wait_for_timeout(300)
        # boss éveillé à côté du joueur, presque mort : les armes l'achèvent en jeu réel
        pg.evaluate("""(() => { const S = __game.state; S.god = true; S.t = 241; S.warned = true; S.boss.awake = true; S.boss.awokeAt = 240; S.boss.hp = 5;
            S.player.x = S.boss.x; S.player.y = S.boss.y + 95; S.player.fx = 0; S.player.fy = -1; })()""")
        pg.wait_for_timeout(1500)
        res["boss_mort"] = pg.evaluate("__game.state.over")
        pg.wait_for_timeout(2500)
        res["mode_apres_3s"] = pg.evaluate("__game.mode()")
        res["ecran_fin_visible"] = pg.is_visible("#sOver")
        res["titre_fin"] = pg.inner_text("#overTitle") if res["ecran_fin_visible"] else None
        res["erreurs"] = errs
        br.close()
finally:
    srv.terminate()
print(json.dumps(res, ensure_ascii=False))
