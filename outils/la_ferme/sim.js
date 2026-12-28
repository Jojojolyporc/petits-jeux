// node outils/la_ferme/sim.js 500 : parties simulées par stratégie et par mode de commandement
const fs=require('fs');
const h=fs.readFileSync(__dirname+'/../../la-ferme/index.html','utf8'),src=h.slice(h.indexOf('/*TEXTES'),h.indexOf('/*FIN MOTEUR*/'));eval(src.replace(/^const /gm,'var ').replace(/^let /gm,'var '));
// joueur automatique : pol={champs,def,garde,max,ecoute}
function placeAut(k){const near=i=>{const[x,y]=xy(i);return Math.abs(x-5)+Math.abs(y-3)};let c=[...Array(77).keys()].filter(i=>!peutBatir(k,i));if(!c.length)return;const tal=i=>vois(i).some(j=>S.map[j].el=='talus'||S.map[j].ch=='talus');
 if(['palissade','douve'].includes(k)){let b=null;for(const co of[0,1,2,3]){const q=chemin(co);if(!b||q.d<b.d)b=q}const p=b.p.filter(i=>i!=HOME&&c.includes(i)&&!tal(i));if(p.length)return batir(k,p[p.length-1])}
 c=c.filter(i=>near(i)>=2).sort((a,b)=>near(a)-near(b));if(k=='champ')c=c.filter(i=>near(i)<=4);if(c.length)batir(k,c[0])}
const ev=(p,g)=>{const x=vu(p,g);return x?x.v:6};
function jour(pol){const C=chef();if(S.arr)accueillir(viv().length+S.arr.L.length<=pol.max&&S.viv>besoinV()*3);
 for(const c of S.conseil)if(c.d&&!c.d.r){const p=P(c.id);let o='accorder';if(!pol.ecoute)o='refuser';else if(c.d.k=='secu'&&!pol.garde)o='refuser';repondre(c.id,o)}
 const nc=nb('champ')+S.chant.filter(c=>c.k=='champ').length,ord=[];const md=Math.min(...[0,1,2,3].map(c=>chemin(c).d));
 if(S.chant.length<2){if(viv().length>eauDispo())ord.push('citerne');if(nc<pol.champs&&(S.t<9||S.t>13&&S.t<18))ord.push('champ');if(viv().length>lits())ord.push('logement');if(pol.salle&&!has('salle')&&S.t>6)ord.push('salle');if(md<pol.def*Math.min(1,S.t/14+.2))ord.push(best('aqua',true)>=5&&S.mat<8?'douve':'palissade','douve');if(pol.tour&&!has('tourelle')&&S.t>8)ord.push('tourelle');if(pol.radio&&!has('radio'))ord.push('radio');
  for(const k of ord){const n=S.chant.length;placeAut(k);if(S.chant.length>n)break}}
 const L=adu().filter(p=>!p.aband&&!p.lock).sort((a,b)=>ev(b,'en')-ev(a,'en')),need=[];if(pol.garde)need.push('garde');if(S.viv<besoinV()*6)need.unshift('chasse','peche');else if(S.viv<besoinV()*12)need.push('chasse');if(viv().some(p=>ev(p,'san')<=5))need.push('soin');if(S.chant.length)need.unshift('chantier');if(has('champ')&&(S.t<13||S.t>13))for(let i=0;i<Math.ceil(nb('champ')/3);i++)need.unshift('champ');if(S.mat<10)need.push('bois');need.push('chasse','peche','bois');if(S.pie<4&&S.t>5)need.push('ruines');
 const libre=L.filter(p=>ev(p,'en')>=4&&ev(p,'san')>4);if(pol.ecoute&&C.en>=2){const q=viv().find(q=>q.aband)||adu().filter(q=>q.id!=C.id&&(ev(q,'mor')<=4||q.conf<4)).sort((a,b)=>a.mor-b.mor)[0];if(q&&(ev(q,'mor')<=4||S.t%2)){affecter(C.id,'parler',q.id);const i=libre.indexOf(C);if(i>=0)libre.splice(i,1)}}
 L.filter(p=>ev(p,'en')<4||ev(p,'san')<=4).forEach(p=>affecter(p.id,'repos'));
 for(const t of need){if(!libre.length)break;const a=TA[t].a,ok=libre.filter(p=>possible(p,t)&&p.no!=t&&!(TA[t].c>=4&&ev(p,'en')<4)&&!(t=='garde'&&p.garde>=2));if(!ok.length)continue;ok.sort((x,y)=>aptV(y,a)*1-aptV(x,a)*1);const p=ok[0];affecter(p.id,t);libre.splice(libre.indexOf(p),1)}
 libre.forEach(p=>affecter(p.id,ev(p,'en')<7?'repos':'chasse'));if(pol.salle)soiree();
 journee();if(S.phase=='attaque'){const a=S.att,d=defense(a,false);if(d<a.f){if(a.k=='pillards'&&S.viv>40)ordre('negocier');if(a.paix!==true)ordre(defense(a,true)>=a.f-2?'renforcer':'sacrifier');if(!a.paix&&defense(a,a.tous)<a.f-6)ordre('replier')}resoudre();nuit(true)}}
function partie(mode,pol,seed){start(mode,seed);let n=0;while(S.phase!='fin'&&n++<40)jour(pol);return S}
module.exports={partie,get S(){return S},ex:x=>eval(x)};
if(require.main===module){const N=+process.argv[2]||400,POL={
 'Équilibré':{champs:3,def:5,garde:1,max:7,ecoute:1,salle:1},
 'Petit discret':{champs:1,def:3,garde:1,max:5,ecoute:1,salle:0},
 'Grand défendu':{champs:5,def:7,garde:1,max:8,ecoute:1,salle:1,tour:1},
 'Sans garde':{champs:3,def:5,garde:0,max:7,ecoute:1,salle:1},
 'Sans écouter':{champs:3,def:5,garde:1,max:7,ecoute:0,salle:1},
 'Rien construire':{champs:1,def:0,garde:0,max:5,ecoute:0}};
 console.log('stratégie        mode  survie hiver | vivants morts partis abandons attaques percées sec horde% moral');
 for(const k in POL)for(const m of['egal','equi','auto']){let s={g:0,h:0,v:0,d:0,p:0,a:0,at:0,pe:0,se:0,m:0,ef:0};for(let i=0;i<N;i++){const S=partie(m,POL[k],i*7919+1);const v=S.gens.filter(p=>!p.mort&&!p.parti);s.g+=S.fin.g;s.h+=!!S.fin.hiver;s.v+=v.length;s.d+=S.morts.length;s.p+=S.hist.partis;s.a+=v.filter(p=>p.aband).length;s.at+=S.hist.att;s.pe+=S.hist.perc;s.se+=S.hist.sec||0;s.m+=v.length?v.reduce((a,p)=>a+p.mor,0)/v.length:0;s.ef+=S.gens.some(p=>p.sx=='e'&&p.mort)}
  const f=x=>(x/N).toFixed(1).padStart(5),pc=x=>(100*x/N).toFixed(0).padStart(4)+'%';console.log(k.padEnd(16),m,pc(s.g),pc(s.h),'|',f(s.v),f(s.d),f(s.p),f(s.a),f(s.at),f(s.pe),f(s.se),' enf†'+pc(s.ef),f(s.m))}}
