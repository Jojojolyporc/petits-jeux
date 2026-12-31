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
/* ---- leçons : chaque affirmation chiffrée est recalculée par le moteur ---- */
const L = {}; for (const l of M.LECONS) for (const p of l.pas) { if (p.id) L[p.id] = p;
  const t = p.main ? M.lireT(p.main) : []; if (p.choisir || p.jeter) { // une seule bonne réponse possible (à l'ordre près), sauf défausse libre
    const n = p.choisir || 1, s = new Set(); (function f(i, a) { if (a.length === n) { if (p.ok(a)) s.add(a.slice().sort((x, y) => x - y).join()); return; } for (let k = i; k < t.length; k++) f(k + 1, [...a, t[k]]); })(0, []); A(s.size >= 1, p.dis); if (p.choisir) A.equal(s.size, 1, p.dis); }
  if (p.opts) A(p.juste < p.opts.length); }
const att = (s, q = 2) => M.attentes(m(s), [], q).map(x => x.t), rg = p => p.rang[0].join('');
A.deepEqual(att(rg(L.manque)), m('36t')); A.deepEqual(att(rg(L.manque2)), m('36t')); A.deepEqual(att(rg(L.paires)), m('4t')); A.deepEqual(att(rg(L.attend)), m('69t')); A.deepEqual(att(L.hu.main), m('36t'));
{ const h = m(L.inutile.main), bons = [...new Set(h)].filter(t => { const r = h.slice(); r.splice(r.indexOf(t), 1); return M.attentes(r, [], 2).length; }); A.deepEqual(bons, m('1t')); }
A.equal(v(L.plus.rang[0].join(''))[1], 1); A.equal(v(L.plus.rang[1].join(''))[1], 2); A.equal(v(rg(L.v4))[1], 4); A.equal(v(rg(L.v8))[1], 8);
A.equal(M.CFG.kong.an * 3, 6); A.equal((1 + M.CFG.bonusPioche) * 3, 6); A.equal(M.CFG.cochon, 16);
for (const p of M.LECONS.flatMap(l => l.pas)) for (const s of [p.main, ...(p.rang || []).map(r => r.join(''))]) if (s) { const c = M.compter(m(s)); A(c.every(x => x <= 4) || (p.rang || []).flat().includes('='), p.dis); }
console.log('leçons : ok,', M.LECONS.length, 'leçons,', M.LECONS.reduce((a, l) => a + l.pas.length, 0), 'étapes');
/* ---- conseils et vue de l'invité, sur des manches entières ---- */
let nc = 0, gain = 0, fuites = 0; const N = 1200; for (let s = 0; s < N; s++) {
  const S = M.nouvellePartie({ mode: s % 2 ? 'zhan' : 'liu', echange: s % 3 > 0 }, s + 77);
  while (S.phase !== 'fin') {
    const p = M.attendus(S)[0]; let a; for (const q of [2]) { const V = M.vue(S, q); // rien de caché ne fuit, et l'invité a exactement les mêmes choix
      A(V.mur.every(x => x === -1)); for (const i of [1, 2, 3]) A(V.j[i].main.every(x => x === -1)); A.equal(V.graine, 0); if (S.tour !== q) A(V.pioche == null); A.equal(V.scores[0], S.scores[q]);
      const moi = M.attendus(S).includes(q); if (moi && S.phase !== 'reponse') A(M.attendus(V).includes(0)); if (S.phase === 'tour' && S.tour === q) A.deepEqual(M.options(V, 0), M.options(S, q)); if (S.phase === 'reponse') A.deepEqual(Object.keys(V.rep.opts), S.rep.opts[q] ? ['0'] : []); }
    if (p === 0 && !S.j[0].fige) { const k = M.conseil(S); nc++; A(k.txt && k.txt.length < 150, k.txt); a = k.a; if (a.a === 'jeter' && s % 5 === 0) M.remarque(S, a.t); if (a.a === 'jeter') A.equal(M.remarque(S, a.t), null); } else a = M.decider(S, p);
    M.agir(S, p, a);
  }
  const F = M.vue(S, 2); A.deepEqual(F.j[0].main, S.j[2].main); A.deepEqual(F.j[2].main, S.j[0].main); gain += S.scores[0];
}
console.log('conseils : ok,', nc, 'décisions valides ; en les suivant tous :', (gain / N).toFixed(2), 'pt par manche contre 3 IA ; vue de l’invité : ok');
