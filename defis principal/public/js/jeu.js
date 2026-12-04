import { PIECES, NB_PIECES } from './articles.js';

/* ============================================================
   Jeu en vue de dessus (style Stardew Valley).
   41 salles (2006 -> 2046) reliées par des couloirs.
   Chaque salle a 3 pancartes accrochées au mur du haut.
   Flèches / ZQSD pour bouger, E pour lire une pancarte.
   ============================================================ */

const canvas = document.getElementById('jeu');
const ctx = canvas.getContext('2d');
const mini = document.getElementById('mini');
const mctx = mini.getContext('2d');

// --- Réglages ---------------------------------------------------
const T = 32;            // taille d'une case
const VUE_H = 352;       // hauteur visible (11 cases)
const VITESSE = 110;     // px / seconde
const PORTEE = 56;       // distance max pour lire une pancarte
const COLS = 7, CW = 20, CH = 14; // grille de salles : 7 colonnes, cellule 20x14 cases
const ROWS = Math.ceil(NB_PIECES / COLS);
const MW = COLS * CW + 2, MH = ROWS * CH + 2;

// types de cases
const VIDE = 0, SOL = 1, MUR_HAUT = 2, MUR_BAS = 3, MUR_BORD = 4, COULOIR = 5, OBST = 6;
const SOLIDES = new Set([VIDE, MUR_HAUT, MUR_BAS, MUR_BORD, OBST]);

const carte = new Uint8Array(MW * MH);
const styleMap = new Uint8Array(MW * MH);
const salleMap = new Int16Array(MW * MH); // index de salle + 1 (0 = aucune)
const decors = new Map();                 // "x,y" -> 'tonneau' | 'plante'
const idx = (x, y) => y * MW + x;

// --- Palettes (une par style de salle) --------------------------
const PALETTES = [
  { sol: ['#c98f55', '#bf854c'], joint: '#a8703c', mur: '#e2c48f', mur2: '#c9a56d', plinthe: '#8a5a2c', tapis: '#a33b3b', bord: '#7d2a2a' },
  { sol: ['#a3b0ba', '#97a4ae'], joint: '#7f8c96', mur: '#cfdbe2', mur2: '#b3c3cd', plinthe: '#5d6c77', tapis: '#3b6aa3', bord: '#2a4f7d' },
  { sol: ['#b9c97c', '#adbf6f'], joint: '#8fa355', mur: '#dfe8b8', mur2: '#c4d196', plinthe: '#6c7d3a', tapis: '#c07a2a', bord: '#8f5a1a' },
  { sol: ['#dcb3a5', '#d1a799'], joint: '#b88a7b', mur: '#f0d5cb', mur2: '#dbb5a8', plinthe: '#8f5e50', tapis: '#4f8a6a', bord: '#356a4c' },
  { sol: ['#9a82a8', '#8e769c'], joint: '#76608a', mur: '#d3c3dc', mur2: '#b8a3c4', plinthe: '#563f68', tapis: '#d4a43a', bord: '#9a7420' },
  { sol: ['#e2d18f', '#d8c683'], joint: '#bfae6a', mur: '#f3e8b9', mur2: '#e0d08f', plinthe: '#8a7a3a', tapis: '#b04a6a', bord: '#80304a' },
];

// --- Petit hasard déterministe ----------------------------------
function hash(a, b = 0, c = 0) {
  let n = (Math.imul(a + 1, 73856093) ^ Math.imul(b + 7, 19349663) ^ Math.imul(c + 13, 83492791)) >>> 0;
  n = Math.imul(n ^ (n >>> 15), 2246822519) >>> 0;
  n = Math.imul(n ^ (n >>> 13), 3266489917) >>> 0;
  return (n ^ (n >>> 16)) >>> 0;
}

// --- Génération du monde ----------------------------------------
const salles = [];
for (let k = 0; k < NB_PIECES; k++) {
  const r = Math.floor(k / COLS);
  const c = r % 2 === 0 ? k % COLS : COLS - 1 - (k % COLS); // parcours en serpent
  const ox = 1 + c * CW, oy = 1 + r * CH;
  const left = ox + 1 + (hash(k, 1) % 2);
  const right = ox + CW - 2 - (hash(k, 2) % 2);
  const top = oy + 1 + (hash(k, 3) % 2);
  const bottom = oy + CH - 2 - (hash(k, 4) % 2);
  const style = hash(k, 5) % PALETTES.length;
  const salle = { k, r, c, ox, oy, left, right, top, bottom, style, annee: PIECES[k].annee, nom: PIECES[k].nom, signes: [] };
  salles.push(salle);

  for (let y = top; y <= bottom; y++) {
    for (let x = left; x <= right; x++) {
      let t;
      if (x === left || x === right || y === bottom) t = MUR_BORD;
      else if (y === top) t = MUR_HAUT;
      else if (y === top + 1) t = MUR_BAS;
      else t = SOL;
      carte[idx(x, y)] = t;
      styleMap[idx(x, y)] = style;
      salleMap[idx(x, y)] = k + 1;
    }
  }
  // obstacles décoratifs dans les coins de droite (jamais devant une porte)
  carte[idx(right - 1, bottom - 1)] = OBST; decors.set(`${right - 1},${bottom - 1}`, 'tonneau');
  carte[idx(right - 1, top + 2)] = OBST;    decors.set(`${right - 1},${top + 2}`, 'plante');
  // 3 pancartes sur le mur du haut
  [7, 10, 13].forEach((dx, j) => {
    salle.signes.push({
      id: `${k}-${j}`, salle: k, j,
      x: (ox + dx) * T + T / 2, y: (top + 1) * T + 8,
      titre: PIECES[k].articles[j].titre, texte: PIECES[k].articles[j].texte,
    });
  });
}

// couloirs entre salles consécutives
for (let k = 0; k < NB_PIECES - 1; k++) {
  const A = salles[k], B = salles[k + 1];
  if (A.r === B.r) { // horizontal : 2 cases de haut
    const g = A.c < B.c ? A : B, d = A.c < B.c ? B : A;
    for (const y of [A.oy + 8, A.oy + 9])
      for (let x = g.right; x <= d.left; x++) carte[idx(x, y)] = COULOIR;
  } else {           // vertical : 2 cases de large, à gauche de la cellule
    for (const x of [A.ox + 3, A.ox + 4])
      for (let y = A.bottom; y <= B.top + 1; y++) carte[idx(x, y)] = COULOIR;
  }
}

const solide = (tx, ty) => tx < 0 || ty < 0 || tx >= MW || ty >= MH || SOLIDES.has(carte[idx(tx, ty)]);

// --- État -------------------------------------------------------
const TOTAL = NB_PIECES * 3;
const lus = new Set();
const sallesFinies = new Array(NB_PIECES).fill(false);
const depart = salles[0];
let px = ((depart.left + 1 + depart.right) / 2) * T;
let py = (depart.top + 5) * T;
let face = 'bas', marche = 0, temps = 0, camX = 0, camY = 0;
let proche = null, popupOuvert = false, salleCourante = 0;
const appuyees = new Set();

// --- Taille du canvas -------------------------------------------
let echelle = 1, L = 512;
function redimensionner() {
  const dpr = window.devicePixelRatio || 1;
  canvas.width = Math.floor(innerWidth * dpr);
  canvas.height = Math.floor(innerHeight * dpr);
  echelle = canvas.height / VUE_H;
  L = canvas.width / echelle;
}
addEventListener('resize', redimensionner);
redimensionner();

mini.width = MW; mini.height = MH;
const fond = document.createElement('canvas'); fond.width = MW; fond.height = MH;
const fctx = fond.getContext('2d');

function dessinerPlan() {
  const img = fctx.createImageData(MW, MH);
  const set = (i, hex) => {
    img.data[i * 4] = parseInt(hex.slice(1, 3), 16);
    img.data[i * 4 + 1] = parseInt(hex.slice(3, 5), 16);
    img.data[i * 4 + 2] = parseInt(hex.slice(5, 7), 16);
    img.data[i * 4 + 3] = 255;
  };
  for (let y = 0; y < MH; y++) for (let x = 0; x < MW; x++) {
    const i = idx(x, y), t = carte[i];
    let c = '#120d1c';
    if (t === SOL || t === OBST) c = sallesFinies[salleMap[i] - 1] ? '#8fd06a' : '#e3c58f';
    else if (t === COULOIR) c = '#9aa0a8';
    else if (t !== VIDE) c = '#5a3210';
    set(i, c);
  }
  fctx.putImageData(img, 0, 0);
}
dessinerPlan();

// --- Pop-up -----------------------------------------------------
const popup = document.getElementById('popup');
const pPiece = document.getElementById('p-piece');
const pTitre = document.getElementById('p-titre');
const pTexte = document.getElementById('p-texte');
const pFermer = document.getElementById('p-fermer');
const hudPiece = document.getElementById('hud-piece');
const hudLus = document.getElementById('hud-lus');
const hudBarre = document.getElementById('hud-barre');

function ouvrir(s) {
  popupOuvert = true;
  appuyees.clear();
  const sa = salles[s.salle];
  pPiece.textContent = `Salle ${sa.annee}${sa.nom ? ' · ' + sa.nom : ''}`;
  pTitre.textContent = s.titre;
  pTexte.textContent = s.texte;
  popup.hidden = false;
  pFermer.focus();
  lus.add(s.id);
  if (sa.signes.every((x) => lus.has(x.id)) && !sallesFinies[s.salle]) {
    sallesFinies[s.salle] = true;
    dessinerPlan();
  }
  majHud();
}
function fermer() { popup.hidden = true; popupOuvert = false; }
pFermer.addEventListener('click', fermer);
popup.addEventListener('click', (e) => { if (e.target === popup) fermer(); });

function majHud() {
  hudPiece.textContent = `Salle ${salles[salleCourante].annee}`;
  hudLus.textContent = `Pancartes lues : ${lus.size} / ${TOTAL}`;
  hudBarre.style.width = `${(lus.size / TOTAL) * 100}%`;
}

// --- Clavier ----------------------------------------------------
const HAUT = ['arrowup', 'z', 'w'], BAS = ['arrowdown', 's'];
const GAUCHE = ['arrowleft', 'q', 'a'], DROITE = ['arrowright', 'd'];
const ACTION = ['e', ' ', 'enter'];

addEventListener('keydown', (e) => {
  const k = e.key.toLowerCase();
  if (popupOuvert) {
    if (k === 'escape' || k === 'e') { e.preventDefault(); fermer(); }
    return;
  }
  if ([...HAUT, ...BAS, ...GAUCHE, ...DROITE].includes(k)) { appuyees.add(k); e.preventDefault(); }
  else if (ACTION.includes(k) && !e.repeat) { e.preventDefault(); interagir(); }
});
addEventListener('keyup', (e) => appuyees.delete(e.key.toLowerCase()));
addEventListener('blur', () => appuyees.clear());

function interagir() { if (proche && !popupOuvert) ouvrir(proche); }

// --- Boutons tactiles -------------------------------------------
function lierBouton(id, touche) {
  const b = document.getElementById(id);
  b.addEventListener('pointerdown', (e) => { e.preventDefault(); if (!popupOuvert) appuyees.add(touche); });
  ['pointerup', 'pointerleave', 'pointercancel'].forEach((ev) => b.addEventListener(ev, () => appuyees.delete(touche)));
}
lierBouton('btn-haut', 'arrowup'); lierBouton('btn-bas', 'arrowdown');
lierBouton('btn-gauche', 'arrowleft'); lierBouton('btn-droite', 'arrowright');
document.getElementById('btn-action').addEventListener('pointerdown', (e) => { e.preventDefault(); interagir(); });

// --- Mise à jour ------------------------------------------------
const tient = (liste) => liste.some((k) => appuyees.has(k));
const HW = 6, HH = 8; // demi-largeur et hauteur de la hitbox (aux pieds)

function libre(x, y) {
  return !(solide(Math.floor((x - HW) / T), Math.floor((y - HH) / T)) ||
           solide(Math.floor((x + HW - 1) / T), Math.floor((y - HH) / T)) ||
           solide(Math.floor((x - HW) / T), Math.floor((y - 1) / T)) ||
           solide(Math.floor((x + HW - 1) / T), Math.floor((y - 1) / T)));
}

function maj(dt) {
  temps += dt;
  if (!popupOuvert) {
    let dx = (tient(DROITE) ? 1 : 0) - (tient(GAUCHE) ? 1 : 0);
    let dy = (tient(BAS) ? 1 : 0) - (tient(HAUT) ? 1 : 0);
    if (dx || dy) {
      if (dx && dy) { dx *= Math.SQRT1_2; dy *= Math.SQRT1_2; }
      if (dx) face = dx > 0 ? 'droite' : 'gauche'; else face = dy > 0 ? 'bas' : 'haut';
      marche += dt * 10;
      const nx = px + dx * VITESSE * dt; if (libre(nx, py)) px = nx;
      const ny = py + dy * VITESSE * dt; if (libre(px, ny)) py = ny;
    } else marche = 0;
  }
  camX = Math.round(Math.max(0, Math.min(MW * T - L, px - L / 2)));
  camY = Math.round(Math.max(0, Math.min(MH * T - VUE_H, py - 16 - VUE_H / 2)));

  const s = salleMap[idx(Math.floor(px / T), Math.floor((py - 1) / T))];
  if (s && s - 1 !== salleCourante) salleCourante = s - 1;

  proche = null;
  let best = PORTEE;
  for (const sa of salles[salleCourante].signes) {
    const d = Math.hypot(sa.x - px, sa.y - (py - 6));
    if (d < best) { best = d; proche = sa; }
  }
  majHud();
}

// --- Dessin -----------------------------------------------------
const R = (x, y, w, h, c) => { ctx.fillStyle = c; ctx.fillRect(Math.round(x - camX), Math.round(y - camY), w, h); };

function dessinerCase(tx, ty) {
  const i = idx(tx, ty), t = carte[i], x = tx * T, y = ty * T;
  if (t === VIDE) return;
  const pal = PALETTES[styleMap[i]];
  switch (t) {
    case SOL: case OBST: {
      R(x, y, T, T, pal.sol[(tx + ty) % 2]);
      R(x, y + T - 2, T, 2, pal.joint); R(x + T - 2, y, 2, T, pal.joint);
      break;
    }
    case COULOIR: {
      R(x, y, T, T, (tx + ty) % 2 ? '#8d939d' : '#80868f');
      R(x, y + T - 1, T, 1, '#6c727b'); R(x + T - 1, y, 1, T, '#6c727b');
      const v = (a, b) => carte[idx(a, b)] === VIDE;
      if (v(tx, ty - 1)) R(x, y, T, 4, '#3a3a46');
      if (v(tx, ty + 1)) R(x, y + T - 4, T, 4, '#3a3a46');
      if (v(tx - 1, ty)) R(x, y, 4, T, '#3a3a46');
      if (v(tx + 1, ty)) R(x + T - 4, y, 4, T, '#3a3a46');
      break;
    }
    case MUR_HAUT: {
      R(x, y, T, T, pal.mur); R(x, y, T, 3, '#fff6dc');
      for (let k = 0; k < T; k += 8) R(x + k + 3, y + 8, 2, T - 12, pal.mur2);
      break;
    }
    case MUR_BAS: {
      R(x, y, T, T, pal.mur2); R(x, y + T - 8, T, 8, pal.plinthe); R(x, y + T - 9, T, 1, '#00000030');
      break;
    }
    case MUR_BORD: {
      R(x, y, T, T, '#4a2c12'); R(x, y, T, 3, '#7a4a22'); R(x + 3, y + 8, T - 6, 2, '#3a2010');
      break;
    }
  }
}

function dessinerTapisEtAnnee(s) {
  const pal = PALETTES[s.style];
  const cx = ((s.left + 1 + s.right) / 2) * T, cy = ((s.top + 2 + s.bottom) / 2) * T;
  const w = 8 * T, h = 3 * T + 8;
  R(cx - w / 2, cy - h / 2, w, h, pal.bord);
  R(cx - w / 2 + 4, cy - h / 2 + 4, w - 8, h - 8, pal.tapis);
  for (let k = 0; k < 8; k++) { R(cx - w / 2 - 4, cy - h / 2 + 4 + k * 10, 4, 5, pal.bord); R(cx + w / 2, cy - h / 2 + 4 + k * 10, 4, 5, pal.bord); }
  // année écrite au sol
  ctx.font = 'bold 44px Georgia, serif';
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.lineWidth = 6; ctx.strokeStyle = 'rgb(40 20 5 / 55%)';
  ctx.strokeText(String(s.annee), cx - camX, cy - camY + 2);
  ctx.fillStyle = '#fdf0c8';
  ctx.fillText(String(s.annee), cx - camX, cy - camY + 2);
  if (s.nom) {
    ctx.font = 'italic bold 13px Georgia, serif';
    ctx.fillStyle = '#fdf0c8';
    ctx.fillText(s.nom, cx - camX, cy - camY + 30);
  }
  ctx.textBaseline = 'alphabetic';
}

function dessinerPancarte(sa) {
  const lu = lus.has(sa.id), actif = proche === sa;
  const x = sa.x, y = sa.y + (actif ? Math.sin(temps * 6) : 0);
  R(x - 13, y - 11, 26, 22, '#7a4a22');
  R(x - 11, y - 9, 22, 18, lu ? '#d6e8b8' : '#f7e2b0');
  R(x - 7, y - 4, 14, 2, '#8a5a2c'); R(x - 7, y, 10, 2, '#8a5a2c'); R(x - 7, y + 4, 12, 2, '#8a5a2c');
  R(x - 1, y - 14, 2, 4, '#4a2c12'); // clou
  if (lu) { R(x + 6, y - 14, 10, 10, '#4f9a2a'); R(x + 8, y - 10, 2, 2, '#fff'); R(x + 10, y - 8, 2, 2, '#fff'); }
}

function dessinerBulle() {
  if (!proche) return;
  const x = proche.x, y = proche.y - 44 + Math.sin(temps * 6) * 2;
  R(x - 11, y, 22, 18, '#fff'); R(x - 9, y - 2, 18, 22, '#fff'); R(x - 3, y + 20, 6, 4, '#fff');
  ctx.fillStyle = '#5a3210'; ctx.font = 'bold 13px Georgia, serif'; ctx.textAlign = 'center';
  ctx.fillText('E', x - camX, y + 14 - camY);
}

function dessinerDecor(type, tx, ty) {
  const x = tx * T, y = ty * T;
  if (type === 'tonneau') {
    R(x + 5, y + 6, 22, 24, '#8a5a2c'); R(x + 5, y + 6, 22, 3, '#a8703c');
    R(x + 5, y + 13, 22, 3, '#5a3210'); R(x + 5, y + 23, 22, 3, '#5a3210');
  } else {
    R(x + 9, y + 20, 14, 11, '#b96e3e'); R(x + 7, y + 18, 18, 4, '#cf8350');
    R(x + 6, y + 6, 8, 14, '#3f8f3a'); R(x + 18, y + 4, 8, 16, '#4fa93c'); R(x + 12, y + 2, 8, 18, '#5cbd48');
  }
}

function dessinerJoueur() {
  const x = Math.round(px - camX), y = Math.round(py - camY);
  const pas = Math.round(Math.sin(marche) * 3);
  const Rr = (dx, dy, w, h, c) => { ctx.fillStyle = c; ctx.fillRect(x + dx, y + dy, w, h); };
  Rr(-9, -3, 18, 5, 'rgb(0 0 0 / 22%)');
  const chemise = '#b96e3e', pantalon = '#3b5a9a', peau = '#f2c9a0', chapeau = '#e6c35a', cheveux = '#7a4a22';
  if (face === 'bas' || face === 'haut') {
    Rr(-5, -9 + (pas > 0 ? 0 : 1), 4, 9 - (pas > 0 ? 0 : 1), pantalon);
    Rr(1, -9 + (pas < 0 ? 0 : 1), 4, 9 - (pas < 0 ? 0 : 1), '#2f4a82');
    Rr(-6, -3, 5, 3, '#5a3210'); Rr(1, -3, 5, 3, '#5a3210');
    Rr(-6, -21, 12, 13, chemise); Rr(-6, -11, 12, 2, '#7a4a22');
    Rr(-9, -20 + pas, 3, 9, '#a05c30'); Rr(6, -20 - pas, 3, 9, '#a05c30');
    Rr(-6, -33, 12, 12, face === 'bas' ? peau : cheveux);
    if (face === 'bas') { Rr(-3, -28, 2, 3, '#2a1a0a'); Rr(1, -28, 2, 3, '#2a1a0a'); }
    Rr(-9, -35, 18, 3, chapeau); Rr(-6, -39, 12, 5, chapeau); Rr(-6, -36, 12, 2, '#b96e3e');
  } else {
    const s = face === 'droite' ? 1 : -1;
    const d = (dx, dy, w, h, c) => { ctx.fillStyle = c; ctx.fillRect(s === 1 ? x + dx : x - dx - w, y + dy, w, h); };
    d(-4 + pas, -9, 4, 9, pantalon); d(0 - pas, -9, 4, 9, '#2f4a82');
    d(-4 + pas, -3, 6, 3, '#5a3210'); d(0 - pas, -3, 6, 3, '#5a3210');
    d(-5, -21, 10, 13, chemise); d(-5, -11, 10, 2, '#7a4a22');
    d(-2 - pas, -20, 4, 9, '#a05c30');
    d(-5, -33, 10, 12, peau); d(-5, -33, 4, 12, cheveux); d(1, -28, 2, 3, '#2a1a0a');
    d(-7, -35, 15, 3, chapeau); d(-5, -39, 10, 5, chapeau); d(-5, -36, 10, 2, '#b96e3e');
  }
}

function dessiner() {
  ctx.setTransform(echelle, 0, 0, echelle, 0, 0);
  ctx.imageSmoothingEnabled = false;
  ctx.fillStyle = '#120d1c'; ctx.fillRect(0, 0, L, VUE_H);

  const x0 = Math.max(0, Math.floor(camX / T)), x1 = Math.min(MW - 1, Math.floor((camX + L) / T));
  const y0 = Math.max(0, Math.floor(camY / T)), y1 = Math.min(MH - 1, Math.floor((camY + VUE_H) / T));
  for (let ty = y0; ty <= y1; ty++) for (let tx = x0; tx <= x1; tx++) dessinerCase(tx, ty);

  const visibles = salles.filter((s) =>
    (s.right + 1) * T > camX && s.left * T < camX + L && (s.bottom + 1) * T > camY && s.top * T < camY + VUE_H);
  visibles.forEach(dessinerTapisEtAnnee);
  visibles.forEach((s) => s.signes.forEach(dessinerPancarte));

  // objets + joueur triés par profondeur (y)
  const objets = [{ y: py, f: dessinerJoueur }];
  for (let ty = y0; ty <= y1; ty++) for (let tx = x0; tx <= x1; tx++) {
    const d = decors.get(`${tx},${ty}`);
    if (d) objets.push({ y: (ty + 1) * T, f: () => dessinerDecor(d, tx, ty) });
  }
  objets.sort((a, b) => a.y - b.y).forEach((o) => o.f());
  dessinerBulle();

  // plan
  mctx.clearRect(0, 0, MW, MH);
  mctx.drawImage(fond, 0, 0);
  const s = salles[salleCourante];
  mctx.strokeStyle = '#ffd24a'; mctx.lineWidth = 1;
  mctx.strokeRect(s.left + 0.5, s.top + 0.5, s.right - s.left, s.bottom - s.top);
  mctx.fillStyle = '#e03030';
  mctx.fillRect(Math.floor(px / T) - 1, Math.floor(py / T) - 1, 3, 3);
}

// --- Boucle -----------------------------------------------------
let dernier = performance.now();
function boucle(t) {
  const dt = Math.min(0.05, (t - dernier) / 1000);
  dernier = t;
  maj(dt);
  dessiner();
  requestAnimationFrame(boucle);
}
requestAnimationFrame(boucle);

// Outils de test dans la console : window.jeu
window.jeu = {
  tp(annee, dy = 5) { const s = salles.find((v) => v.annee === annee); if (s) { px = ((s.left + 1 + s.right) / 2) * T; py = (s.top + dy) * T; } },
  get x() { return px; }, get y() { return py; }, lus, salles,
  atteignables() { // nombre de salles reliées au départ (test de connexité)
    const vus = new Uint8Array(MW * MH), pile = [[Math.floor(px / T), Math.floor((py - 1) / T)]];
    while (pile.length) {
      const [x, y] = pile.pop();
      if (solide(x, y) || vus[idx(x, y)]) continue;
      vus[idx(x, y)] = 1;
      pile.push([x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]);
    }
    return salles.filter((s) => vus[idx(s.left + 3, s.top + 3)]).length;
  },
};
