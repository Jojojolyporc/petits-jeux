# icône tirée du rendu du jeu
import subprocess,time
from playwright.sync_api import sync_playwright as P
from PIL import Image
srv=subprocess.Popen(['python3','-m','http.server','8133','-d','/home/claude'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
  with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':1024,'height':1024});g.add_init_script("window.__stop=1");g.goto('http://localhost:8133/petits-jeux/la-ferme-3d/');g.wait_for_timeout(1500)
    g.evaluate("__g.ex(\"$('titre').style.display='none';$('tourne').remove();const _q=1;cam.fov=30;cam.updateProjectionMatrix();cam.position.set(34,27,44);cam.lookAt(0,1,3);ren.render(sc,cam)\")");g.screenshot(path='ico.png');b.close()
finally:srv.kill()
m=Image.open('ico.png').convert('RGB')
for n in(180,192,512):m.resize((n,n),Image.LANCZOS).save(f'/home/claude/petits-jeux/la-ferme-3d/icons/icon-{n}.png')
