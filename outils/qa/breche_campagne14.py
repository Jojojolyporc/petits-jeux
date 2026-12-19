"""Niveau 14 de la campagne : le château — îlots, sceaux célestes qui ferment la porte du trône, arme angélique dès le départ,
deux objets (Miroir d'épines, Plume d'ange), salle secrète → La Brèche céleste (jouée jusqu'à la victoire : Auréole brisée).
Usage : python3 outils/qa/breche_campagne14.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8790; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp14"; os.makedirs(OUT, exist_ok=True)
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
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 14 }; s.campDone = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1500)
        R["depart"] = pg.evaluate("[document.querySelector('#objline').textContent, JSON.stringify(__game.state.weapons), __game.state.enemies.filter(e => e.k === 'portail').length]")
        pg.screenshot(path=f"{OUT}/01_depart.png")
        R["flux_anges"] = pg.evaluate("(() => { const S = __game.state; S.god = true; __game.step(1/30, 300, 0, 0); const c = {}; for (const e of S.enemies) c[e.k] = (c[e.k] || 0) + 1; return c; })()")
        def grab(dx, rows, rx, ry, ix, iy):
            pg.evaluate(f"(() => {{ const S = __game.state, M = __game.map; S.rub = S.rub || {{}}; for (const [x, y] of {rows}) S.rub[y * M.C + x] = 1; S.weapons = [{{ id: 'lame', lvl: 1, cd: 0, ang: 0, angel: true }}]; S.enemies = S.enemies.filter(e => e.k === 'portail'); S.player.x = {dx[0]} * 40 + 20; S.player.y = {dx[1]} * 40 + 20; }})()")
            for k in range(6): pg.evaluate(f"__game.step(1/30, 10, {ix}, {iy})"); pick(pg)
            pg.evaluate(f"(() => {{ const S = __game.state; S.player.x = {rx} * 40 + 20; S.player.y = {ry} * 40 + 20; __game.step(1/30, 2, 0, 0); }})()"); pg.wait_for_timeout(400); pick(pg)
        grab((10, 9), "[[9, 7], [9, 8], [9, 9], [9, 10], [9, 11], [9, 12]]", 4, 7, -1, 0)
        grab((38, 70), "[[37, 71], [38, 71]]", 39, 75, 0, 1)
        R["objets"] = pg.evaluate("[JSON.stringify(__game.save.items.miroir || null), JSON.stringify(__game.save.items.plume || null)]")
        R["miroir"] = pg.evaluate("""(() => { const S = __game.state, p = S.player; S.god = false; p.inv = 0; p.hp = 999; const e = { k: 'templier', x: p.x + 5, y: p.y, hp: 100, mhp: 100, r: 15, sp: 0, dm: 8, kx: 0, ky: 0, fl: 0, ot: 0, ph: 0 };
          S.enemies = S.enemies.filter(o => o.k === 'portail').concat([e]); S.weapons = []; for (let k = 0; k < 3; k++) { p.inv = 0; __game.step(1/30, 1, 0, 0); } S.god = true; return Math.round(100 - e.hp); })()""")
        # salle secrète : mur fissuré en (31, 51) et (31, 52), faille en (34, 51)
        pg.evaluate("(() => { const S = __game.state, M = __game.map; S.weapons = [{ id: 'lame', lvl: 1, cd: 0, ang: 0, angel: true }]; S.rub[51 * M.C + 31] = 1; S.rub[52 * M.C + 31] = 1; S.player.x = 30 * 40 + 20; S.player.y = 51.5 * 40; S.player.fx = 1; S.player.fy = 0; })()")
        for k in range(6): pg.evaluate("__game.step(1/30, 10, 1, 0)"); pick(pg)
        pg.evaluate("(() => { const S = __game.state; S.player.x = 34 * 40 + 20; S.player.y = 51 * 40 + 20; __game.step(1/30, 2, 0, 0); })()"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"{OUT}/02_salle_secrete.png")
        R["secret"] = pg.evaluate("[!__game.state.secretShut, JSON.stringify(__game.save.secrets)]")
        pg.evaluate("(() => { const S = __game.state; S.enemies.filter(e => e.k === 'portail').forEach(e => e.hp = 0); __game.step(1/30, 2, 0, 0); })()")
        R["porte"] = pg.evaluate("[document.querySelector('#objline').textContent, !!__game.objTarget()]")
        pg.evaluate("(() => { const S = __game.state; S.enemies = []; S.player.x = 22 * 40 + 20; S.player.y = 6 * 40 + 20; })()"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"{OUT}/03_porte.png")
        pg.evaluate("(() => { const S = __game.state; S.player.x = 22 * 40 + 20; S.player.y = 3 * 40 + 20; })()")
        R["apres_victoire"] = wait_mode(pg, ("cine", "over"))
        for k in range(2):
            pg.screenshot(path=f"{OUT}/04_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        wait_mode(pg, ("over",)); pg.wait_for_timeout(300)
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#againBtn"), pg.evaluate("JSON.stringify(__game.save.camp)")]
        # La Brèche céleste, depuis l'écran Campagne
        pg.click("#sOver [data-act=title]"); pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(300)
        R["bouton_celeste"] = pg.evaluate("[...document.querySelectorAll('#campBody button')].map(b => b.textContent)")
        pg.click("[data-act=hiddenCeleste]"); pg.wait_for_timeout(200); pg.click("[data-char=veilleur]"); pg.click("#sCharD [data-act=toMaps]"); pg.wait_for_timeout(400)
        pg.screenshot(path=f"{OUT}/05_celeste_in.png"); pg.mouse.click(195, 300); pg.wait_for_timeout(1200)
        R["celeste"] = pg.evaluate("[__game.mode(), __game.CONFIG.levels[__game.state.level].id, __game.state.hidden, JSON.stringify(__game.state.weapons)]")
        pg.evaluate("(() => { const S = __game.state; S.god = true; __game.step(1/30, 400, 0, 0); })()"); pg.wait_for_timeout(800)
        pg.screenshot(path=f"{OUT}/06_celeste.png")
        R["celeste_ennemis"] = pg.evaluate("(() => { const c = {}; for (const e of __game.state.enemies) c[e.k] = (c[e.k] || 0) + 1; return c; })()")
        pg.evaluate("(() => { const S = __game.state; S.over = 'win'; S.wonAt = S.t; })()")
        R["celeste_fin"] = wait_mode(pg, ("cine", "over"))
        pg.wait_for_timeout(300); pg.screenshot(path=f"{OUT}/07_celeste_out.png"); pg.mouse.click(195, 300); wait_mode(pg, ("over",))
        R["aureole"] = pg.evaluate("JSON.stringify(__game.save.items.aureole || null)")
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False))
