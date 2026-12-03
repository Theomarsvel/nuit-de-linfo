export const accueil = (req, res) => res.render('acceuille', { titre: "quota's team" });

const simple = (titre) => (req, res) => res.render('page', { titre });
export const visite = simple('Visite guidée');
export const menu = simple('Menu');
export const autre = simple('Autre');