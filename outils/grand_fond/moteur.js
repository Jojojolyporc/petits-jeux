/* Grand Fond — moteur (sans affichage). agir(etat, action) renvoie la liste des événements à animer. */
const CFG = {
  plongees: 3,
  air: { 2: 18, 3: 21, 4: 24, 5: 26, 6: 28 },
  de: [1, 1, 2, 2, 3, 3],
  ballot: 3,
  zones: [
    { nom: 'Récif', butin: 'Perle', valeurs: [1, 1, 1, 2, 2, 2, 3, 3] },
    { nom: 'Épave', butin: 'Amphore', valeurs: [4, 4, 5, 5, 5, 6, 6, 7] },
    { nom: 'Grotte', butin: 'Cristal', valeurs: [7, 8, 8, 9, 9, 10, 10] },
    { nom: 'Abysses', butin: 'Idole', valeurs: [11, 12, 12, 13, 14, 15, 16] }
  ]
};
const TEMPERAMENTS = {
  prudent:    { nom: 'Prudent',     marge: 0.85, cible: 3, zmin: 1, boost: 0.6, nuire: 0 },
  equilibre:  { nom: 'Calculateur', marge: 0.70, cible: 3, zmin: 1, boost: 0.7, nuire: 0 },
  gourmand:   { nom: 'Gourmand',    marge: 0.62, cible: 5, zmin: 0, boost: 0.7, nuire: 0 },
  cassecou:   { nom: 'Casse-cou',   marge: 0.76, cible: 2, zmin: 2, boost: 0.6, nuire: 0 },
  saboteur:   { nom: 'Saboteur',    marge: 0.72, cible: 3, zmin: 1, boost: 0.6, nuire: 1 }
};

function hasard(s) { // mulberry32, graine conservée dans l'état
  s.graine = (s.graine + 0x6D2B79F5) | 0;
  let t = s.graine;
  t = Math.imul(t ^ (t >>> 15), t | 1);
  t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
}
function melanger(s, a) {
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(hasard(s) * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
}
function nouvellePartie(joueurs, graine) {
  const s = { v: 1, graine: graine | 0, plongee: 0, chemin: [], joueurs: [], tour: 0, premier: 0, phase: 'bilan', air: 0, airMax: 0, des: [], dernier: false, bilan: null };
  CFG.zones.forEach((z, i) => melanger(s, z.valeurs.slice()).forEach(v => s.chemin.push({ z: i, v })));
  const t = melanger(s, Object.keys(TEMPERAMENTS)); let k = 0;
  s.joueurs = joueurs.map(j => ({ nom: j.nom, coul: j.coul, ia: j.ia ? (typeof j.ia === 'string' ? j.ia : t[k++ % t.length]) : null, pos: -1, dir: 1, charge: [], rentre: false, butin: [], score: 0 }));
  s.premier = Math.floor(hasard(s) * s.joueurs.length);
  ouvrirPlongee(s);
  return s;
}
function ouvrirPlongee(s) {
  s.plongee++; s.airMax = s.air = CFG.air[s.joueurs.length]; s.dernier = false; s.bilan = null; s.retours = [];
  s.joueurs.forEach(j => { j.pos = -1; j.dir = 1; j.charge = []; j.rentre = false; });
  s.tour = s.premier; s.phase = 'debut';
}
const courant = s => s.joueurs[s.tour];
const occupe = (s, c) => s.joueurs.some((j, i) => i !== s.tour && !j.rentre && j.pos === c);
// demi-tour : il faut porter un trésor, ou être bloqué au bout du parcours
function peutRemonter(s) {
  const j = courant(s);
  if (j.dir !== 1 || j.pos < 0) return false;
  if (j.charge.length) return true;
  for (let q = j.pos + 1; q < s.chemin.length; q++) if (!occupe(s, q)) return false;
  return true;
}
const elements = o => o.b ? o.b : [o];
const valeur = o => elements(o).reduce((a, e) => a + e.v, 0);

function trajet(s, n) { // cases traversées pour n crans, -1 = sous-marin
  const j = courant(s), pas = []; let p = j.pos;
  for (let k = Math.max(0, n - j.charge.length); k > 0; k--) {
    let q = p + j.dir;
    while (q >= 0 && q < s.chemin.length && occupe(s, q)) q += j.dir;
    if (q >= s.chemin.length) break;
    if (q < 0) { pas.push(-1); break; }
    pas.push(q); p = q;
  }
  return pas;
}
function optionsDes(s) { // une option par paire de dés de total différent
  const vus = {}, out = [];
  [[0, 1], [0, 2], [1, 2]].forEach(p => {
    const n = s.des[p[0]] + s.des[p[1]];
    if (!vus[n]) { vus[n] = 1; const t = trajet(s, n); out.push({ paire: p, n, trajet: t, arrivee: t.length ? t[t.length - 1] : courant(s).pos }); }
  });
  return out.sort((a, b) => b.n - a.n);
}
function agir(s, a) {
  const ev = [], j = courant(s);
  if (s.phase === 'debut') {
    const perte = Math.min(s.air, j.charge.length);
    s.air -= perte;
    if (s.air <= 0) s.dernier = true;
    ev.push({ t: 'debut', j: s.tour, perte });
    s.phase = 'lancer';
  } else if (s.phase === 'lancer') {
    if (a.demi && peutRemonter(s)) { j.dir = -1; ev.push({ t: 'demi', j: s.tour }); }
    const boost = !!a.boost && s.air > 0;
    if (boost) { s.air--; if (s.air <= 0) s.dernier = true; }
    s.des = [0, 0, 0].map(() => CFG.de[Math.floor(hasard(s) * CFG.de.length)]);
    ev.push({ t: 'des', j: s.tour, des: s.des.slice(), boost });
    if (boost) bouger(s, s.des[0] + s.des[1] + s.des[2], ev);
    else {
      const o = optionsDes(s);
      if (o.every(x => x.arrivee === o[0].arrivee)) bouger(s, o[0].n, ev); else s.phase = 'des';
    }
  } else if (s.phase === 'des') {
    const o = optionsDes(s).find(x => x.n === a.n) || optionsDes(s)[0];
    bouger(s, o.n, ev);
  } else if (s.phase === 'case') {
    const c = s.chemin[j.pos];
    if (a.prendre && c) { j.charge.push(c); s.chemin[j.pos] = null; ev.push({ t: 'prendre', j: s.tour, c: j.pos, o: c }); }
    else if (a.poser >= 0 && !c && j.charge[a.poser]) { const o = j.charge.splice(a.poser, 1)[0]; s.chemin[j.pos] = o; ev.push({ t: 'poser', j: s.tour, c: j.pos, o }); }
    finTour(s, ev);
  } else if (s.phase === 'bilan') {
    ouvrirPlongee(s); ev.push({ t: 'plongee' });
  }
  return ev;
}
function bouger(s, n, ev) {
  const j = courant(s), t = trajet(s, n), de = j.pos;
  if (t.length) j.pos = t[t.length - 1];
  ev.push({ t: 'bouger', j: s.tour, de, trajet: t, n });
  if (t.length && j.pos === -1) { j.rentre = true; s.retours.push(s.tour); ev.push({ t: 'rentre', j: s.tour }); return finTour(s, ev); }
  if (j.pos >= 0 && (s.chemin[j.pos] || j.charge.length)) s.phase = 'case'; else finTour(s, ev);
}
function finTour(s, ev) {
  if (s.dernier || s.joueurs.every(j => j.rentre)) return finPlongee(s, ev);
  do s.tour = (s.tour + 1) % s.joueurs.length; while (s.joueurs[s.tour].rentre);
  s.phase = 'debut';
}
function finPlongee(s, ev) {
  const perdus = s.joueurs.map((j, i) => i).filter(i => !s.joueurs[i].rentre).sort((a, b) => s.joueurs[b].pos - s.joueurs[a].pos);
  const bilan = s.joueurs.map(j => ({ rentre: j.rentre, objets: j.charge.flatMap(elements), gain: j.rentre ? j.charge.reduce((a, o) => a + valeur(o), 0) : 0 }));
  s.joueurs.forEach((j, i) => { if (j.rentre) { j.butin.push(...bilan[i].objets); j.score += bilan[i].gain; } });
  const coules = perdus.flatMap(i => bilan[i].objets);
  s.chemin = s.chemin.filter(Boolean);
  for (let i = 0; i < coules.length; i += CFG.ballot) { const b = coules.slice(i, i + CFG.ballot); s.chemin.push(b.length > 1 ? { b } : b[0]); }
  s.joueurs.forEach(j => { j.charge = []; });
  s.premier = perdus.length ? perdus[0] : s.retours[s.retours.length - 1];
  s.bilan = { joueurs: bilan, asphyxie: s.dernier, coules: coules.length };
  s.phase = s.plongee >= CFG.plongees ? 'fin' : 'bilan';
  ev.push({ t: 'finPlongee' });
}
function classement(s) { // égalité : le plus beau trésor départage, sinon victoire partagée
  const top = j => Math.max(0, ...j.butin.map(o => o.v));
  const r = s.joueurs.map((j, i) => ({ i, score: j.score, top: top(j) })).sort((a, b) => b.score - a.score || b.top - a.top);
  r.forEach((x, k) => { x.rang = k && r[k - 1].score === x.score && r[k - 1].top === x.top ? r[k - 1].rang : k + 1; });
  return r;
}

/* ---- IA ---- */
const zoneDe = o => o.b ? 3 : o.z;
const moyenne = o => elements(o).reduce((a, e) => { const v = CFG.zones[e.z].valeurs; return a + v.reduce((x, y) => x + y, 0) / v.length; }, 0);
function besoinAir(s, pos, L, boost) { // air estimé pour ramener L objets depuis pos
  if (pos < 0) return 0;
  const vit = Math.max(0.35, (boost ? 6 : 4.67) - L), T = Math.ceil((pos + 1) / vit);
  let air = T * (L + (boost ? 1 : 0));
  s.joueurs.forEach((o, i) => {
    if (i === s.tour || o.rentre) return;
    const c = o.charge.length;
    if (o.dir === -1) air += c * Math.min(T, Math.ceil((o.pos + 1) / Math.max(0.5, 4.67 - c)));
    else air += T * (c + 0.35 * Math.min(T, 4) / 2);
  });
  return air;
}
const besoin = (s, pos, L) => Math.min(besoinAir(s, pos, L, false), besoinAir(s, pos, L, true));
function decider(s) {
  const j = courant(s), t = TEMPERAMENTS[j.ia] || TEMPERAMENTS.equilibre, L = j.charge.length, fin = s.chemin.length - 1;
  const mene = Math.max(...s.joueurs.map(x => x.score));
  const marge = t.marge * (s.plongee === CFG.plongees && j.score < mene ? 0.92 : 1);
  if (s.phase === 'debut' || s.phase === 'bilan') return {};
  if (s.phase === 'lancer') {
    const demi = peutRemonter(s) && (L === 0 || L >= t.cible || j.pos >= fin - 1 || besoin(s, Math.min(fin, j.pos + 4), L + 1) * marge > s.air);
    const remonte = demi || j.dir === -1;
    let boost = false;
    if (s.air > 0) {
      if (remonte) {
        const n = besoinAir(s, j.pos, L, false), b = besoinAir(s, j.pos, L, true);
        boost = L > 0 && b < n && n > s.air * 0.55 * t.boost;
        if (t.nuire && !boost && j.pos < 9 && besoin(s, j.pos, L) < s.air * 0.6) boost = s.joueurs.some((o, i) => i !== s.tour && !o.rentre && o.charge.length && o.pos > j.pos + 5);
      } else if (L === 0 && t.zmin === 2 && j.pos < 12) boost = true;
    }
    return { demi, boost };
  }
  if (s.phase === 'des') {
    let best = null;
    optionsDes(s).forEach(o => {
      const c = o.arrivee >= 0 ? s.chemin[o.arrivee] : null; let q;
      if (j.dir === 1) {
        q = o.trajet.length * 0.6;
        if (c && zoneDe(c) >= t.zmin && besoin(s, o.arrivee, L + 1) * marge <= s.air) q += moyenne(c) * 0.6;
      } else {
        q = o.arrivee < 0 ? 100 : o.trajet.length * 2;
        if (c && besoin(s, o.arrivee, L + 1) * marge * 1.1 <= s.air) q += moyenne(c) * 0.7;
      }
      if (!best || q > best.q) best = { q, n: o.n };
    });
    return { n: best.n };
  }
  if (s.phase === 'case') {
    const c = s.chemin[j.pos];
    if (s.dernier) return {};
    if (c) {
      const ok = besoin(s, j.pos, L + 1) * marge * (j.dir === -1 ? 1.1 : 1) <= s.air;
      const vaut = zoneDe(c) >= t.zmin || (j.dir === -1 && j.pos < 6 && L < 2);
      const tard = L === 0 && j.dir === 1 && (j.pos >= fin - 2 || besoin(s, Math.min(fin, j.pos + 4), 1) * marge > s.air);
      return { prendre: tard || (ok && vaut && L < 6) };
    }
    if (L > 1 && besoin(s, j.pos, L) > s.air * 1.1) {
      let k = 0; j.charge.forEach((o, i) => { if (moyenne(o) < moyenne(j.charge[k])) k = i; });
      return { poser: k };
    }
    return {};
  }
  return {};
}
if (typeof module !== 'undefined') module.exports = { CFG, TEMPERAMENTS, nouvellePartie, agir, decider, classement, optionsDes, courant, peutRemonter };
