"""Camemberts : test de bout en bout sous Chromium, viewport iPhone.
Lancer un serveur depuis le dossier parent du dépôt : python3 -m http.server 8765
puis : python3 outils/qa/camemberts_test.py [url]"""
import asyncio, sys, json, random
from playwright.async_api import async_playwright
URL = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8765/petits-jeux/camemberts/'
SHOTS = '/tmp/cmb'
async def main():
    import os; os.makedirs(SHOTS, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
        pg = await ctx.new_page()
        errs, bad = [], []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        pg.on('response', lambda r: r.status >= 400 and bad.append((r.status, r.url)))
        await pg.goto(URL); await pg.wait_for_timeout(800)
        await pg.screenshot(path=f'{SHOTS}/1_setup.png', full_page=True)
        # 2 joueurs : J1 difficile seulement, J2 facile seulement
        await pg.fill('#pn0', 'Maître'); await pg.fill('#pn1', 'Chérie')
        for k in (0, 1): await pg.click(f'.lv[data-p="0"][data-k="{k}"]')
        for k in (1, 2): await pg.click(f'.lv[data-p="1"][data-k="{k}"]')
        await pg.screenshot(path=f'{SHOTS}/2_setup_niveaux.png', full_page=True)
        await pg.click('#start'); await pg.wait_for_timeout(300)
        await pg.evaluate('__game.setSeed(42)')
        lvl_ok, n_q, shot_q = True, 0, False
        for t in range(3000):
            st = await pg.evaluate('JSON.stringify({ph:__game.state.phase,cur:__game.state.cur,q:__game.state.q})')
            st = json.loads(st)
            if st['ph'] == 'over': break
            if not await pg.is_hidden('#ov'):
                if st['ph'] == 'question' and st['q'] and not st['q']['pick']:
                    lv = await pg.evaluate(f"__game.Q[{st['q']['cat']}][{st['q']['i']}][0]")
                    want = 3 if st['cur'] == 0 else 1
                    if lv != want: lvl_ok = False; print('NIVEAU FAUX', st)
                    n_q += 1
                    good = random.random() < 0.8
                    sel = '.opt[data-opt="3"]' if good else '.opt:not([data-opt="3"])'
                    await pg.click(sel)
                    if not shot_q: await pg.screenshot(path=f'{SHOTS}/3_question.png'); shot_q = True
                    continue
                btn = await pg.query_selector('#card [data-act=cont], #card [data-pick], #card [data-act=close]')
                if btn: await btn.click(); continue
            if st['ph'] == 'roll':
                await pg.click('#die'); await pg.wait_for_timeout(650)
            elif st['ph'] == 'move':
                ids = await pg.eval_on_selector_all('.tgt', 'e=>e.map(x=>x.dataset.id)')
                if not ids: await pg.wait_for_timeout(200); continue
                hub = str(await pg.evaluate('__game.HUB'))
                pref = [i for i in ids if i == hub] or [i for i in ids if int(i) < 42 and int(i) % 7 == 0] or ids
                await pg.click(f'.tgt[data-id="{random.choice(pref)}"]', force=True); await pg.wait_for_timeout(800)
            else: await pg.wait_for_timeout(150)
        s = await pg.evaluate('__game.state')
        print('fin :', s['phase'], [(x['name'], sum(x['w']), x['ok'], x['ko']) for x in s['players']], 'questions', n_q, 'niveaux respectés', lvl_ok)
        await pg.screenshot(path=f'{SHOTS}/4_fin.png')
        sw = await pg.evaluate('navigator.serviceWorker.getRegistration().then(r=>!!r)')
        fonts = await pg.evaluate("document.fonts.check('16px Nunito') && document.fonts.check('600 16px Fredoka')")
        print('service worker', sw, '| polices', fonts)
        # Export du code, import dans un contexte vierge
        await pg.click('#card [data-act=newgame]') if await pg.is_visible('#card [data-act=newgame]') else None
        await pg.fill('#pn0', 'Test'); await pg.click('#start'); await pg.wait_for_timeout(200)
        await pg.click('#die'); await pg.wait_for_timeout(700)
        before = await pg.evaluate('JSON.stringify(__game.state)')
        await pg.click('#menuBtn'); await pg.click('[data-act=saves]'); await pg.click('[data-act=exp]'); await pg.wait_for_timeout(300)
        code = await pg.input_value('#card textarea')
        print('code', code[:12], len(code), 'car.')
        ctx2 = await b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
        p2 = await ctx2.new_page(); await p2.goto(URL); await p2.wait_for_timeout(400)
        await p2.click('#setupSave'); await p2.click('[data-act=imp]'); await p2.fill('#card textarea', code); await p2.click('[data-act=load]')
        await p2.wait_for_timeout(800)
        await p2.click('#resume'); await p2.wait_for_timeout(300)
        after = await p2.evaluate('JSON.stringify(__game.state)')
        print('import identique :', before == after)
        # Mode cartes + hors ligne
        await ctx.set_offline(True); await pg.reload(); await pg.wait_for_timeout(800)
        print('hors ligne, titre :', await pg.title(), '| questions', await pg.evaluate('__game.Q.flat().length'))
        await ctx.set_offline(False)
        await pg.evaluate("localStorage.removeItem('camemberts:save')"); await pg.reload(); await pg.wait_for_timeout(500)
        await pg.click('[data-mode=carte]'); await pg.click('#start')
        await pg.evaluate('__game.setSeed(7)')
        for t in range(40):
            ph = await pg.evaluate('__game.state.phase')
            if ph == 'question': break
            if ph == 'pick': await pg.click('[data-pick="2"]'); continue
            if ph == 'roll': await pg.click('#die'); await pg.wait_for_timeout(650)
            elif ph == 'move':
                ids = await pg.eval_on_selector_all('.tgt', 'e=>e.map(x=>x.dataset.id)')
                if ids: await pg.click(f'.tgt[data-id="{ids[0]}"]', force=True); await pg.wait_for_timeout(800)
        await pg.click('[data-act=reveal]'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{SHOTS}/5_carte.png')
        await ctx.close(); ctx3 = await b.new_context(viewport={'width': 844, 'height': 390}, is_mobile=True, has_touch=True)
        p3 = await ctx3.new_page(); await p3.goto(URL); await p3.wait_for_timeout(400); await p3.screenshot(path=f'{SHOTS}/6_paysage.png')
        print('erreurs console', errs, '| réponses >= 400', bad)
        await b.close()
asyncio.run(main())
