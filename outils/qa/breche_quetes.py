"""Parcours des quêtes de Brèche (v4) : tableau, activation, journal, accomplissement en jeu réel,
plafond relevé, arme débloquée, migration v2 → v3. Usage : python3 outils/qa/breche_quetes.py [dossier_captures]"""
import sys, os, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8770; URL = f"http://localhost:{PORT}/petits-jeux/breche/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/breche_quetes"; os.makedirs(OUT, exist_ok=True)
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=os.path.dirname(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8); R = {}; errs = []
WIN = """(() => { const S = __game.state; S.god = true; S.t = 241; S.warned = true; S.boss.awake = true; S.boss.awokeAt = 240; S.boss.hp = 5;
  S.player.x = S.boss.x; S.player.y = S.boss.y + 95; S.player.fx = 0; S.player.fy = -1; })()"""
def put_on_board(pg, qid):
    pg.evaluate(f"(() => {{ const Q = __game.save.quests; if (!Q.board.includes('{qid}')) Q.board[0] = '{qid}'; Q.active = '{qid}'; }})()")
def play(pg, char="veilleur", m=0):
    pg.click("#sTitle [data-act=play]"); pg.click(f"[data-char={char}]"); pg.click("#sCharD [data-act=toMaps]"); pg.click(f"[data-map='{m}']"); pg.wait_for_timeout(300)
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = br.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(URL); pg.wait_for_timeout(800)
        R["tableau_initial"] = pg.evaluate("__game.save.quests.board")
        pg.click("#questsBtn"); pg.wait_for_timeout(200)
        pg.locator("#board .card").first.click(); pg.wait_for_timeout(200)
        R["active_apres_tap"] = pg.evaluate("__game.save.quests.active")
        pg.screenshot(path=f"{OUT}/1_tableau.png")
        pg.click("#journalBtn"); pg.wait_for_timeout(200); pg.screenshot(path=f"{OUT}/2_journal.png")
        R["journal_lignes"] = pg.locator(".jrow").count()
        pg.click("#sJournal [data-act=quests]"); pg.click("#sQuests [data-act=questsBack]")
        # 1) quête de niveau de partie accomplie en jeu
        put_on_board(pg, "rl_20"); play(pg)
        pg.evaluate("__game.state.player.lvl = 20"); pg.wait_for_timeout(1200)
        R["hud_quete"] = pg.inner_text("#qline"); pg.screenshot(path=f"{OUT}/3_hud.png")
        pg.click("#pauseBtn"); pg.click("#sPause [data-act=quit]"); pg.click("#sQuit [data-act=quitYes]"); pg.wait_for_timeout(300)
        R["fin_quete"] = pg.inner_text("#overQuest"); pg.screenshot(path=f"{OUT}/4_fin.png")
        R["rl20_fait"] = pg.evaluate("__game.save.quests.done.includes('rl_20')"); R["tableau_rempli"] = pg.evaluate("__game.save.quests.board.length")
        pg.click("#sOver [data-act=title]")
        # 2) plafond : vaincre La Brèche avec Vitalité au rang 5
        pg.evaluate("(() => { const c = __game.save.chars.veilleur; c.lvl = 8; c.pts = { vitalite: 5 }; })()")
        put_on_board(pg, "cap_vitalite_10"); R["plafond_avant"] = pg.evaluate("__game.capOf('vitalite')")
        play(pg); pg.evaluate(WIN); pg.wait_for_timeout(4000)
        R["fin_victoire_plafond"] = pg.inner_text("#overQuest") if pg.is_visible("#overQuest") else None
        R["plafond_apres"] = pg.evaluate("__game.capOf('vitalite')")
        pg.click("#sOver [data-act=toCharCur]"); pg.wait_for_timeout(200); pg.screenshot(path=f"{OUT}/5_fiche_plafond.png", full_page=True)
        pg.click("#sCharD [data-act=play]"); pg.click("#sChars [data-act=title]")
        # 3) quête de victoire ratée (mauvaise carte) → pas accomplie
        put_on_board(pg, "c_np0"); play(pg, m=1); pg.evaluate(WIN); pg.wait_for_timeout(4000)
        R["mauvaise_carte"] = pg.inner_text("#overQuest") if pg.is_visible("#overQuest") else None
        pg.click("#sOver [data-act=title]")
        # 4) déblocages : Mines, ultime alternative, Faille, Sapeuse
        pg.evaluate("(() => { const Q = __game.save.quests; Q.done.push('G_mines', 'G_alt_lame', 'L_faille', 'L_sapeuse'); __game.save.unlocked.push('sapeuse'); __game.save.chars.sapeuse = { lvl: 1, xp: 0, pts: {} }; })()")
        pg.click("#sTitle [data-act=play]"); pg.wait_for_timeout(150); pg.screenshot(path=f"{OUT}/6_persos.png", full_page=True)
        pg.click("[data-char=sapeuse]"); pg.click("#sCharD [data-act=toMaps]"); pg.wait_for_timeout(150); pg.screenshot(path=f"{OUT}/7_niveaux.png", full_page=True)
        pg.click("[data-map='3']"); pg.wait_for_timeout(300)
        R["faille_partie"] = pg.evaluate("[__game.state.level, __game.state.char, __game.state.weapons[0].id, __game.state.wpool.includes('mines'), __game.state.alts]")
        pg.evaluate("__game.setBot(true); __game.fastForward(150, true)"); pg.wait_for_timeout(1500); pg.screenshot(path=f"{OUT}/8_faille.png")
        pg.evaluate("__game.setBot(false)")
        # choix d'ultime alternative
        pg.evaluate("(() => { const S = __game.state; S.weapons = [{ id: 'lame', lvl: 5, cd: 0, ang: 0 }]; S.ult = null; let c; for (let i = 0; i < 80; i++) { c = __game.buildChoices(); if (c.some(o => o.alt)) break; } S.choices = c; S.pending = 1; })()")
        pg.wait_for_timeout(700); pg.screenshot(path=f"{OUT}/9_choix_alt.png")
        R["choix_alt_propose"] = pg.evaluate("__game.state.choices.some(o => o.alt)")
        # 5) migration v2 → v3
        v2 = {"v": 2, "sound": True, "rec": {"runs": 3, "wins": 1, "bestWin": 290, "bestTime": 290, "bestKills": 2600}, "prog": {"kills": 5000, "bestTime": 290, "wins": [1, 0, 0], "bestWin": [290, 0, 0], "ults": 1},
              "chars": {"veilleur": {"lvl": 30, "xp": 10, "pts": {"puissance": 12, "vitalite": 9, "cadence": 3}}}, "unlocked": ["veilleur", "tireuse", "grenadier", "bruleur", "foudroyeuse"], "last": None, "run": None}
        pg2 = ctx.new_page(); pg2.on("pageerror", lambda e: errs.append("migration: " + str(e))); pg.close(); pg = pg2
        pg.goto(URL + "manifest.webmanifest"); pg.evaluate("s => localStorage.setItem('breche:save', JSON.stringify(s))", v2)
        pg.goto(URL); pg.wait_for_timeout(800)
        R["migration_v2"] = pg.evaluate("[__game.save.v, __game.save.chars.veilleur.pts, __game.save.quests.board.length, __game.save.prog.wins]")
        br.close()
finally:
    srv.terminate()
R["erreurs"] = errs
print(json.dumps(R, ensure_ascii=False, indent=1))
