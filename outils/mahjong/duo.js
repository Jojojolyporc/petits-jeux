/* Partie à deux téléphones. L'hôte (place 0) tient la partie ; l'invité (place 2) ne reçoit que ce qu'il a le droit de voir. */
function vue(S, p) {
  const V = JSON.parse(JSON.stringify(S)), r = q => q == null ? q : (q - p + 4) % 4, tourner = l => [0, 1, 2, 3].map(i => l[(i + p) % 4]);
  V.graine = 0; V.mur = V.mur.map(() => -1); V.scores = tourner(V.scores); V.j = tourner(V.j); V.tour = r(V.tour); V.donneur = r(V.donneur); V.suivant = r(V.suivant);
  V.j.forEach((j, i) => { if (i && V.phase !== 'fin') { j.main = j.main.map(() => -1); j.recu = null; } if (i) { j.passe = 0; j.surs = []; } j.hu.forEach(h => { h.de = r(h.de); delete h.main; delete h.expo; }); j.expo.forEach(e => { if (e.de != null) e.de = r(e.de); }); });
  if (V.tour !== 0) V.pioche = null;
  V.choix = tourner(V.choix).map((x, i) => x == null ? null : i ? 'x' : x);
  if (V.der) V.der.p = r(V.der.p);
  if (V.rep) { const o = S.rep.opts[p], c = S.rep.choix[p]; V.rep = { t: S.rep.t, de: r(S.rep.de), vol: S.rep.vol, opts: o ? { 0: V.rep.opts[p] } : {}, choix: c == null ? {} : { 0: c } }; }
  V.kongs.forEach(k => { k.p = r(k.p); k.pays.forEach(x => x[0] = r(x[0])); }); V.flux.forEach(f => { f.de = r(f.de); f.a = r(f.a); });
  if (V.etats) V.etats = Object.fromEntries(Object.entries(V.etats).map(([q, e]) => [r(+q), e]));
  return V;
}
const vueEv = (ev, p) => ev.map(e => { const x = { ...e }; for (const k of ['p', 'de']) if (x[k] != null) x[k] = (x[k] - p + 4) % 4; delete x.v; return x; });
/* repère une décision : un coup joué sur un état dépassé est refusé */
const cleCoup = S => [S.manche, S.phase, S.tour, S.mur.length, S.der ? S.der.p + '.' + S.der.t : '', S.j.reduce((a, j) => a + j.def.length + j.expo.length * 40, 0)].join('/');
/* description WebRTC réduite à l'indispensable, pour tenir dans un petit QR code */
function coderLien(d) {
  const l = d.sdp.split(/\r?\n/), v = k => (l.find(x => x.startsWith('a=' + k + ':')) || '').slice(k.length + 3);
  const c = l.filter(x => x.startsWith('a=candidate:')).map(x => x.split(' ')).filter(x => x[2].toLowerCase() === 'udp' && x[7] === 'host').map(x => x[4] + '_' + x[5]).slice(0, 4);
  return [d.type[0], v('ice-ufrag'), v('ice-pwd'), btoa(String.fromCharCode(...v('fingerprint').split(' ')[1].split(':').map(h => parseInt(h, 16)))), c.join(',')].join('~');
}
function decoderLien(s) {
  const [t, u, p, f, c] = s.split('~'), fp = [...atob(f)].map(x => x.charCodeAt(0).toString(16).padStart(2, '0').toUpperCase()).join(':');
  return { type: t === 'o' ? 'offer' : 'answer', sdp: ['v=0', 'o=- 4611731400430051336 2 IN IP4 127.0.0.1', 's=-', 't=0 0', 'a=group:BUNDLE 0', 'm=application 9 UDP/DTLS/SCTP webrtc-datachannel', 'c=IN IP4 0.0.0.0',
    ...c.split(',').filter(Boolean).map((x, i) => { const k = x.lastIndexOf('_'); return `a=candidate:${i + 1} 1 udp ${2122260223 - i * 256} ${x.slice(0, k)} ${x.slice(k + 1)} typ host generation 0`; }),
    'a=ice-ufrag:' + u, 'a=ice-pwd:' + p, 'a=fingerprint:sha-256 ' + fp, 'a=setup:' + (t === 'o' ? 'actpass' : 'active'), 'a=mid:0', 'a=sctp-port:5000', 'a=max-message-size:262144', ''].join('\r\n') };
}
/* texte lu dans un QR code ou collé : rend le code s'il est du type attendu ('o' invitation, 'a' réponse) */
function lireLien(txt, type) { let s = String(txt).trim(); const i = s.indexOf('#j='); if (i >= 0) { try { s = decodeURIComponent(s.slice(i + 3)); } catch (e) { return null; } } const m = /^([oa])~[A-Za-z0-9+/]+~[A-Za-z0-9+/]+~[A-Za-z0-9+/]{43}=~[^~]+$/.exec(s); return m && m[1] === type ? s : null; }
