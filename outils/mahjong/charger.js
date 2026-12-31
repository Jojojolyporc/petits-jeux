/* charge moteur + IA dans node */
const fs = require('fs'), path = require('path');
const src = ['moteur.js', 'ia.js'].map(f => fs.readFileSync(path.join(__dirname, f), 'utf8')).join('\n');
module.exports = new Function(src + ';return {CFG,FANS,IA,compter,coul,distance,distPaires,distPongs,complete,valeur,attentes,nouvellePartie,nouvelleManche,attendus,options,agir,verifier,decider,actifs,MEMO,autres,interet,invisibles};')();
