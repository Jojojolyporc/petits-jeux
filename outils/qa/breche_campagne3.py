"""Niveau 3 de la campagne (lot 3) : îlots, métal en fusion, mur fissuré et Faille, coffre à objet, boss à deux phases,
cinématique de fin, puis niveau caché La Faille depuis l'écran Campagne. Usage : python3 outils/qa/breche_campagne3.py [dossier]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8777; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_camp3"; os.makedirs(OUT, exist_ok=True)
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
        pg.evaluate("(() => { const s = __game.save; s.camp = { char: 'veilleur', lvl: 3 }; s.campDone = [1, 2]; s.items = {}; localStorage.setItem('breche:save', JSON.stringify(s)); })()")
        pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        R["bouton"] = pg.inner_text("#sCamp [data-act=campGo]")
        pg.click("#sCamp [data-act=campGo]"); pg.wait_for_timeout(1200)
        R["depart"] = pg.evaluate("(() => { const S = __game.state; return { obj: document.querySelector('#objline').textContent, boss: [S.boss.awake, Math.round(S.boss.x), Math.round(S.boss.y)], faille: S.faille }; })()")
        pg.screenshot(path=f"{OUT}/01_depart.png")
        # métal en fusion : 2 s dedans
        pg.evaluate("(() => { const S = __game.state; S.enemies.length = 0; S.player.x = 18 * 40 + 20; S.player.y = 56 * 40 + 20; S.player.hp = S.player.maxHp || 120; S.player.dmgBy = {}; })()")
        hp0 = pg.evaluate("__game.state.player.hp"); pg.wait_for_timeout(2000); pick(pg)
        R["metal_2s"] = [hp0, pg.evaluate("__game.state.player.hp"), pg.evaluate("JSON.stringify(__game.state.player.dmgBy)")]
        pg.screenshot(path=f"{OUT}/02_metal.png")
        # mur fissuré : se placer dessous et frapper vers le haut
        pg.evaluate("__game.state.god = true")
        for k in range(40):
            pg.evaluate("(() => { const S = __game.state; S.enemies.length = 0; S.player.x = 5 * 40 + 20; S.player.y = 35 * 40 + 22; S.player.fx = 0; S.player.fy = -1; })()")
            pg.wait_for_timeout(250); pick(pg)
            if pg.evaluate("__game.state.broken.length > 0"): break
        R["mur_casse"] = pg.evaluate("__game.state.broken.length")
        pg.screenshot(path=f"{OUT}/03_mur.png")
        pg.evaluate("(() => { const S = __game.state; S.player.x = 5 * 40 + 20; S.player.y = 31 * 40 + 24; })()"); pg.wait_for_timeout(500); pick(pg)
        R["faille_decouverte"] = pg.evaluate("[__game.save.secrets, __game.state.faille]")
        pg.screenshot(path=f"{OUT}/04_faille.png")
        # coffre à objet : casser les décombres puis entrer
        for k in range(40):
            pg.evaluate("(() => { const S = __game.state; S.enemies.length = 0; S.player.x = 24 * 40 + 20; S.player.y = 46 * 40 + 22; S.player.fx = 0; S.player.fy = -1; })()")
            pg.wait_for_timeout(250); pick(pg)
            if pg.evaluate("__game.state.broken.length > 1"): break
        pg.evaluate("(() => { const S = __game.state; S.player.x = 23 * 40 + 20; S.player.y = 41 * 40 + 20; })()"); pg.wait_for_timeout(500); pick(pg)
        R["gantelet"] = pg.evaluate("[JSON.stringify(__game.save.items), __game.state.items]")
        # îlot du boss : éveil, phase 2, victoire
        pg.evaluate("(() => { const S = __game.state; S.player.x = 36 * 40; S.player.y = 14 * 40; })()"); pg.wait_for_timeout(1500); pick(pg)
        R["eveil"] = pg.evaluate("[__game.state.boss.awake, document.querySelector('#objline').textContent]")
        pg.screenshot(path=f"{OUT}/05_boss.png")
        pg.evaluate("(() => { const b = __game.state.boss; b.hp = b.max * 0.52; const S = __game.state; S.player.x = b.x; S.player.y = b.y + 100; })()")
        for k in range(30):
            pg.wait_for_timeout(250); pick(pg)
            pg.evaluate("(() => { const S = __game.state, b = S.boss; S.player.x = b.x; S.player.y = b.y + 100; })()")
            if pg.evaluate("!!__game.state.boss.ph2"): break
        R["phase2"] = pg.evaluate("[!!__game.state.boss.ph2, Math.round(__game.state.boss.hp / __game.state.boss.max * 100)]")
        pg.wait_for_timeout(300); pg.screenshot(path=f"{OUT}/06_phase2.png")
        pg.wait_for_timeout(2200)
        pg.evaluate("(() => { const S = __game.state, b = S.boss; b.hp = 2; S.player.x = b.x; S.player.y = b.y + 100; })()")
        R["apres_victoire"] = wait_mode(pg, ("cine", "over"))
        for k in range(2):
            pg.screenshot(path=f"{OUT}/07_fin_{k}.png"); pg.wait_for_timeout(350); pg.mouse.click(195, 300)
        wait_mode(pg, ("over",)); pg.wait_for_timeout(300); pg.screenshot(path=f"{OUT}/08_ecran_fin.png")
        R["ecran_fin"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.evaluate("JSON.stringify(__game.save.items)")]
        # niveau caché depuis l'écran Campagne
        pg.click("#sOver [data-act=title]"); pg.click("#sTitle [data-act=camp]"); pg.wait_for_timeout(200)
        pg.screenshot(path=f"{OUT}/09_campagne.png")
        R["bouton_cache"] = pg.inner_text("#sCamp [data-act=hiddenFaille]")
        pg.click("#sCamp [data-act=hiddenFaille]"); pg.wait_for_timeout(200)
        R["titre_persos"] = pg.inner_text("#sChars h2")
        pg.click("[data-char=veilleur]"); R["bouton_entrer"] = pg.inner_text("#sCharD [data-act=toMaps]")
        pg.click("#sCharD [data-act=toMaps]"); pg.wait_for_timeout(400); pg.screenshot(path=f"{OUT}/10_faille_entree.png")
        pg.mouse.click(195, 300); pg.wait_for_timeout(800)
        R["faille_partie"] = pg.evaluate("[__game.mode(), __game.CONFIG.levels[__game.state.level].id, __game.state.hidden, __game.state.items]")
        pg.evaluate("(() => { const S = __game.state, b = S.boss; S.god = true; b.awake = true; b.awokeAt = S.t; b.hp = 2; S.player.x = b.x; S.player.y = b.y + 100; })()")
        R["faille_fin"] = wait_mode(pg, ("cine", "over"))
        pg.wait_for_timeout(400); pg.screenshot(path=f"{OUT}/11_faille_sortie.png")
        for k in range(10):
            if pg.evaluate("__game.mode()") == "over": break
            pg.mouse.click(195, 300); pg.wait_for_timeout(400)
        pg.wait_for_timeout(300)
        R["faille_ecran"] = [pg.inner_text("#overTitle"), pg.inner_text("#overMeta"), pg.inner_text("#againBtn"), pg.evaluate("JSON.stringify(__game.save.items)"), pg.evaluate("JSON.stringify(__game.save.camp)")]
        pg.screenshot(path=f"{OUT}/12_faille_fin.png")
        # écran des objets
        pg.click("#sOver [data-act=title]"); pg.click("#sTitle [data-act=play]"); pg.click("[data-char=veilleur]"); pg.click("#cdItemsBtn"); pg.wait_for_timeout(200)
        pg.screenshot(path=f"{OUT}/13_objets.png", full_page=True)
        R["objets"] = pg.evaluate("[...document.querySelectorAll('#itList .card .t')].map(e => e.textContent)")
        br.close()
except Exception as ex:
    R["exception"] = str(ex)[:300]
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
