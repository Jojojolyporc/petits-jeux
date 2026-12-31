/* Mesures : node outils/mahjong/simuler.js [manches] */
const M = require('./charger.js'), N = +process.argv[2] || 1000;
function jouer(opt, graine, niv) { const S = M.nouvellePartie(opt, graine); let tours = 0; while (S.phase !== 'fin') { const p = M.attendus(S)[0]; if (S.phase === 'tour') tours++; M.agir(S, p, M.decider(S, p, niv(p))); } return [S, tours]; }
for (const mode of ['zhan', 'liu']) {
  const t0 = Date.now(), f = {}, hus = [0, 0, 0, 0, 0]; let tours = 0, vide = 0, pts = 0, nh = 0, auto = 0, coch = 0, pp = 0, max = 0, kong = 0, pong = 0, nhj = 0;
  for (let s = 0; s < N; s++) { const [S, t] = jouer({ mode, echange: s % 2 === 0 }, s + 1, () => ''); tours += t; vide += S.murVide; const g = S.j.filter(j => j.hu.length).length; hus[g]++; for (const j of S.j) { pong += j.expo.filter(e => e.k === 'pong').length; for (const h of j.hu) { nh++; pts += h.pts; auto += h.de === S.j.indexOf(j); h.l.forEach(x => f[x] = (f[x] || 0) + 1); } } kong += S.kongs.length; for (const e of Object.values(S.etats)) { coch += e === 'cochon'; pp += e === 'pasPret'; } max = Math.max(max, ...S.scores.map(Math.abs)); }
  console.log(mode, { manches: N, tours: (tours / N).toFixed(1), murVide: (vide / N * 100).toFixed(1) + '%', gagnants: hus.map(x => (x / N * 100).toFixed(1)), huParManche: (nh / N).toFixed(2), ptsParHu: (pts / nh).toFixed(2), pioche: (auto / nh * 100).toFixed(0) + '%', cochons: coch, pasPret: pp, kongs: (kong / N).toFixed(2), pongs: (pong / N).toFixed(2), ecartMax: max, msParManche: ((Date.now() - t0) / N).toFixed(1) });
  console.log('  mains :', Object.fromEntries(Object.entries(f).map(([k, x]) => [k, (x / nh * 100).toFixed(1) + '%'])));
  // 1 IA complète contre 3 IA simples (vitesse seule), place tournante
  let g = 0, q = 0; for (let s = 0; s < N; s++) { const x = s % 4, [S] = jouer({ mode, echange: true }, s + 5e5, p => p === x ? '' : 'simple'); g += S.scores[x]; q += S.scores[x] ** 2; }
  const m = g / N; console.log('  IA contre 3 IA simples : ' + m.toFixed(2) + ' pts/manche ±' + (1.96 * Math.sqrt((q / N - m * m) / N)).toFixed(2));
}
