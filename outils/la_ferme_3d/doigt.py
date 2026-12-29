# parcours réel : boucle active, gestes, du titre à l'aube
import subprocess,time,json
from playwright.sync_api import sync_playwright as P
srv=subprocess.Popen(['python3','-m','http.server','8134','-d','/home/claude'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1);err=[]
try:
  with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);cx=b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True);g=cx.new_page()
    g.on('console',lambda m:err.append(m.text[:200]) if m.type=='error' else None);g.on('pageerror',lambda e:err.append('JS '+str(e)[:300]));g.on('response',lambda r:err.append(f'{r.status} {r.url}') if r.status>=400 else None)
    g.goto('http://localhost:8134/petits-jeux/la-ferme-3d/');g.wait_for_timeout(1500)
    X=lambda c:g.evaluate("c=>{const r=__g.ex(c);return r&&typeof r=='object'?JSON.stringify(r):r}",c)
    g.evaluate("""()=>{window.pe=(t,x,y,id,el)=>{const n=el||document.elementFromPoint(x,y)||document.body;n.dispatchEvent(new PointerEvent(t,{clientX:x,clientY:y,pointerId:id,bubbles:true,pointerType:'touch'}))}}""")
    pe=lambda t,x,y,i=1:g.evaluate("([t,x,y,i])=>pe(t,x,y,i)",[t,x,y,i])
    def att(c,n=60):
        for _ in range(n):
            if X(c):return True
            g.wait_for_timeout(250)
        print('  jamais :',c);return False
    def tiens(c,i):
        att("$('act')&&$('act').style.display=='block'");r=g.locator('#act').bounding_box();print('action :',g.locator('#act').inner_text());pe('pointerdown',r['x']+30,r['y']+30,i);o=att(c);pe('pointerup',r['x']+30,r['y']+30,i);return o
    def tap(s):g.locator(s).first.tap();g.wait_for_timeout(150)
    tap('[data-a=jouer]');g.wait_for_timeout(400);print('phase',g.evaluate('__g.phase'))
    a=X("[G.moi.x,G.moi.z]");pe('pointerdown',120,280);pe('pointermove',70,240);g.wait_for_timeout(900);pe('pointerup',70,240);print('joystick',a,'→',X("[G.moi.x.toFixed(1),G.moi.z.toFixed(1)]"))
    X("G.moi.x=G.gens[1].x+1.6;G.moi.z=G.gens[1].z+1.2");g.wait_for_timeout(500);print('action :',g.locator('#act').inner_text());pe('pointerdown',*[int(v) for v in (lambda r:(r['x']+r['width']/2,r['y']+r['height']/2))(g.locator('#act').bounding_box())],3);g.wait_for_timeout(400);pe('pointerup',600,340,3)
    g.screenshot(path='d_parle.png');tap('[data-k="2"]');tap('[data-k="0"]');tap('[data-a=part]');tap('.rep [data-k="3"]');tap('.rep [data-k="2"]');print('phase',g.evaluate('__g.phase'))
    X("G.mut.forEach(e=>{e.x=e.ox=20;e.z=e.oz=-14;e.va=null;e.att=99})")
    X("(()=>{const c=caisses[7];G.moi.x=c.x+1.2;G.moi.z=c.z;G.comp.x=c.x+2.5;G.comp.z=c.z})()");att("act&&act.k[0]=='c'");tiens("G.sac.length>0",4);print('sac',X("G.sac"))
    X("G.moi.x=G.captif.x;G.moi.z=G.captif.z+1.4");att("act&&act.k=='cap'");tiens("pause",5);tap('[data-k="0"]');att("G.captif.p.la");g.wait_for_timeout(500);g.screenshot(path='d_expe.png')
    X("G.moi.x=-1;G.moi.z=13.4;G.captif.p.x=0;G.captif.p.z=12");att("act&&act.k=='sort'");tiens("pause",6);g.screenshot(path='d_retour.png');tap('[data-k="0"]');g.wait_for_timeout(700)
    print('phase',g.evaluate('__g.phase'),'gens',X("G.gens.map(p=>p.nom)"),'mat',X("G.mat"),X("[$('pv1').textContent,$('pv2').textContent]"))
    tap('[data-o=pal]');pe('pointerdown',300,250);[pe('pointermove',300+i*14,250) for i in range(12)];g.wait_for_timeout(500);g.screenshot(path='d_trace.png');pe('pointerup',454,250);g.wait_for_timeout(300);print('posés',X("D.st.filter(Boolean).length"),'mat',X("G.mat"));tap('[data-a=defaire]');print('défait',X("D.st.filter(Boolean).length"),X("G.mat"));tap('[data-o=tour]');pe('pointerdown',640,215);pe('pointerup',640,215);g.wait_for_timeout(200)
    r=g.locator('[data-g="2"]').bounding_box();t=X("(()=>{const i=D.st.findIndex(s=>s?.k=='tour');v3.set(cx(i,D),0,cz(i,D)).project(cam);return[(v3.x+1)/2*innerWidth,(1-v3.y)/2*innerHeight]})()");t=json.loads(t);pe('pointerdown',r['x']+20,r['y']+20,7);[pe('pointermove',r['x']+20+(t[0]-r['x']-20)*k/8,r['y']+20+(t[1]-18-r['y']-20)*k/8,7) for k in range(9)];g.wait_for_timeout(700);g.screenshot(path='d_poste.png');pe('pointerup',t[0],t[1]-18,7);print('Nadia en haut',X("G.gens[2].haut!=null"))
    tap('[data-a=nuit]');tap('[data-a=nuit]');g.wait_for_timeout(600);print('phase',g.evaluate('__g.phase'));tap('[data-a=ordre]');g.wait_for_timeout(300);print('suivent',X("G.gens.filter(p=>p.suit).length"),g.locator('#ordre').inner_text())
    pe('pointerdown',120,280,1);pe('pointermove',120,220,1);r=g.locator('#frap').bounding_box();pe('pointerdown',r['x']+40,r['y']+40,2);g.wait_for_timeout(700);print('deux pouces : joystick',X("J.a>0.5"),'frappe',X("frapTenu"));pe('pointerup',r['x']+40,r['y']+40,2);print('joystick gardé',X("J.a>0.5"));pe('pointerup',120,220,1)
    att('tN>7',120);g.screenshot(path='d_nuit.png');X("blesse(G.moi,99)");g.wait_for_timeout(400);print('relais :',X("G.moi.nom"));g.screenshot(path='d_relais.png');X("G.mut.forEach(e=>e.mort=1);G.vag=3;tN=99;G.mut=[]");g.wait_for_timeout(4800);print('phase',g.evaluate('__g.phase'));g.screenshot(path='d_fin.png');tap('[data-k="0"]');g.wait_for_timeout(500);print('refaire la nuit → ',g.evaluate('__g.phase'),'ouvrages',X("D.st.filter(Boolean).length"));tap('[data-a=nuit]');g.wait_for_timeout(200);tap('[data-a=nuit]') if g.evaluate('__g.phase')=='plan' else 0;X("G.maison=0");g.wait_for_timeout(4800);g.screenshot(path='d_perdu.png');tap('[data-k="1"]');g.wait_for_timeout(400);print('nouvelle journée →',g.evaluate('__g.phase'))
    print('sw',g.evaluate("navigator.serviceWorker.ready.then(r=>!!r.active)"));g.wait_for_timeout(800);cx.set_offline(True);g.reload();g.wait_for_timeout(1500);print('hors ligne :',g.locator('h1').inner_text(),g.locator('[data-a=jouer]').count())
    b.close()
finally:srv.kill()
print('erreurs',err[:8])
from PIL import Image
s=Image.new('RGB',(1688,1560))
for i,k in enumerate(['parle','expe','trace','poste','nuit','relais','fin','perdu']):
    try:s.paste(Image.open(f'd_{k}.png').convert('RGB'),(i%2*844,i//2*390))
    except Exception:print(k,'absent')
s.save('vD.png')
