import subprocess,time,json,sys
from playwright.sync_api import sync_playwright as P
srv=subprocess.Popen(['python3','-m','http.server','8132','-d','/home/claude'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1);err=[]
N=int(sys.argv[1]) if len(sys.argv)>1 else 12
PL={'rien, sans jouer':dict(mat=0,pie=0,bal=10,joue=0,mur=0,dst=5),'rien, je me bats':dict(mat=0,pie=0,bal=10,joue=1,mur=0,dst=5),'défenses, sans jouer':dict(mat=42,pie=5,bal=22,joue=0,mur=4,dst=6),'défenses, je me bats':dict(mat=42,pie=5,bal=22,joue=1,mur=4,dst=6)}
try:
  with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':400,'height':200});g.on('pageerror',lambda e:err.append(str(e)[:300]))
    g.add_init_script("window.__stop=1");g.goto('http://localhost:8132/petits-jeux/la-ferme-3d/');g.wait_for_timeout(1200);g.add_script_tag(path='bot.js')
    for k,pl in PL.items():
      t0=time.time();r=[json.loads(g.evaluate("p=>__bot(p)",pl)) for _ in range(N)];g.wait_for_timeout(50)
      m=lambda f:sum(x[f] for x in r)/N;print(f"{k:22} victoire {100*sum(x['ok'] for x in r)/N:4.0f}% durée {m('t'):4.0f}s maison {m('maison'):4.0f} tués {m('tues'):4.1f} toits {m('toits'):.1f} morts {m('morts'):.1f} relais {m('relais'):.2f} champs {m('ch'):.0f} balles {m('bal'):.0f}  ({time.time()-t0:.0f}s)",flush=True)
    b.close()
finally:srv.kill()
print('erreurs',err[:4])
