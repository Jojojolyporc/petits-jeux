"""Images par seconde sur un niveau de campagne chargé : robot jusqu'à T secondes (invulnérable), puis 5 s de rendu.
Usage : python3 outils/qa/breche_fps_niveau.py <numéro de campagne> [T]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8783; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
NUM = int(sys.argv[1]); T = float(sys.argv[2]) if len(sys.argv) > 2 else 150
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=os.path.dirname(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8); R = {}; errs = []
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = br.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(URL); pg.wait_for_timeout(800)
        pg.evaluate(f"(() => {{ const i = __game.CONFIG.levels.findIndex(l => l.camp && l.camp.num === {NUM}); __game.newRun(5, {{ level: i, pts: __game.spreadPts(30) }}); __game.setBot(true); __game.fastForward({T}, true); }})()")
        for cpu in (1, 4):
            if cpu > 1:
                cdp = ctx.new_cdp_session(pg); cdp.send("Emulation.setCPUThrottlingRate", {"rate": cpu})
            fr = pg.evaluate("new Promise(res => { const ts = []; const f = (t) => { ts.push(t); if (t - ts[0] < 5000) requestAnimationFrame(f); else res(ts); }; requestAnimationFrame(f); })")
            secs = {}
            for t in fr: secs[int((t - fr[0]) // 1000)] = secs.get(int((t - fr[0]) // 1000), 0) + 1
            v = sorted(list(secs.values())[:5]); R[f"fps_cpu_x{cpu}"] = {"mediane": v[len(v) // 2], "pire": v[0]}
        R["ennemis"] = pg.evaluate("__game.state.enemies.length"); R["mode"] = pg.evaluate("__game.mode()")
        pg.screenshot(path=f"/tmp/fps_niveau_{NUM}.png")
        br.close()
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False))
