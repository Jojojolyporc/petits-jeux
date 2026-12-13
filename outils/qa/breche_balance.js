// Équilibrage Brèche v2 : taux de victoire par niveau et par points de progression (robot, armes > bonus).
// Utilisation : python3 outils/qa/breche_eval.py "$(cat outils/qa/breche_balance.js)"
(() => {
  const N = 30, out = {};
  const confs = [[0, 0], [0, 30], [1, 0], [1, 30], [1, 60], [2, 30], [2, 60], [2, 99]];
  for (const [lv, pts] of confs) {
    const rs = []; for (let s = 1; s <= N; s++) rs.push(__game.simulate({ seed: s, level: lv, pts, char: 'veilleur' }));
    const w = rs.filter(r => r.result === 'win'), l = rs.filter(r => r.result === 'lose');
    const med = (a) => a.length ? a.slice().sort((x, y) => x - y)[Math.floor(a.length / 2)] : null;
    out[`niv${lv + 1}_pts${pts}`] = { victoires: w.length + '/' + N, mortsAvant4min: l.filter(r => r.t < 240).length,
      dureeVictoire: med(w.map(r => r.t)), combatBoss: med(w.map(r => r.bossFight)), niveauA4min: med(rs.map(r => r.lvlAt240).filter(Boolean)),
      ultimes: rs.filter(r => r.ult).length, xpPerso: med(rs.map(r => r.metaXp)), pic: med(rs.map(r => r.peak)) };
  }
  const chars = {};
  for (const c of ['veilleur', 'tireuse', 'grenadier', 'bruleur', 'foudroyeuse', 'danseur']) {
    const rs = []; for (let s = 1; s <= N; s++) rs.push(__game.simulate({ seed: 100 + s, level: 0, pts: 0, char: c }));
    chars[c] = rs.filter(r => r.result === 'win').length + '/' + N;
  }
  out.personnages_niv1_pts0 = chars;
  return out;
})()
