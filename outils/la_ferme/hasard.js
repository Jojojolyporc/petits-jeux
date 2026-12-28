// node outils/la_ferme/hasard.js : 3 000 parties jouées au hasard, cherche les blocages, textes et jauges invalides
const m=require('./sim.js');let n=0,bad=0,long=0;const seen={};
for(let i=0;i<3000;i++){m.ex(`start('${['egal','equi','auto'][i%3]}',${i*31+5})`);
 try{m.ex(`(()=>{let k=0;const T=Object.keys(TA);while(S.phase!='fin'&&k++<40){if(S.arr)accueillir(S.mode=='egal'?votes().filter(v=>v.o).length>1:rnd()<.7);if(rnd()<.05)changerMode(pick(['egal','equi','auto']));for(const c of S.conseil)if(c.d&&!c.d.r){if(rnd()<.5)repondre(c.id,'creuser');repondre(c.id,pick(['accorder','refuser','promettre']))}
 for(const c of S.conseil)if(/undefined|NaN|[{}$]/.test(c.t))throw Error('texte '+c.t);
 for(let j=0;j<6;j++){const c=ri(0,76),e=pick(Object.keys(EL));if(!batir(e,c)&&rnd()<.05)demolir(c);if(rnd()<.04)annuler(c)}
 for(const p of adu()){const t=pick(T);affecter(p.id,t,t=='parler'?(pick(viv().filter(q=>q.id!=p.id))||p).id:t=='apprendre'?pick(Object.keys(APT)):null)}soiree();journee();if(S.phase=='attaque'){for(const o of['renforcer','sacrifier','replier','negocier'].sort(()=>rnd()-.5))if(rnd()<.6)ordre(o);resoudre();nuit(true)}
 for(const l of S.jour)if(/undefined|NaN|[{}$]/.test(l.t))throw Error('journal '+l.t);
 for(const p of viv())for(const g in JAU)if(!(p[g]>=0&&p[g]<=10))throw Error('jauge '+g+' '+p[g]);
 if(!(S.viv>=0&&S.mat>=0&&S.pie>=0))throw Error('stock '+[S.viv,S.mat,S.pie]);JSON.parse(JSON.stringify(S))}if(S.phase!='fin')throw Error('bloqué')})()`);n++}catch(e){bad++;if(bad<6)console.log(i,e.message,(e.stack||'').split('\n')[1])}}
console.log('parties aléatoires finies',n,'erreurs',bad);
let c=0;const w=x=>{if(typeof x=='string')c++;else if(Array.isArray(x))x.forEach(w);else if(x)Object.values(x).forEach(w)};w(m.ex('TXT'));w(m.ex('Object.values(SECR).map(s=>[s.i,s.aveu,s.fait,s.eff])'));console.log('textes',c);
