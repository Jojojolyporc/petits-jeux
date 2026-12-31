/* Leçons du tutoriel. Notation : 123w caractères, 123t bambous, 123b cercles.
   Étape : dis (texte), rang (rangées de groupes), leg (légendes), main (tuiles à toucher), choisir n | jeter | opts + juste ; ok(tuiles) ; bon ; non ; puis {rang, main} après réussite. */
const lireT = s => { const r = []; for (const [, d, c] of s.matchAll(/(\d+)([wtb])/g)) for (const x of d) r.push('wtb'.indexOf(c) * 9 + +x - 1); return r; };
const memes = (a, s) => a.slice().sort((x, y) => x - y).join() === lireT(s).sort((x, y) => x - y).join();
const PASSER = ['过', 'Passer', 'non'];
const LECONS = [
  { titre: 'Les tuiles', pas: [
    { dis: 'Trois couleurs, numérotées de 1 à 9. Chaque tuile existe en quatre exemplaires : 108 tuiles en tout.', rang: [['123456789w'], ['123456789t'], ['123456789b']], leg: ['Caractères 万', 'Bambous 条', 'Cercles 筒'] },
    { dis: 'Touche les trois bambous. Attention : le 1 de bambous est un oiseau.', main: '5w1t3b8w4t9b2w7t6b', choisir: 3, ok: a => memes(a, '147t'), bon: 'Oui, les trois bambous.', non: 'Les bambous sont les bâtonnets verts, et l’oiseau.' },
    { dis: 'Sur les caractères, le chiffre est écrit en chinois, au-dessus de 萬.', rang: [['123456789w']], chiffres: true },
    { dis: 'Trouve le 4 de caractères.', main: '7w1w4w9w6w', choisir: 1, ok: a => memes(a, '4w'), bon: 'Oui : 四, le 4.', non: 'Cherche le caractère qui ressemble à une fenêtre à rideaux.' },
    { dis: 'Trouve le 7 de caractères.', main: '9w6w8w7w5w', choisir: 1, ok: a => memes(a, '7w'), bon: 'Oui : 七, le 7.', non: 'Cherche une croix dont le pied tourne à droite.' },
    { dis: 'Et le 9 de caractères. Pendant le jeu, un petit chiffre peut s’afficher sur tes tuiles : il se règle dans le menu.', main: '8w6w9w7w4w', choisir: 1, ok: a => memes(a, '9w'), bon: 'Oui : 九, le 9.', non: 'Essaie encore : 八 est le 8, 六 le 6, 七 le 7, 四 le 4.' }] },
  { titre: 'Les combinaisons', pas: [
    { dis: 'Une suite : trois tuiles qui se suivent, dans la même couleur.', rang: [['345b', '123w', '789t']] },
    { dis: 'Touche trois tuiles qui forment une suite.', main: '2w9b3t3w6b4w8t', choisir: 3, ok: a => memes(a, '234w'), bon: '2, 3 et 4 de caractères : une suite.', non: 'Trois numéros qui se suivent, et une seule couleur.' },
    { dis: 'Trois tuiles identiques forment aussi une combinaison. Touche-les.', main: '5t5b7t5t5w5t6b', choisir: 3, ok: a => memes(a, '555t'), bon: 'Trois 5 de bambous.', non: 'Même numéro et même couleur, trois fois.' },
    { dis: 'Il faut aussi une paire : deux tuiles identiques. Touche-la.', main: '8b7b8t9b7b8w', choisir: 2, ok: a => memes(a, '77b'), bon: 'La paire de 7 de cercles.', non: 'Deux fois exactement la même tuile.' }] },
  { titre: 'La main complète', pas: [
    { dis: 'Pour gagner : quatre combinaisons et une paire, soit 14 tuiles. On annonce alors hu 胡.', rang: [['123w', '456w', '777t', '234t', '99t']] },
    { dis: 'Il manque une tuile à cette main. Laquelle la complète ?', rang: [['123w', '678w', '222t', '99t', '45t']], main: '1w6t9w8t', choisir: 1, ok: a => memes(a, '6t'), bon: '4, 5 et 6 : la quatrième combinaison est faite.', non: 'Regarde le groupe inachevé : 4 et 5 de bambous.', id: 'manque' },
    { dis: 'Souvent, plusieurs tuiles conviennent. Touche les deux qui complètent la même main.', rang: [['123w', '678w', '222t', '99t', '45t']], main: '4t3t7t6t', choisir: 2, ok: a => memes(a, '36t'), bon: '3-4-5 ou 4-5-6 : les deux marchent.', non: '4 et 5 se prolongent d’un côté ou de l’autre.', id: 'manque2' },
    { dis: 'Une exception : sept paires gagnent aussi. Quelle tuile manque ici ?', rang: [['11t', '33t', '55w', '66w', '88w', '99w', '4t']], main: '5t4t3t4w', choisir: 1, ok: a => memes(a, '4t'), bon: 'Septième paire : la main est complète.', non: 'Une seule tuile est encore sans jumelle.', id: 'paires' }] },
  { titre: 'Piocher et jeter', pas: [
    { dis: 'Tu as 13 tuiles. À ton tour, tu en pioches une et tu en jettes une : tu améliores ta main petit à petit.', rang: [['123w', '456w', '88w', '345t', '78t']] },
    { dis: 'Tu viens de piocher. Une tuile ne sert à rien : jette-la. Un tap la lève, un second la jette.', main: '123w456w88w1t345t78t', jeter: true, ok: a => memes(a, '1t'), bon: 'Oui. Il ne manque plus qu’une tuile : ta main est prête (听).', non: 'Celle-ci sert à une combinaison ou à la paire. Cherche la tuile isolée.', id: 'inutile' },
    { dis: 'Ta main est prête. Touche les deux tuiles qui te feraient gagner.', rang: [['123w', '456w', '88w', '345t', '78t']], main: '5t6t2t9t', choisir: 2, ok: a => memes(a, '69t'), bon: '6-7-8 ou 7-8-9. Tu attends le 6 et le 9 de bambous.', non: 'Le groupe inachevé est 7 et 8 de bambous.', id: 'attend' }] },
  { titre: 'La couleur abandonnée', pas: [
    { dis: 'Au Sichuan, on gagne avec deux couleurs au plus. Avant de jouer, chacun annonce celle qu’il abandonne : c’est 定缺.', rang: [['123w', '456w', '777w', '234t', '99t']] },
    { dis: 'Voici ta main. Quelle couleur abandonnes-tu ?', rang: [['2345668w', '49t', '3457b']], opts: [['万', 'Caractères'], ['条', 'Bambous'], ['筒', 'Cercles']], juste: 1, bon: 'Deux tuiles à jeter seulement : c’est le moins coûteux.', non: 'C’est permis, mais tu aurais plus de tuiles à jeter. Choisis la couleur où tu en as le moins.', id: 'defaut' },
    { dis: 'Tant qu’il t’en reste, tu dois jeter ces tuiles avant toutes les autres. Jette un bambou.', main: '2345668w49t3457b9b', jeter: true, ok: a => a.length === 1 && coul(a[0]) === 1, bon: 'Il en reste un : il partira au tour suivant.', non: 'Pas encore : les bambous d’abord.' }] },
  { titre: 'Pong et kong', pas: [
    { dis: 'Si un autre jette une tuile dont tu as déjà la paire, tu peux la prendre : pong 碰. Le groupe est posé devant toi, puis tu jettes une tuile.', rang: [['88b', '8b', '=', '888b']] },
    { dis: 'Wang jette le 8 de cercles. Que fais-tu ?', jette: '8b', main: '123w45w88b99b2345t', opts: [['碰', 'Pong'], PASSER], juste: 0, bon: 'Pong : une combinaison de plus, sans attendre ton tour. À toi de jeter.', non: 'C’est permis, mais prends-la ici : elle te donne une combinaison.', puis: { main: '123w45w99b2345t', rang: [['888b']] }, id: 'pong' },
    { dis: 'On ne prend jamais la tuile d’un autre pour faire une suite. Wang jette le 6 de caractères et tu as 4 et 5. Peux-tu la prendre ?', jette: '6w', rang: [['45w']], opts: ['Oui', 'Seulement pour un hu', 'Jamais'], juste: 1, bon: 'Oui, si elle complète toute ta main. Sinon, il faut la piocher toi-même.', non: 'Presque : il y a un seul cas où c’est permis, quand elle termine ta main.' },
    { dis: 'Quatre identiques : kong 杠. Tu es payé tout de suite, et tu pioches une tuile de plus.', rang: [['5555t']], liste: ['Un autre jette la quatrième : il te paie 2 points.', 'Tu as pioché les quatre : chaque adversaire paie 2 points.', 'Tu pioches la quatrième d’un pong déjà posé : chaque adversaire paie 1 point.'] },
    { dis: 'Tu pioches le quatrième 5 de bambous, les trois autres sont dans ta main. Trois adversaires jouent encore. Combien gagnes-tu ?', rang: [['555t', '5t']], opts: ['2 points', '3 points', '6 points'], juste: 2, bon: '3 adversaires × 2 points = 6.', non: 'Tu as pioché les quatre : chaque adversaire paie 2 points.', id: 'kong' }] },
  { titre: 'Gagner : hu', pas: [
    { dis: 'Zhao jette le 6 de bambous. Que fais-tu ?', jette: '6t', main: '123w678w222t99t45t', opts: [['胡', 'Hu', 'hu'], PASSER], juste: 0, bon: 'Hu. Ta main est complète.', non: 'Regarde : 4, 5 et 6 de bambous. Ta main est complète.', id: 'hu' },
    { dis: 'Qui paie ?', liste: ['Un autre a jeté la tuile : lui seul te paie.', 'Tu l’as piochée : chaque adversaire encore en jeu paie, avec 1 point de plus.'] },
    { dis: 'Ta main vaut 1 point. Tu la complètes sur ta pioche, contre trois adversaires. Combien reçois-tu ?', opts: ['1 point', '3 points', '6 points'], juste: 2, bon: '(1 + 1) × 3 = 6. La même main sur une tuile jetée rapporte 1.', non: 'Chacun des trois paie 1 point, plus 1 parce que tu l’as piochée.', id: 'pioche' },
    { dis: 'Tu peux refuser un hu en espérant mieux. Mais jusqu’à ta prochaine pioche, seul un hu de valeur supérieure te sera permis.' }] },
  { titre: 'Les points', pas: [
    { dis: 'Une main simple vaut 1 point. Chaque fan la double : 1, 2, 4, puis 8 points au plus.', liste: ['Tout en pongs 对对胡 : 1 fan.', 'Quatre tuiles identiques, posées ou non 根 : 1 fan.', 'Une seule couleur 清一色 : 2 fan.', 'Sept paires 七对 : 2 fan.'] },
    { dis: 'Quelle main vaut le plus ?', rang: [['123w', '456w', '789w', '234t', '55t'], ['111w', '444w', '777t', '999t', '55t']], leg: ['A', 'B'], opts: ['Main A', 'Main B'], juste: 1, bon: 'B est toute en pongs : 1 fan, donc 2 points. A vaut 1 point.', non: 'Regarde les groupes de trois identiques.', id: 'plus' },
    { dis: 'Combien vaut cette main ?', rang: [['123w', '345w', '678w', '999w', '22w']], opts: ['2 points', '4 points', '8 points'], juste: 1, bon: 'Une seule couleur : 2 fan, donc 4 points.', non: 'Une seule couleur vaut 2 fan. On double deux fois.', id: 'v4' },
    { dis: 'Et celle-ci ?', rang: [['111w', '333w', '666w', '888w', '55w']], opts: ['2 points', '4 points', '8 points'], juste: 2, bon: 'Une seule couleur, 2 fan, et tout en pongs, 1 fan : 8 points.', non: 'Les fan s’ajoutent : une seule couleur, et tout en pongs.', id: 'v8' },
    { dis: 'Il existe d’autres fan, plus rares, comme gagner juste après un kong. La liste complète est dans les Règles.' }] },
  { titre: 'Après le premier hu', pas: [
    { dis: 'La manche ne s’arrête pas au premier hu. Il y a deux variantes.', liste: ['血战到底 : le gagnant sort, les autres continuent jusqu’au troisième gagnant.', '血流成河 : personne ne sort. Ta main se fige après ton premier hu, et tu peux gagner encore.'] },
    { dis: 'S’il n’y a plus de tuiles à piocher, on compare les mains de ceux qui n’ont pas gagné.', liste: ['Une main pas prête paie à chaque main prête son meilleur hu possible, et rend les points de ses kongs.', 'Une main qui a encore trois couleurs paie 16 points à chacun des autres.'] },
    { dis: 'Il reste six tuiles à piocher et tu n’as pas gagné. Quelle est la priorité ?', opts: ['Avoir une main prête, même petite', 'Viser la main la plus chère'], juste: 0, bon: 'Prête, tu ne paies rien à la fin, et tu peux être payé.', non: 'Si le mur se vide avant, une main pas prête paie toutes les mains prêtes.' }] },
  { titre: 'L’échange de départ', pas: [
    { dis: 'En option, avant de choisir la couleur abandonnée, chacun donne trois tuiles d’une même couleur à un autre joueur : 换三张. Le sens est tiré au hasard.' },
    { dis: 'Donne trois tuiles de ta couleur la plus faible.', main: '234668w3457b159t', choisir: 3, ok: a => memes(a, '159t'), bon: 'Ces trois bambous ne se combinaient pas. Tu n’en as plus un seul : la couleur à abandonner est toute trouvée.', non: 'Trois tuiles d’une seule couleur, celle qui se combine le moins.' },
    { dis: 'Tu connais les règles. Place aux manches guidées : de vraies manches, avec de moins en moins d’aide.' }] },
];
const GUIDES = [
  { titre: 'Conseil à chaque coup', dis: 'Avant chaque décision, le conseil et sa raison s’affichent, et la tuile ou le bouton conseillé est signalé. Tu restes libre de jouer autre chose.', echange: false },
  { titre: 'Conseil sur demande', dis: 'Un bouton Conseil apparaît à ton tour. Si ta défausse t’éloigne nettement d’une main prête, une remarque te le dit après coup. L’échange de trois tuiles s’ajoute.', echange: true },
  { titre: 'Seulement tes attentes', dis: 'Plus de conseil. Quand ta main est prête, le jeu affiche seulement les tuiles que tu attends.', echange: true },
  { titre: 'Sans aide', dis: 'Une manche normale, sans aucune aide.', echange: true },
];
