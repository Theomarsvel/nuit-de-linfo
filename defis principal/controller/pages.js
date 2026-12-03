export const accueil = (req, res) =>
    res.render("acceuille", { titre: "quota's team" });

export const visite = (req, res) =>
    res.render("visite", { titre: "Visite guidée" });

const simple = (titre) => (req, res) => 
    res.render("pages", { titre });


export const menu = simple("Menu");
export const autre = simple("Autre");

