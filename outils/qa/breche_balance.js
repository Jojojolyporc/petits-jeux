// Équilibrage Brèche (v4) : taux de victoire par niveau, points de progression et plafond de caractéristique (robot, armes > bonus).
// Utilisation : python3 outils/qa/breche_eval.py "$(cat outils/qa/breche_balance.js)"
(() => {
  const N = 24, out = {};
  const confs = (window.__confs || [[0, 0, 5], [0, 40, 5], [1, 0, 5], [1, 40, 5], [1, 60, 10], [2, 40, 5], [2, 80, 10], [2, 99, 15], [3, 99, 15], [3, 99, 25]]);
  const all = ['lame', 'fusil', 'grenade', 'brasier', 'arc', 'orbite'];
  for (const [lv, pts, cap] of confs) {
    const rs = []; for (let s = 1; s <= N; s++) rs.push(__game.simulate({ seed: s, level: lv, pts, cap, char: 'veilleur', wpool: all }));
    const w = rs.filter(r => r.result === 'win'), l = rs.filter(r => r.result === 'lose');
    const med = (a) => a.length ? a.slice().sort((x, y) => x - y)[Math.floor(a.length / 2)] : null;
    const dmg = {}; for (const r of l) for (const k in r.dmgBy) dmg[k] = (dmg[k] || 0) + Math.round(r.dmgBy[k]);
    out[`niv${lv + 1}_pts${pts}_plafond${cap}`] = { victoires: w.length + '/' + N, mortsAvant4min: l.filter(r => r.t < 240).length,
      dureeVictoire: med(w.map(r => r.t)), combatBoss: med(w.map(r => r.bossFight)), niveauA4min: med(rs.map(r => r.lvlAt240).filter(Boolean)),
      pic: med(rs.map(r => r.peak)), degatsDefaites: dmg };
  }
  return out;
})()
