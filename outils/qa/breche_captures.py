"""Captures de Brèche : chaque niveau avec le boss éveillé, et un écran de choix avec une ultime.
Usage : python3 outils/qa/breche_captures.py [dossier]"""
import sys, os, subprocess, time
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8768; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_cap"; os.makedirs(OUT, exist_ok=True)
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=os.path.dirname(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True).new_page()
        pg.goto(URL); pg.wait_for_timeout(800)
        chars = ["veilleur", "danseur", "bruleur"]
        for i in range(3):
            pg.evaluate(f"__game.newRun(7, {{level: {i}, char: '{chars[i]}', pts: {{}}}}); __game.setBot(true); __game.fastForward(244, true)")
            pg.evaluate("(() => { const b = __game.state.boss, p = __game.state.player; p.x = b.x; p.y = b.y + 200; })()")
            pg.wait_for_timeout(1200); pg.screenshot(path=f"{OUT}/niveau{i+1}.png")
        pg.evaluate("__game.setBot(false)")
        # choix avec ultime
        pg.evaluate("(() => { const G = __game; G.newRun(9); G.state.weapons[0].lvl = 5; G.__c = null; })()")
        pg.evaluate("(() => { const G = __game; let c; for (let i = 0; i < 50; i++) { c = G.buildChoices(); if (c.some(o => o.ult)) break; } G.state.choices = c; G.state.pending = 1; })()")
        pg.wait_for_timeout(800); pg.screenshot(path=f"{OUT}/choix_ultime.png")
        br.close()
finally:
    srv.terminate()
print("ok", OUT)
