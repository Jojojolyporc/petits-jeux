"""États et élites à traits (lot des effets) : Rayon et marque, brûlure du Brasier, étourdissement de l'Arc,
élites à traits (aura de gel, explosif…), effets du Charbon ardent, de l'Œil du chasseur et des Bottes du col.
Usage : python3 outils/qa/breche_etats.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8782; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_etats"; os.makedirs(OUT, exist_ok=True)
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=os.path.dirname(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8); R = {}; errs = []
T = """(items) => { const G = __game; G.newRun(7, { level: 0, char: 'veilleur', pts: {} }); const S = G.state; S.god = true; S.items = items; S.weapons = []; S.enemies.length = 0; return true; }"""
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = br.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(URL); pg.wait_for_timeout(800)
        def run(items, weapon, n=60, extra=""):
            pg.evaluate(T, items)
            return pg.evaluate(f"""(() => {{ const G = __game, S = G.state; S.weapons.push({{ id: '{weapon}', lvl: 1, cd: 0 }});
              G.spawnAround('brute', 1, 10); const e = S.enemies[0]; e.x = S.player.x + 60; e.y = S.player.y; e.sp = 0; e.hp = e.mhp = 1e6; {extra}
              let marked = 0, burned = 0, stunned = 0, burnMax = 0;
              for (let k = 0; k < {n}; k++) {{ G.step(1 / 30, 1, 0, 0); e.x = S.player.x + 60; e.y = S.player.y; if (e.markT > S.t) marked++; if (e.burnT > 0) {{ burned++; burnMax = Math.max(burnMax, e.burnT); }} if (e.stunT > S.t) stunned++; }}
              return {{ degats: Math.round(1e6 - e.hp), marque: marked, brule: burned, brulure_max_s: +burnMax.toFixed(1), etourdi: stunned }}; }})()""")
        R["rayon"] = run([], 'rayon')
        R["rayon_oeil"] = run(['oeil'], 'rayon')
        R["brasier"] = run([], 'brasier')
        R["brasier_charbon"] = run(['charbon'], 'brasier')
        R["arc"] = run([], 'arc', 120)
        # élites à traits
        pg.evaluate(T, [])
        R["elites"] = pg.evaluate("(() => { const G = __game, S = G.state; const out = []; for (let k = 0; k < 6; k++) { G.spawnAround('elite', 1, 200); } return S.enemies.map(e => e.traits.join('+')); })()")
        pg.evaluate("document.querySelectorAll('.screen').forEach(s => s.classList.remove('on'))")
        pg.wait_for_timeout(500); pg.screenshot(path=f"{OUT}/01_elites.png")
        # aura de gel : vitesse du joueur, avec et sans Bottes
        for items in ([], ['bottes']):
            pg.evaluate(T, items)
            R["gel_" + ("bottes" if items else "sans")] = pg.evaluate("""(() => { const G = __game, S = G.state; const v0 = G.pStats ? G.pStats().speed : null; G.spawnAround('elite', 1, 10); const e = S.enemies[0]; e.traits = ['gel']; e.x = S.player.x + 60; e.y = S.player.y; e.sp = 0;
              G.step(1 / 30, 1, 0, 0); const x0 = S.player.x; for (let k = 0; k < 30; k++) { e.x = S.player.x + 60; e.y = S.player.y; G.step(1 / 30, 1, -1, 0); } return Math.round(x0 - S.player.x); })()""")
        # élite explosive : dégâts à sa mort
        pg.evaluate(T, [])
        R["explosif"] = pg.evaluate("""(() => { const G = __game, S = G.state; S.god = false; S.player.hp = 100; G.spawnAround('elite', 1, 10); const e = S.enemies[0]; e.traits = ['explosif']; e.dm = 0; e.x = S.player.x + 30; e.y = S.player.y; e.sp = 0; e.hp = 1;
              S.weapons.push({ id: 'lame', lvl: 1, cd: 0 }); for (let k = 0; k < 60; k++) G.step(1 / 30, 1, 0, 0); return [Math.round(S.player.hp), JSON.stringify(S.player.dmgBy)]; })()""")
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
