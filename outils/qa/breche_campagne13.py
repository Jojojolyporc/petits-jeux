"""Niveau 13 de la campagne : prison angélique — cellule fermée (poings, mur fissuré), arme angélique, cages (prisonniers alliés),
Poings de pierre, victoire, cinématique de fin. Usage : python3 outils/qa/breche_campagne13.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8789; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp13"; os.makedirs(OUT, exist_ok=True)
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
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 13 }; s.campDone = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1500)
        R["depart"] = pg.evaluate("[document.querySelector('#objline').textContent, __game.state.weapons.map(w => w.id), __game.state.enemies.length, __game.state.unarmed]")
        pg.screenshot(path=f"{OUT}/01_cellule.png")
        R["choix_sans_arme"] = pg.evaluate("__game.buildChoices().map(c => c.type + ':' + c.id)")
        R["flux_cellule_fermee"] = pg.evaluate("(() => { const S = __game.state; S.god = true; const n0 = S.enemies.length; __game.step(1/30, 90, 0, 0); return S.enemies.length - n0; })()")
        for k in range(8): pg.evaluate("__game.step(1/30, 10, 0, -1)")
        R["breche"] = pg.evaluate("[__game.state.cellOpen, document.querySelector('#objline').textContent]")
        pg.evaluate("(() => { const S = __game.state; S.player.x = 26 * 40 + 20; S.player.y = 34 * 40 + 20; })()"); pg.wait_for_timeout(600); pick(pg)
        R["arme"] = pg.evaluate("[__game.state.unarmed, JSON.stringify(__game.state.weapons)]")
        pg.screenshot(path=f"{OUT}/02_arme.png")
        R["etat"] = pg.evaluate("[__game.state.over, __game.state.pending, __game.state.enemies.filter(e => e.k === 'cage').length, __game.state.t]")
        R["degats_angelique"] = pg.evaluate("""(() => { const S = __game.state, keep = S.enemies.filter(e => e.k === 'cage'); const p = S.player; const hit = (ang) => { S.weapons = [{ id: 'lame', lvl: 1, cd: 0, ang: 0, angel: ang }]; const gd = { k: 'gardien', x: p.x + 30, y: p.y, hp: 999, mhp: 999, r: 20, sp: 0, dm: 0, kx: 0, ky: 0, fl: 0, ot: 0, ph: 0 }; S.enemies = keep.concat([gd]); p.fx = 1; p.fy = 0; __game.step(1/30, 1, 0.01, 0); return 999 - gd.hp; };
          const b = hit(false); __game.step(1/30, 1, 0, 0); const a = hit(true); S.weapons = [{ id: 'lame', lvl: 1, cd: 0, ang: 0, angel: true }]; S.enemies = keep; return [Math.round(a), Math.round(b)]; })()""")
        pg.evaluate("(() => { const S = __game.state, M = __game.map; S.rub = S.rub || {}; for (const x of [41, 42, 43]) S.rub[4 * M.C + x] = 1; S.enemies = S.enemies.filter(e => e.k === 'cage'); S.player.x = 42 * 40 + 20; S.player.y = 5 * 40 + 20; S.player.fx = 0; S.player.fy = -1; })()")
        for k in range(6): pg.evaluate("__game.step(1/30, 10, 0, -1)"); pick(pg)
        pg.evaluate("(() => { const S = __game.state; S.player.x = 42 * 40 + 20; S.player.y = 6 * 40 + 20; __game.step(1/30, 2, 0, 0); })()"); pg.wait_for_timeout(500); pick(pg)
        R["pierre"] = pg.evaluate("[JSON.stringify(__game.save.items.pierre || null), __game.mode(), JSON.stringify(__game.state.chests.filter(c => c.k === 'r')), Math.round(__game.state.player.x), Math.round(__game.state.player.y)]")
        R["cage"] = pg.evaluate("""(() => { const S = __game.state, c = S.enemies.find(e => e.k === 'cage'); c.hp = 1; S.player.x = c.x; S.player.y = c.y + 40; S.player.fx = 0; S.player.fy = -1;
          for (let k = 0; k < 40 && c.hp > 0; k++) __game.step(1/30, 1, 0, -0.01); return [c.hp <= 0, (S.allies || []).map(a => a.look)]; })()""")
        pg.wait_for_timeout(500); pg.screenshot(path=f"{OUT}/03_cage.png")
        pg.evaluate("(() => { const S = __game.state; S.enemies = S.enemies.filter(e => e.k !== 'cage'); })()")
        R["apres_victoire"] = wait_mode(pg, ("cine", "over"))
        for k in range(2):
            pg.screenshot(path=f"{OUT}/04_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        wait_mode(pg, ("over",)); pg.wait_for_timeout(300)
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.evaluate("JSON.stringify(__game.save.camp)")]
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False))
