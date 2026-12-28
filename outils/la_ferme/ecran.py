# python3 outils/la_ferme/ecran.py : partie entière au doigt (Playwright), sauvegarde, hors ligne. Lancer avec le dépôt dans /home/claude/petits-jeux
import sys,random,time,subprocess
from playwright.sync_api import sync_playwright as P
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
U='http://localhost:8123/petits-jeux/la-ferme/'
err=[]
try:
  with P() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,has_touch=True,is_mobile=True);g=cx.new_page()
    g.on('console',lambda m:err.append(m.text) if m.type=='error' else None);g.on('pageerror',lambda e:err.append('JS '+str(e)));g.on('response',lambda r:err.append(f'{r.status} {r.url}') if r.status>=400 else None)
    g.goto(U);g.wait_for_timeout(700);n=[0]
    def shot(k):g.screenshot(path=f's_{k}.png')
    def tap(a,**k):
        s=f'[data-a="{a}"]'+''.join(f'[data-{x}="{y}"]' for x,y in k.items());g.locator(s).first.tap();g.wait_for_timeout(60)
    shot('titre');tap('nouvelle');shot('mode');g.evaluate("window.__game.ex(\"var _s=start;start=(m)=>_s(m,7)\")") if False else None
    tap('lancer',o='equi');shot('regles');tap('fermer')
    g.evaluate("__game.ex(\"start('equi',7);vue='conseil';S.vuR=true;rendre()\")");shot('conseil')
    d=g.evaluate("__game.S.conseil.find(c=>c.d)?.id")
    if d: tap('pers',i=d);shot('demande');tap('rep',o='creuser');shot('creuse');tap('rep',o='accorder');tap('fermer')
    tap('ferme');shot('ferme')
    ids=g.evaluate("__game.ex('adu().map(p=>p.id)')");tap('tache',i=ids[1]);shot('tache');tap('fermer')
    c=g.evaluate("__game.ex('({c:cell,i:[...Array(77).keys()].find(i=>!peutBatir(\"champ\",i))})')");bx=g.locator('#carte').bounding_box()
    g.touchscreen.tap(bx['x']+(c['i']%11+.5)*c['c'],bx['y']+(c['i']//11+.5)*c['c']);g.wait_for_timeout(80);shot('batir');tap('batir',o='champ')
    # partie entière au doigt, choix aléatoires
    random.seed(3);seen=set();turns=0;t0=time.time()
    while turns<400:
        turns+=1
        st=g.evaluate("({ph:__game.S.phase,t:__game.S.t,v:document.getElementById('voile').classList.contains('on'),L:!!(__game.S.att&&__game.S.att.L)})")
        if st['ph']=='fin':break
        if st['ph']=='attaque':
            if st['L']:
                if 'attfin' not in seen:shot('attfin');seen.add('attfin')
                tap('matin');continue
            if 'att' not in seen:shot('attaque');seen.add('att')
            o=g.locator('[data-a="ordre"]:not([disabled])')
            if o.count():o.nth(random.randrange(o.count())).tap()
            tap('tenir');continue
        if st['v']:
            if g.locator('[data-a="reveilok"]').count():
                shot('reveil') if st['t']>5 and 'rv' not in seen else None;st['t']>5 and seen.add('rv')
                tap('reveilok');continue
            if g.locator('[data-a="arr"]').count():
                if 'arr' not in seen:shot('arrivee');seen.add('arr')
                tap('arr',o=1);continue
            tap('fermer');continue
        if g.locator('#cons').count():
            q=g.locator('.card.dem')
            if q.count():
                q.first.tap();r=g.locator('[data-a="rep"]');r.nth(random.randrange(min(3,r.count()))).tap();g.wait_for_timeout(30);tap('fermer');continue
            if st['t'] in(8,16):shot('conseil%d'%st['t'])
            tap('ferme');continue
        g.evaluate("__game.ex(`const e=['champ','palissade','logement','citerne','salle','radio','douve'].filter(k=>S.map.some((c,i)=>!peutBatir(k,i)));if(S.chant.length<2&&e.length){const k=e[S.t%e.length];const i=S.map.findIndex((c,i)=>!peutBatir(k,i)&&Math.abs(i%11-5)<4);if(i>=0)batir(k,i)}if(S.chant.length)affecter(adu()[1]?.id||S.chef,'chantier')`)")
        if st['t'] in(10,18):g.evaluate("__game.ex('rendre()')");shot('ferme%d'%st['t'])
        tap('finir')
    print('boucles',turns,'semaine',g.evaluate('__game.S.t'),'phase',g.evaluate('__game.S.phase'),'%.0fs'%(time.time()-t0));g.wait_for_timeout(100);shot('fin')
    # sauvegarde : export, import, hors ligne
    tap('titre');g.evaluate("__game.start('auto',5);localStorage.setItem('la-ferme:save',JSON.stringify(__game.S))");tap('sauv');g.wait_for_timeout(300);code=g.locator('#cd').input_value();print('code',len(code),code[:12]);shot('sauv')
    g.evaluate("localStorage.removeItem('la-ferme:save')");tap('importer');g.wait_for_timeout(900);print('après import, continuer :',g.locator('[data-a="continuer"]').count())
    print('sw',g.evaluate("navigator.serviceWorker.ready.then(r=>!!r.active)"));g.wait_for_timeout(500);cx.set_offline(True);g.reload();g.wait_for_timeout(700);print('hors ligne :',g.locator('h1').inner_text(),g.evaluate("document.fonts.check('700 17px AS')"));cx.set_offline(False)
    # débordements et tailles
    g.set_viewport_size({'width':667,'height':375});g.reload();g.wait_for_timeout(500);tap('continuer');g.wait_for_timeout(200)
    if g.locator('[data-a="reveilok"]').count():tap('reveilok')
    shot('se');g.set_viewport_size({'width':390,'height':844});g.wait_for_timeout(200);shot('portrait')
    b.close()
finally:srv.kill()
print('erreurs',err[:8])
