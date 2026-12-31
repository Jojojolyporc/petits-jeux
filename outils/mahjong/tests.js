/* Tests des règles sur des mains connues, puis invariants sur des manches complètes. node outils/mahjong/tests.js */
const M = require('./charger.js'), A = require('assert');
const m = s => { const r = []; for (const [, d, c] of s.matchAll(/(\d+)([wtb])/g)) for (const x of d) r.push('wtb'.indexOf(c) * 9 + +x - 1); return r; };
const v = (s, expo = [], que = 2, ctx) => { const r = M.valeur(M.compter(m(s)), expo, que, ctx); return r && [r.l.sort().join('+'), r.pts]; };
const E = (k, s) => ({ k, t: m(s)[0] });
A.deepEqual(v('123456789w11123t'.replace('11123t', '12355t')), ['', 1]);
A.deepEqual(v('111222333w44455t'), ['pongs', 2]);
A.deepEqual(v('11223344556677w'), ['couleur+paires', 8]);
A.deepEqual(v('1122335577w1199t'), ['paires', 4]);
A.deepEqual(v('1111335577w1199t'), ['paires+racine', 8]);
A.deepEqual(v('11123455678999w'), ['couleur', 4]);
A.deepEqual(v('123456789w12355b'), null, 'couleur écartée encore en main');
A.deepEqual(v('55w', [E('pong', '1w'), E('an', '2t'), E('pong', '3t'), E('bu', '9w')]), ['crochet+pongs+racine+racine', 8]);
A.deepEqual(v('55w', [E('pong', '1w'), E('pong', '2w'), E('pong', '3w'), E('pong', '9w')]), ['couleur+crochet+pongs', 8]);
A.deepEqual(v('123w55t', [E('pong', '1w'), E('pong', '2t'), E('pong', '3t')]), ['racine', 2]);
A.deepEqual(v('123456789w12355t', [], 2, { fond: 1, tir: 1 }), ['fond+tir', 4]);
A.deepEqual(M.attentes(m('1112345678999w'), [], 2).map(x => x.t + 1), [1, 2, 3, 4, 5, 6, 7, 8, 9]);
A.deepEqual(M.attentes(m('1111w234567888t'), [], 2).map(x => x.t).includes(0), false);
A.deepEqual(M.attentes(m('5w'), [E('pong', '1w'), E('pong', '2t'), E('pong', '3t'), E('pong', '9w')], 2).map(x => x.t), [4]);
// distance contre force brute : 0 si et seulement si au moins une tuile complète
let g = { graine: 5 }, rnd = () => { let a = g.graine = (g.graine * 1103515245 + 12345) & 0x7fffffff; return a / 0x7fffffff; };
let prets = 0; for (let k = 0; k < 60000; k++) {
  const mur = []; for (let t = 0; t < 12; t++) mur.push(t, t, t, t); const c = new Array(27).fill(0);
  for (let i = 0; i < 13; i++) { const j = (rnd() * mur.length) | 0; c[mur.splice(j, 1)[0]]++; }
  let ok = false; for (let t = 0; t < 27; t++) { if (c[t] === 4) continue; c[t]++; if (M.distance(c, 4, [0, 1, 2]) === -1) ok = true; c[t]--; }
  const d = M.distance(c, 4, [0, 1, 2]); if (ok) A.equal(d, 0); else if (d === 0) A(c.includes(4)); prets += ok;
}
console.log('mains connues : ok ; distance vérifiée sur 60000 mains dont', prets, 'prêtes');
// invariants : joueurs au hasard, tous les chemins
const vus = {}; for (const mode of ['zhan', 'liu']) for (const echange of [true, false]) for (let s = 0; s < 1500; s++) {
  const S = M.nouvellePartie({ mode, echange }, s * 7 + 1); let n = 0;
  while (S.phase !== 'fin') {
    A(n++ < 2000); const ps = M.attendus(S), p = ps[(rnd() * ps.length) | 0]; let a;
    if (S.phase === 'echange' || S.phase === 'que' || rnd() < 0.6) a = M.decider(S, p, 'simple');
    else if (S.phase === 'tour') { const o = M.options(S, p), l = o.def.map(t => ({ a: 'jeter', t })); if (o.hu && !S.j[p].fige) l.push({ a: 'hu' }, { a: 'hu' }); o.kongs.forEach(k => l.push({ a: 'kong', t: k.t }, { a: 'kong', t: k.t })); a = l[(rnd() * l.length) | 0]; if (o.hu && S.j[p].fige) a = { a: 'hu' }; }
    else { const o = S.rep.opts[p]; const l = ['passer', ...Object.keys(o)]; a = { a: l[(rnd() * l.length) | 0] }; }
    for (const e of M.agir(S, p, a)) vus[e.e + (e.k || '') + (e.vol ? 'vol' : '')] = (vus[e.e + (e.k || '') + (e.vol ? 'vol' : '')] || 0) + 1;
    const c = M.verifier(S); const enVol = S.phase === 'reponse' && S.rep.vol; A(enVol || c.ok, 'tuiles ' + mode + s + JSON.stringify(c.c)); A.equal(c.somme, 0);
    S.j.forEach((j, q) => { const t = j.main.length + 3 * j.expo.length; const att = S.phase === 'fin' ? null : (S.phase === 'tour' && S.tour === q) || ((S.phase === 'echange' || S.phase === 'que') && q === S.donneur) ? 14 : 13; if (att && S.phase !== 'fin' && !(enVol && S.rep.de === q)) A.equal(t, att, mode + ' ' + s); });
  }
  if (mode === 'zhan') A(S.j.filter(j => j.hu.length).length === 3 || S.murVide); else A(S.murVide);
  S.flux.forEach(f => vus['flux ' + f.motif] = (vus['flux ' + f.motif] || 0) + 1);
}
console.log('invariants : ok sur 6000 manches', vus);
