/* Adversaires : n'utilisent que ce qu'un joueur voit (sa main, les défausses, les combinaisons posées, les tuiles gagnantes). */
const IA = { cadence: [0.30, 0.16, 0.26, 0.38, 0.5, 0.55, 0.6], reponsePongs: 2.2, danger: 0.2, pong: 0.9, kCoul: 0.6, kPongs: 0.5, kPaires: 0.3, melange: 0.5, ecart: 3, fin: 0.25, tirs: 2.6, plus: 0.8, seuil2: 0.9 };
function invisibles(S, p) {
  const r = new Array(27).fill(4), m = t => r[t]--;
  S.j[p].main.forEach(m);
  S.j.forEach((j, q) => { j.def.forEach(m); for (const e of j.expo) r[e.t] -= e.k === 'pong' ? 3 : 4; });
  const vus = new Set(); for (const j of S.j) for (const h of j.hu) if (!vus.has(h.n)) { vus.add(h.n); r[h.t]--; }
  return r.map(x => Math.max(0, x));
}
/* probabilité de franchir toutes les étapes en n pioches */
function chance(etapes, n) { let f = [1, ...etapes.map(() => 0)]; for (let i = 0; i < n; i++) for (let k = etapes.length; k > 0; k--) { const g = f[k - 1] * etapes[k - 1]; f[k] += g; f[k - 1] -= g; } return f[etapes.length]; }
/* à une tuile de la main prête : qualité moyenne de la meilleure attente obtenue */
function deuxieme(c, f, zone, inv, tot) {
  const ts = []; for (const s of zone) for (let t = s * 9; t < s * 9 + 9; t++) ts.push(t);
  let som = 0, poids = 0;
  for (const t of ts) if (inv[t] && c[t] < 4) {
    c[t]++; if (f(c) < 1) { let b = 0; inv[t]--;
      for (let x = 0; x < 27; x++) if (c[x]) { c[x]--; if (f(c) === 0) { let u = 0; for (const y of ts) if (inv[y] && c[y] < 4) { c[y]++; if (f(c) < 0) u += inv[y]; c[y]--; } if (u > b) b = u; } c[x]++; }
      inv[t]++; som += b * inv[t]; poids += inv[t]; } c[t]--;
  }
  return poids ? Math.min(0.9, som / poids / tot * IA.tirs) : 0.01;
}
/* intérêt d'une main au repos (13, 10, 7… tuiles) */
function interet(c, expo, que, inv, n, simple) {
  const besoin = 4 - expo.length, couls = autres(que); let tot = 0; for (const x of inv) tot += x; tot = Math.max(tot, 1);
  let rac = 0; for (let t = 0; t < 27; t++) { if (coul(t) === que) continue; const e = expo.find(x => x.t === t); if ((e ? (e.k === 'pong' ? 3 : 4) : 0) + c[t] === 4) rac++; }
  const cs = new Set(expo.map(e => coul(e.t))), buts = [[x => distance(x, besoin, couls), couls, rac, 1, 1]];
  if (!simple) {
    if (cs.size < 2) for (const s of couls) if (!cs.size || cs.has(s)) buts.push([x => distance(x, besoin, [s]), [s], rac + 2, 1, IA.kCoul]);
    buts.push([x => distPongs(x, besoin, couls), couls, rac + 1, IA.reponsePongs, IA.kPongs]);
    if (!expo.length) buts.push([x => distPaires(x, couls), couls, rac + 2, 1, IA.kPaires]);
  }
  let best = 0, somme = 0, dBase = 9;
  for (const [f, zone, fan, rep, kk] of buts) {
    const d = f(c); if (fan === rac) dBase = d; else if (d > dBase + IA.ecart) continue;
    let u = 0; for (const s of zone) for (let t = s * 9; t < s * 9 + 9; t++) if (inv[t] && c[t] < 4) { c[t]++; if (f(c) < d) u += inv[t]; c[t]--; }
    const q = Math.min(0.9, u / tot * (d <= 0 ? IA.tirs : rep)), et = [q]; for (let k = d - 1; k >= 0; k--) et.push(k === 0 ? IA.fin * kk : Math.min(0.6, IA.cadence[Math.min(k, 6)] * kk));
    if (d === 1 && rep === 1 && kk > IA.seuil2) et[1] = deuxieme(c, f, zone, inv, tot);
    const g = chance(et, n) * (2 ** Math.min(fan, CFG.plafondFan) + IA.plus) + u * 1e-4; somme += g; if (g > best) best = g;
  }
  return best + IA.melange * (somme - best);
}
function risque(S, p, t, inv) {
  let r = 0;
  for (const q of actifs(S)) if (q !== p) {
    const j = S.j[q]; if (coul(t) === j.que || (j.surs.includes(t) && !j.fige)) continue;
    const pret = j.fige ? 1 : Math.min(0.85, 0.045 * j.def.length + 0.13 * j.expo.length), r9 = t % 9, centre = r9 === 0 || r9 === 8 ? 0.6 : r9 === 1 || r9 === 7 ? 0.85 : 1.1;
    let v = 2.2; const cs = new Set(j.expo.map(e => coul(e.t))); if (j.expo.length > 1 && cs.size === 1) v = cs.has(coul(t)) ? 5 : 1;
    r += pret * 0.11 * centre * (0.4 + 0.25 * inv[t]) * v;
  }
  return r * IA.danger;
}
function decider(S, p, niveau) {
  const j = S.j[p], simple = niveau === 'simple';
  if (S.phase === 'echange') {
    const c = compter(j.main); let best = null;
    for (let s = 0; s < 3; s++) {
      const l = j.main.filter(t => coul(t) === s); if (l.length < 3) continue;
      const lien = t => (c[t] - 1) * 3 + (t % 9 > 0 ? Math.min(2, c[t - 1]) * 2 : 0) + (t % 9 < 8 ? Math.min(2, c[t + 1]) * 2 : 0) + (t % 9 > 1 ? c[t - 2] : 0) * 0.8 + (t % 9 < 7 ? c[t + 2] : 0) * 0.8;
      const x = l.map(t => [lien(t), t]).sort((a, b) => a[0] - b[0]).slice(0, 3), n = x.reduce((a, b) => a + b[0], 0) + l.length * 2.5;
      if (!best || n < best.n) best = { n, t: x.map(y => y[1]) };
    }
    return { t: best.t };
  }
  const inv = invisibles(S, p), n = Math.max(1, Math.round(S.mur.length / Math.max(1, actifs(S).length)));
  if (S.phase === 'que') { const c = compter(j.main); let b = null; for (let s = 0; s < 3; s++) { let k = 0; for (let i = s * 9; i < s * 9 + 9; i++) k += c[i]; const g = interet(c, [], s, inv, 13) - 0.02 * k; if (!b || g > b.g) b = { g, s }; } return { que: b.s }; }
  const jeter = (c, expo, choix) => { let b = null; for (const t of choix) { c[t]--; const g = interet(c, expo, j.que, inv, n, simple) - (simple ? 0 : risque(S, p, t, inv)); c[t]++; if (!b || g > b.g) b = { g, t }; } return b; };
  if (S.phase === 'tour') {
    const o = options(S, p); if (o.hu) return { a: 'hu' };
    const c = compter(j.main), d = o.def.length === 1 && !o.kongs.length ? { g: 0, t: o.def[0] } : jeter(c, j.expo, o.def);
    for (const k of o.kongs) {
      if (j.fige) return { a: 'kong', t: k.t };
      const e = k.k === 'an' ? [...j.expo, { k: 'an', t: k.t }] : j.expo.map(x => x.t === k.t ? { k: 'bu', t: k.t } : x), nb = k.k === 'an' ? 4 : 1; c[k.t] -= nb; const g = interet(c, e, j.que, inv, n, simple); c[k.t] += nb;
      if (g > d.g * 0.8) return { a: 'kong', t: k.t };
    }
    return { a: 'jeter', t: d.t };
  }
  const o = S.rep.opts[p], t = S.rep.t; if (o.hu) return { a: 'hu' };
  if (j.fige) return { a: o.kong ? 'kong' : 'passer' };
  const c = compter(j.main), base = interet(c, j.expo, j.que, inv, n, simple);
  if (o.kong) { c[t] -= 3; const g = interet(c, [...j.expo, { k: 'ming', t }], j.que, inv, n, simple); c[t] += 3; if (g > base * 0.8) return { a: 'kong' }; }
  if (o.pong) { c[t] -= 2; const reste = []; for (let i = 0; i < 27; i++) if (c[i]) reste.push(i); const q = reste.filter(i => coul(i) === j.que), d = jeter(c, [...j.expo, { k: 'pong', t }], q.length ? q : reste); c[t] += 2; if (d.g > base * IA.pong) return { a: 'pong' }; }
  return { a: 'passer' };
}
