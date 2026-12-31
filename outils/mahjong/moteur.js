/* Mah-jong du Sichuan : moteur sans affichage. L'état S est un objet JSON simple.
   Tuiles 0..26 : 0-8 caractères (万), 9-17 bambous (条), 18-26 cercles (筒). Joueur suivant = p+1. */
const CFG = {
  plafondFan: 3,            // 2^3 = 8 points au plus
  bonusPioche: 1,           // hu sur sa propre pioche : base + 1 par adversaire
  kong: { ming: 2, bu: 1, an: 2 },
  cochon: 16,               // 花猪 : payé à chaque autre joueur qui n'est pas dans ce cas
};
const FANS = { pongs: ['Tout en pongs', '对对胡', 1], crochet: ['Attente dorée', '金钩钓', 1], couleur: ['Une seule couleur', '清一色', 2], paires: ['Sept paires', '七对', 2],
  racine: ['Racine', '根', 1], fleur: ['Hu après kong', '杠上花', 1], tir: ['Tir après kong', '杠上炮', 1], vol: ['Vol de kong', '抢杠胡', 1], fond: ['Dernière tuile', '海底捞月', 1] };
const coul = t => (t / 9) | 0;
const compter = m => { const c = new Array(27).fill(0); for (const t of m) c[t]++; return c; };
const oter = (m, t, n = 1) => { while (n--) { const i = m.indexOf(t); if (i < 0) throw new Error('tuile absente ' + t); m.splice(i, 1); } };
function alea(S) { let a = S.graine = (S.graine + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }

/* ---- décomposition d'une couleur : meilleur nombre de blocs partiels pour chaque (paire de tête, combinaisons) ---- */
const MEMO = new Map();
function couleurMax(c, d) {
  let k = 0; for (let i = 0; i < 9; i++) k = k * 5 + c[d + i];
  let r = MEMO.get(k); if (r) return r;
  r = new Int8Array(10).fill(-1); const a = c.slice(d, d + 9);
  (function rec(i, p, m, t) {
    while (i < 9 && !a[i]) i++;
    if (i === 9) { const j = p * 5 + Math.min(m, 4); if (t > r[j]) r[j] = t; return; }
    if (a[i] >= 3) { a[i] -= 3; rec(i, p, m + 1, t); a[i] += 3; }
    if (i < 7 && a[i + 1] && a[i + 2]) { a[i]--; a[i + 1]--; a[i + 2]--; rec(i, p, m + 1, t); a[i]++; a[i + 1]++; a[i + 2]++; }
    if (a[i] >= 2) { a[i] -= 2; if (!p) rec(i, 1, m, t); rec(i, p, m, t + 1); a[i] += 2; }
    if (i < 8 && a[i + 1]) { a[i]--; a[i + 1]--; rec(i, p, m, t + 1); a[i]++; a[i + 1]++; }
    if (i < 7 && a[i + 2]) { a[i]--; a[i + 2]--; rec(i, p, m, t + 1); a[i]++; a[i + 2]++; }
    a[i]--; rec(i, p, m, t); a[i]++;
  })(0, 0, 0, 0);
  MEMO.set(k, r); return r;
}
/* distance à la main prête (0 = prête, -1 = complète) ; besoin = combinaisons encore à faire ; couls = couleurs utilisables */
function distance(c, besoin, couls) {
  let f = new Int8Array(10).fill(-1); f[0] = 0;
  for (const s of couls) {
    const r = couleurMax(c, s * 9), g = new Int8Array(10).fill(-1);
    for (let i = 0; i < 10; i++) if (f[i] >= 0) for (let j = 0; j < 10; j++) if (r[j] >= 0) {
      const p = (i > 4) + (j > 4); if (p > 1) continue;
      const m = Math.min(4, i % 5 + j % 5), x = p * 5 + m, t = f[i] + r[j]; if (t > g[x]) g[x] = t;
    }
    f = g;
  }
  let best = 99;
  for (let i = 0; i < 10; i++) if (f[i] >= 0) { const m = Math.min(besoin, i % 5), d = 2 * besoin - 2 * m - Math.min(f[i], besoin - m) - (i > 4 ? 1 : 0); if (d < best) best = d; }
  return best;
}
function distPaires(c, couls) { let n = 0; for (const s of couls) for (let i = s * 9; i < s * 9 + 9; i++) n += c[i] >> 1; return 6 - Math.min(7, n); }
function distPongs(c, besoin, couls) { let b = 0, p = 0; for (const s of couls) for (let i = s * 9; i < s * 9 + 9; i++) { if (c[i] >= 3) b++; else if (c[i] === 2) p++; } b = Math.min(b, besoin); return 2 * besoin - 2 * b - Math.min(p, besoin - b + 1); }
const autres = q => q == null || q < 0 ? [0, 1, 2] : [0, 1, 2].filter(s => s !== q);

/* ---- main gagnante et valeur ---- */
function complete(c, expo) {
  let n = 0; for (const x of c) n += x;
  if (n % 3 !== 2 || n / 3 + expo.length < 4) return false;
  if (!expo.length && c.every(x => x % 2 === 0)) return true;
  return distance(c, 4 - expo.length, [0, 1, 2]) === -1;
}
/* c : tuiles en main, gagnante comprise. ctx : {fleur,tir,vol,fond}. Rend null si la main n'est pas gagnante. */
function valeur(c, expo, que, ctx = {}) {
  for (let i = que * 9; i < que * 9 + 9; i++) if (c[i]) return null;
  if (expo.some(e => coul(e.t) === que) || !complete(c, expo)) return null;
  const l = [], paires = !expo.length && c.every(x => x % 2 === 0);
  if (paires) l.push('paires');
  else { let trois = 0, deux = 0, autre = 0; for (const x of c) if (x) x === 3 ? trois++ : x === 2 ? deux++ : autre++; if (!autre && deux === 1) l.push('pongs'); if (expo.length === 4) l.push('crochet'); }
  const s = new Set(expo.map(e => coul(e.t))); c.forEach((x, i) => x && s.add(coul(i))); if (s.size === 1) l.push('couleur');
  const tot = c.slice(); for (const e of expo) tot[e.t] += e.k === 'pong' ? 3 : 4;
  for (const x of tot) if (x === 4) l.push('racine');
  for (const k of ['fleur', 'tir', 'vol', 'fond']) if (ctx[k]) l.push(k);
  const n = l.reduce((a, k) => a + FANS[k][2], 0);
  return { l, n, pts: 2 ** Math.min(n, CFG.plafondFan) };
}
/* tuiles qui complètent la main (hors celles dont on tient déjà les quatre) */
function attentes(main, expo, que) {
  const c = compter(main), r = [];
  for (const t of main) if (coul(t) === que) return r;
  for (const s of autres(que)) for (let t = s * 9; t < s * 9 + 9; t++) {
    if (c[t] + expo.reduce((a, e) => a + (e.t === t ? (e.k === 'pong' ? 3 : 4) : 0), 0) >= 4) continue;
    c[t]++; const v = valeur(c, expo, que); c[t]--; if (v) r.push({ t, pts: v.pts });
  }
  return r;
}
const memesAttentes = (a, b) => a.length === b.length && a.every((x, i) => x.t === b[i].t);

/* ---- déroulement ---- */
function nouvellePartie(opt, graine) { const S = { v: 1, opt: { mode: opt.mode, echange: !!opt.echange }, graine: graine | 0, manche: 0, donneur: 0, scores: [0, 0, 0, 0] }; S.donneur = (alea(S) * 4) | 0; nouvelleManche(S); return S; }
function nouvelleManche(S) {
  if (S.suivant != null) S.donneur = S.suivant;
  S.manche++; S.suivant = null; S.debut = true; S.nHu = 0; S.flux = []; S.kongs = []; S.tour = S.donneur; S.pioche = null; S.apresKong = false; S.der = null; S.rep = null; S.sens = null; S.choix = [null, null, null, null];
  const m = []; for (let t = 0; t < 27; t++) m.push(t, t, t, t);
  for (let i = m.length - 1; i > 0; i--) { const j = (alea(S) * (i + 1)) | 0; [m[i], m[j]] = [m[j], m[i]]; }
  S.j = [0, 1, 2, 3].map(() => ({ main: m.splice(0, 13).sort((a, b) => a - b), expo: [], def: [], que: null, hu: [], sorti: false, fige: false, passe: 0, surs: [], recu: null }));
  S.j[S.donneur].main.push(m.pop()); S.j[S.donneur].main.sort((a, b) => a - b);
  S.mur = m; S.phase = S.opt.echange ? 'echange' : 'que';
}
const actifs = S => [0, 1, 2, 3].filter(p => !S.j[p].sorti);
const apres = (S, p) => { for (let i = 1; i < 5; i++) { const q = (p + i) % 4; if (!S.j[q].sorti) return q; } };
function payer(S, de, a, n, motif) { S.scores[de] -= n; S.scores[a] += n; S.flux.push({ de, a, n, motif }); }
/* qui doit décider maintenant */
function attendus(S) {
  if (S.phase === 'echange' || S.phase === 'que') return [0, 1, 2, 3].filter(p => S.choix[p] == null);
  if (S.phase === 'tour') return [S.tour];
  if (S.phase === 'reponse') return Object.keys(S.rep.opts).map(Number).filter(p => S.rep.choix[p] == null);
  return [];
}
/* ce que p peut faire à son tour */
function options(S, p) {
  const j = S.j[p], c = compter(j.main), o = { hu: null, kongs: [], def: [] };
  const libre = S.pioche != null || S.debut; // juste après un pong, on ne peut que jeter
  const v = libre && valeur(c, j.expo, j.que, { fleur: S.apresKong, fond: !S.mur.length });
  if (v) o.hu = v;
  if (S.mur.length && libre) {
    const ref = j.fige ? attentesFigees(S, p) : null;
    for (let t = 0; t < 27; t++) if (coul(t) !== j.que) {
      if (c[t] === 4 && kongPermis(j, t, 'an', ref)) o.kongs.push({ t, k: 'an' });
      if (c[t] && j.expo.some(e => e.k === 'pong' && e.t === t) && (!j.fige || t === S.pioche)) o.kongs.push({ t, k: 'bu' });
    }
  }
  if (j.fige) o.def = [S.pioche];
  else { const q = j.main.filter(t => coul(t) === j.que); o.def = [...new Set(q.length ? q : j.main)]; }
  return o;
}
function attentesFigees(S, p) { const j = S.j[p], m = j.main.slice(); if (S.phase === 'tour' && S.tour === p && S.pioche != null) oter(m, S.pioche); return attentes(m, j.expo, j.que); }
/* main figée (血流) : kong permis seulement si les attentes ne changent pas */
function kongPermis(j, t, k, ref) { if (!j.fige) return true; const m = j.main.filter(x => x !== t); return memesAttentes(ref, attentes(m, [...j.expo, { k, t }], j.que)); }
/* réponses possibles à une tuile jetée (ou ajoutée à un pong : vol) */
function proposer(S, de, t, vol) {
  const opts = {};
  for (const p of actifs(S)) {
    if (p === de) continue; const j = S.j[p]; if (coul(t) === j.que) continue;
    const c = compter(j.main); c[t]++;
    const v = valeur(c, j.expo, j.que, { tir: !vol && S.der.apresKong, vol, fond: !vol && !S.mur.length }), o = {};
    if (v && v.pts > j.passe) o.hu = v;
    if (!vol && S.mur.length) {
      if (c[t] === 4 && kongPermis(j, t, 'ming', j.fige ? attentes(j.main, j.expo, j.que) : null)) o.kong = true;
      if (c[t] >= 3 && !j.fige) o.pong = true;
    }
    if (o.hu || o.kong || o.pong) opts[p] = o;
  }
  if (!Object.keys(opts).length) return false;
  S.phase = 'reponse'; S.rep = { t, de, vol: !!vol, opts, choix: {} }; return true;
}
function piocher(S, p, ev, kong) {
  if (!S.mur.length) { epuise(S, ev); return; }
  const t = kong ? S.mur.shift() : S.mur.pop(), j = S.j[p];
  j.main.push(t); j.main.sort((a, b) => a - b); j.passe = 0; S.tour = p; S.debut = false; S.pioche = t; S.apresKong = !!kong; S.phase = 'tour'; S.rep = null; ev.push({ e: 'pioche', p });
}
function gagner(S, p, t, v, de, ev, vol) {
  const j = S.j[p];
  if (de === p) for (const q of actifs(S)) { if (q !== p) payer(S, q, p, v.pts + CFG.bonusPioche, 'hu'); }
  else payer(S, de, p, v.pts, 'hu');
  j.hu.push({ t, de, n: S.nHu, pts: v.pts + (de === p ? CFG.bonusPioche : 0), l: v.l, main: j.main.slice(), expo: j.expo.slice() });
  ev.push({ e: 'hu', p, t, de, v, vol: !!vol });
}
function apresHu(S, gagnants, de, ev) {
  S.nHu++; if (S.suivant == null) S.suivant = gagnants.length > 1 ? de : gagnants[0];
  for (const p of gagnants) if (S.opt.mode === 'zhan') S.j[p].sorti = true; else S.j[p].fige = true;
  S.pioche = null; S.apresKong = false;
  if (actifs(S).length < 2) return finir(S, ev);
  let der = gagnants[0]; if (de !== der) der = gagnants.reduce((a, p) => ((p - de + 4) % 4 > (a - de + 4) % 4 ? p : a));
  piocher(S, apres(S, der), ev);
}
function payerKong(S, p, t, k, de, ev, frais) {
  const r = { p, t, k, pays: [], rendu: false };
  if (k === 'ming') r.pays.push([de, CFG.kong.ming]);
  else if (k === 'an' || frais) for (const q of actifs(S)) if (q !== p) r.pays.push([q, CFG.kong[k]]);
  for (const [q, n] of r.pays) payer(S, q, p, n, 'kong');
  S.kongs.push(r); ev.push({ e: 'kong', p, t, k, n: r.pays.reduce((a, x) => a + x[1], 0) });
}
function rendreKong(S, r, motif) { if (r.rendu) return; r.rendu = true; for (const [q, n] of r.pays) payer(S, r.p, q, n, motif); }
/* applique la décision a du joueur p ; rend la liste d'événements */
function agir(S, p, a) {
  const ev = [], j = S.j[p];
  if (!attendus(S).includes(p)) throw new Error('pas à ' + p);
  if (S.phase === 'echange') {
    if (a.t.length !== 3 || new Set(a.t.map(coul)).size !== 1) throw new Error('échange invalide');
    const m = j.main.slice(); a.t.forEach(t => oter(m, t)); S.choix[p] = a.t.slice();
    if (S.choix.every(Boolean)) {
      S.sens = 1 + ((alea(S) * 3) | 0);
      S.choix.forEach((l, q) => l.forEach(t => oter(S.j[q].main, t)));
      S.choix.forEach((l, q) => { const d = S.j[(q + S.sens) % 4]; d.main.push(...l); d.main.sort((x, y) => x - y); d.recu = l.slice(); });
      S.choix = [null, null, null, null]; S.phase = 'que'; ev.push({ e: 'echange', sens: S.sens });
    }
  } else if (S.phase === 'que') {
    if (![0, 1, 2].includes(a.que)) throw new Error('couleur invalide');
    S.choix[p] = a.que;
    if (S.choix.every(x => x != null)) { S.choix.forEach((q, i) => { S.j[i].que = q; S.j[i].recu = null; }); S.phase = 'tour'; S.tour = S.donneur; ev.push({ e: 'que' }); }
  } else if (S.phase === 'tour') {
    const o = options(S, p);
    if (a.a === 'hu') { if (!o.hu) throw new Error('hu impossible'); const t = S.pioche != null ? S.pioche : j.main[j.main.length - 1]; oter(j.main, t); gagner(S, p, t, o.hu, p, ev); apresHu(S, [p], p, ev); }
    else if (a.a === 'kong') {
      const k = o.kongs.find(x => x.t === a.t); if (!k) throw new Error('kong impossible');
      if (k.k === 'an') { oter(j.main, a.t, 4); j.expo.push({ k: 'an', t: a.t }); j.surs = []; payerKong(S, p, a.t, 'an', null, ev); piocher(S, p, ev, true); }
      else { oter(j.main, a.t); S.der = { p, t: a.t, frais: S.pioche === a.t }; S.pioche = null; if (!proposer(S, p, a.t, true)) finirBu(S, ev); }
    } else {
      if (!o.def.includes(a.t)) throw new Error('défausse interdite ' + a.t);
      oter(j.main, a.t); S.debut = false; j.def.push(a.t); if (!j.fige && a.t !== S.pioche) j.surs = []; for (const q of [0, 1, 2, 3]) S.j[q].surs.push(a.t);
      S.der = { p, t: a.t, apresKong: S.apresKong }; S.pioche = null; S.apresKong = false; ev.push({ e: 'defausse', p, t: a.t });
      if (!proposer(S, p, a.t, false)) piocher(S, apres(S, p), ev);
    }
  } else if (S.phase === 'reponse') {
    const o = S.rep.opts[p]; if (a.a !== 'passer' && !o[a.a]) throw new Error('réponse impossible');
    S.rep.choix[p] = a.a; resoudre(S, ev);
  }
  return ev;
}
function finirBu(S, ev) { const { p, t, frais } = S.der; const e = S.j[p].expo.find(x => x.k === 'pong' && x.t === t); e.k = 'bu'; payerKong(S, p, t, 'bu', null, ev, frais); piocher(S, p, ev, true); }
function resoudre(S, ev) {
  const R = S.rep, ps = Object.keys(R.opts).map(Number), hu = ps.filter(p => R.choix[p] === 'hu');
  if (ps.some(p => R.choix[p] == null && (R.opts[p].hu || !hu.length))) return;
  for (const p of ps) if (R.opts[p].hu && R.choix[p] !== 'hu') S.j[p].passe = Math.max(S.j[p].passe, R.opts[p].hu.pts);
  const de = R.de, t = R.t; S.rep = null;
  if (hu.length) {
    if (!R.vol) S.j[de].def.pop();
    if (!R.vol && S.der.apresKong) { const k = S.kongs.filter(x => x.p === de).pop(); if (k && !k.rendu) { rendreKong(S, k, 'kong rendu'); ev.push({ e: 'rendu', p: de }); } }
    hu.sort((a, b) => (a - de + 4) % 4 - (b - de + 4) % 4);
    for (const p of hu) gagner(S, p, t, R.opts[p].hu, de, ev, R.vol);
    return apresHu(S, hu, de, ev);
  }
  if (R.vol) return finirBu(S, ev);
  const q = ps.find(p => R.choix[p] === 'kong' || R.choix[p] === 'pong');
  if (q == null) return piocher(S, apres(S, de), ev);
  const j = S.j[q]; S.j[de].def.pop();
  if (R.choix[q] === 'kong') { oter(j.main, t, 3); j.expo.push({ k: 'ming', t, de }); payerKong(S, q, t, 'ming', de, ev); piocher(S, q, ev, true); }
  else { oter(j.main, t, 2); j.expo.push({ k: 'pong', t, de }); S.phase = 'tour'; S.tour = q; S.pioche = null; S.apresKong = false; ev.push({ e: 'pong', p: q, t, de }); }
}
/* mur épuisé : 查花猪, 查大叫, remboursement des kongs */
function epuise(S, ev) {
  const reste = [0, 1, 2, 3].filter(p => !S.j[p].hu.length), etat = {}, max = {};
  for (const p of reste) {
    const j = S.j[p], cs = new Set([...j.main.map(coul), ...j.expo.map(e => coul(e.t))]);
    if (cs.size === 3) { etat[p] = 'cochon'; continue; }
    const a = attentes(j.main, j.expo, j.que); etat[p] = a.length ? 'pret' : 'pasPret'; max[p] = Math.max(0, ...a.map(x => x.pts));
  }
  for (const p of reste) if (etat[p] === 'cochon') for (let q = 0; q < 4; q++) if (etat[q] !== 'cochon') payer(S, p, q, CFG.cochon, 'cochon');
  for (const p of reste) if (etat[p] === 'pasPret') for (const q of reste) if (etat[q] === 'pret') payer(S, p, q, max[q], 'pas prêt');
  for (const k of S.kongs) if (etat[k.p] && etat[k.p] !== 'pret') rendreKong(S, k, 'kong rendu');
  S.etats = etat; if (S.suivant == null) S.suivant = S.donneur; finir(S, ev, true);
}
function finir(S, ev, mur) { if (!mur) S.etats = {}; S.phase = 'fin'; S.murVide = !!mur; S.pioche = null; ev.push({ e: 'fin' }); }
/* vérifie que les 108 tuiles sont là et que les scores s'annulent */
function verifier(S) {
  const c = new Array(27).fill(0), aj = t => c[t]++; S.mur.forEach(aj);
  const vus = new Set();
  for (const j of S.j) { j.main.forEach(aj); j.def.forEach(aj); for (const e of j.expo) c[e.t] += e.k === 'pong' ? 3 : 4; for (const h of j.hu) if (!vus.has(h.n)) { vus.add(h.n); c[h.t]++; } }
  return { ok: c.every(x => x === 4), c, somme: S.scores.reduce((a, b) => a + b, 0) };
}
