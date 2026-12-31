/* Conseils des manches guidées. Chaque phrase est tirée d'un calcul sur la main, rien n'est deviné. */
const ZQ = ['万', '条', '筒'], FQ = ['caractères', 'bambous', 'cercles'];
const nomT = t => `${t % 9 + 1} de ${FQ[coul(t)]}`;
const listeT = ts => [0, 1, 2].map(s => ts.filter(t => coul(t) === s)).filter(l => l.length).map(l => { const n = l.map(t => t % 9 + 1); return (n.length > 1 ? n.slice(0, -1).join(', ') + ' et ' + n[n.length - 1] : n[0]) + ' de ' + FQ[coul(l[0])]; }).join(', ');
/* distance à la main prête et nombre de tuiles cachées qui en rapprochent */
function mesurer(c, expo, que, inv) {
  const cs = autres(que), b = 4 - expo.length, f = x => Math.min(distance(x, b, cs), expo.length ? 99 : distPaires(x, cs)), d = f(c); let u = 0;
  for (const s of cs) for (let t = s * 9; t < s * 9 + 9; t++) if (inv[t] && c[t] < 4) { c[t]++; if (f(c) < d) u += inv[t]; c[t]--; }
  return { d, u };
}
function meilleure(c, expo, que, inv, choix) { let b = null; for (const t of choix) { c[t]--; const m = mesurer(c, expo, que, inv); c[t]++; if (!b || m.d < b.d || (m.d === b.d && m.u > b.u)) b = { t, d: m.d, u: m.u }; } return b; }
const seul = (c, t) => c[t] === 1 && ![-2, -1, 1, 2].some(k => { const x = t + k; return x >= 0 && x < 27 && coul(x) === coul(t) && c[x]; });
/* conseil pour le joueur 0 : { a: action, txt } */
function conseil(S) {
  const j = S.j[0], c = compter(j.main);
  if (S.phase === 'echange') { const a = decider(S, 0); return { a, txt: `Donne ces trois ${FQ[coul(a.t[0])]} : ce sont celles qui se combinent le moins.` }; }
  if (S.phase === 'que') { const n = [0, 1, 2].map(s => j.main.filter(t => coul(t) === s).length), m = Math.min(...n), d = decider(S, 0).que, q = n[d] === m ? d : n.indexOf(m); return { a: { que: q }, txt: n[q] ? `Abandonne les ${FQ[q]} : c’est la couleur où tu as le moins à jeter (${n[q]}).` : `Abandonne les ${FQ[q]} : tu n’en as aucun, rien à jeter.` }; }
  const inv = invisibles(S, 0);
  if (S.phase === 'tour') {
    const o = options(S, 0); if (o.hu) return { a: { a: 'hu' }, txt: 'Ta main est complète : annonce hu.' };
    const b = meilleure(c, j.expo, j.que, inv, o.def);
    for (const k of o.kongs) {
      const e = k.k === 'an' ? [...j.expo, { k: 'an', t: k.t }] : j.expo.map(x => x.t === k.t ? { k: 'bu', t: k.t } : x), nb = k.k === 'an' ? 4 : 1; c[k.t] -= nb; const m = mesurer(c, e, j.que, inv); c[k.t] += nb;
      const n = (actifs(S).length - 1) * (k.k === 'an' ? CFG.kong.an : S.pioche === k.t ? CFG.kong.bu : 0);
      if (m.d <= b.d) return { a: { a: 'kong', t: k.t }, txt: `Annonce kong : ${n ? `il rapporte ${n} points et ` : ''}tu pioches une tuile de plus.`, b };
    }
    const t = b.t, a = { a: 'jeter', t }; let txt;
    if (coul(t) === j.que) txt = `Jette le ${nomT(t)} : ta couleur abandonnée part en premier.`;
    else if (b.d === 0) { const m = j.main.slice(); oter(m, t); const w = attentes(m, j.expo, j.que).map(x => x.t); txt = w.length ? `Jette le ${nomT(t)} : ta main est alors prête. Tu attends : ${listeT(w)}.` : `Jette le ${nomT(t)}.`; }
    else if (seul(c, t)) txt = `Jette le ${nomT(t)} : il est seul, sans jumeau ni voisin proche.`;
    else txt = `Jette le ${nomT(t)} : aucune autre défausse ne garde plus de chances d’avancer (${b.u} tuiles utiles encore cachées).`;
    return { a, txt, b };
  }
  const o = S.rep.opts[0], t = S.rep.t; if (o.hu) return { a: { a: 'hu' }, txt: 'Cette tuile complète ta main : annonce hu.' };
  const m0 = mesurer(c, j.expo, j.que, inv);
  if (o.kong) { c[t] -= 3; const m = mesurer(c, [...j.expo, { k: 'ming', t }], j.que, inv); c[t] += 3; if (m.d <= m0.d) return { a: { a: 'kong' }, txt: `Annonce kong : il rapporte ${CFG.kong.ming} points et tu pioches une tuile de plus.` }; }
  if (o.pong) {
    c[t] -= 2; const r = []; for (let i = 0; i < 27; i++) if (c[i]) r.push(i); const q = r.filter(i => coul(i) === j.que), m = meilleure(c, [...j.expo, { k: 'pong', t }], j.que, inv, q.length ? q : r); c[t] += 2;
    if (m.d < m0.d) return { a: { a: 'pong' }, txt: 'Annonce pong : ' + (m.d ? 'il te rapproche d’une main prête.' : q.length > 1 || (q.length && c[q[0]] > 1) ? 'il fait avancer ta main.' : 'ta main peut alors être prête.') };
  }
  return { a: { a: 'passer' }, txt: 'Passe : prendre cette tuile ne te rapproche pas d’une main prête.' };
}
/* après une défausse nettement moins bonne : ce qu'elle a coûté, sinon null */
function remarque(S, t) {
  const j = S.j[0], o = options(S, 0), c = compter(j.main), inv = invisibles(S, 0), b = meilleure(c, j.expo, j.que, inv, o.def), a = meilleure(c, j.expo, j.que, inv, [t]);
  return a.d > b.d ? `Le ${nomT(t)} te servait : il te rapprochait d’une main prête. Mieux valait jeter le ${nomT(b.t)}.` : null;
}
