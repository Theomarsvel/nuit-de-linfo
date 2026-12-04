// ============================================================
//  CONTENU DU JEU : une salle par année (2006 -> 2046),
//  3 pancartes par salle.
//  Modifie ici les titres et les textes : le jeu les affiche
//  tels quels dans la fenêtre pop-up.
// ============================================================

export const ANNEE_DEBUT = 2006;
export const ANNEE_FIN = 2046;
export const NB_PIECES = ANNEE_FIN - ANNEE_DEBUT + 1; // 41 salles

// Salles personnalisées (facultatif), repérées par leur année.
// Tu peux aussi donner un "nom" à la salle (affiché dans le pop-up).
const PERSONNALISEES = {
  2006: {
    nom: "L'entrée",
    articles: [
      { titre: "Bienvenue !", texte: "Voici la première pancarte. Remplace ce texte par le tien dans public/js/articles.js." },
      { titre: "Comment jouer", texte: "Déplace-toi avec les flèches, approche-toi d'une pancarte au mur et appuie sur E pour la lire." },
      { titre: "Ton objectif", texte: "Traverse les salles de 2006 à 2046 et lis toutes les pancartes. Bonne visite !" },
    ],
  },
};

// Génère les salles : celles non personnalisées reçoivent du texte provisoire.
export const PIECES = Array.from({ length: NB_PIECES }, (_, i) => {
  const annee = ANNEE_DEBUT + i;
  const perso = PERSONNALISEES[annee];
  return {
    annee,
    nom: perso?.nom ?? "",
    articles: perso?.articles ?? [1, 2, 3].map((k) => ({
      titre: `${annee} · Pancarte ${k}`,
      texte: `Texte provisoire de la pancarte ${k} de la salle ${annee}. Modifie-le dans public/js/articles.js.`,
    })),
  };
});
