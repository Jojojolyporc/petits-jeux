// node outils/grand_fond/simuler.js [parties] — mesure l'équilibrage IA contre IA
const fs = require('fs'), path = require('path');
const html = path.join(__dirname, '../../grand-fond/index.html');
let G;
if (fs.existsSync(html)) { const src = fs.readFileSync(html, 'utf8').match(/<script id="moteur">([\s\S]*?)<\/script>/)[1]; const m = { exports: {} }; new Function('module', src)(m); G = m.exports; }
else G = require('./moteur.js');
const N = +process.argv[2] || 3000, noms = Object.keys(G.TEMPERAMENTS);
if (process.argv[3]) Object.assign(G.CFG.air, JSON.parse(process.argv[3]));
for (const nb of [2, 3, 4, 5, 6]) {
  let tours = 0, ret = 0, dep = 0, asph = 0, scores = 0, gagnant = 0, decis = 0; const v = {}, p = {}, r = {}, prof = [0, 0, 0, 0];
  for (let g = 0; g < N; g++) {
    const s = G.nouvellePartie(Array.from({ length: nb }, (_, i) => ({ nom: 'J' + i, ia: noms[(g * 7 + i * (1 + g % 4)) % 5] })), g * 7919 + 13);
    let k = 0;
    while (s.phase !== 'fin') {
      if (++k > 5000) throw Error('boucle ' + g);
      if (s.phase === 'debut') tours++; if (s.phase === 'des' || s.phase === 'case' || s.phase === 'lancer') decis++;
      G.agir(s, G.decider(s)).forEach(e => { if (e.t === 'finPlongee') { asph += s.bilan.asphyxie; s.bilan.joueurs.forEach((b, i) => { dep++; ret += b.rentre; const t = s.joueurs[i].ia; r[t] = r[t] || [0, 0]; r[t][0] += b.rentre; r[t][1]++; if (b.rentre) b.objets.forEach(o => prof[o.z]++); }); } });
      const total = s.chemin.reduce((a, o) => a + (o ? (o.b ? o.b.length : 1) : 0), 0) + s.joueurs.reduce((a, j) => a + j.butin.length + j.charge.reduce((x, o) => x + (o.b ? o.b.length : 1), 0), 0);
      if (total !== 30) throw Error('trésors perdus ' + total);
    }
    const c = G.classement(s); s.joueurs.forEach(j => { p[j.ia] = (p[j.ia] || 0) + 1; scores += j.score; });
    const w = c.filter(x => x.rang === 1); w.forEach(x => { const t = s.joueurs[x.i].ia; v[t] = (v[t] || 0) + 1 / w.length; }); gagnant += c[0].score;
  }
  console.log(`${nb} joueurs | tours/partie ${(tours / N).toFixed(0)} décisions ${(decis / N).toFixed(0)} | retours ${(100 * ret / dep).toFixed(0)}% | asphyxie ${(100 * asph / N / 3).toFixed(0)}% | score moyen ${(scores / N / nb).toFixed(1)} vainqueur ${(gagnant / N).toFixed(1)} | rapportés ${prof.map(x => (x / N).toFixed(1)).join('/')}`);
  console.log('   ' + noms.map(t => `${t}: victoires ×${(v[t] / p[t] * nb).toFixed(2)} retours ${(100 * r[t][0] / r[t][1]).toFixed(0)}%`).join(' | '));
}
