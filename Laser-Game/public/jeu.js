import { afficherSalle3D } from "./scene3d.js";

const salles = {
    entree: {
        nom: "Entrée",
        portes: [
            { destination: "archives", points: 100 },
            { destination: "atelier", points: -50 }
        ]
    },
    archives: {
        nom: "Archives",
        indice: "Étiquette sur un dossier : ① 4",
        portes: [
            { destination: "sasBleu", points: 0 }
        ]
    },

    atelier: {
        nom: "Atelier",
        portes: [
            { destination: "reserve", points: 0 }
        ]
    },
    sasBleu: {
        nom: "Sas bleu",
        portes: [
            { destination: "noyau", points: 0 },
            { destination: "prisme", points: 100 }
        ]
    },
    noyau: {
        nom: "Noyau",
        commandesInversees: true,
        portes: [
            { destination: "relais", points: 0 }
        ]
    },
    relais: {
        nom: "Relais",
        indice: "Chiffre sur un écran : ② 7",
        portes: [
            {
                destination: "belvedere",
                points: 100,
                sequence: ["▲", "●", "■"]
            }
        ]
    },

    belvedere: {
        nom: "Belvédère",
        portes: [
            { destination: "observatoire", points: 0 }
        ]
    },
    observatoire: {
        nom: "Observatoire",
        portes: [
            { destination: "abri", points: 0 }
        ]
    },
    abri: {
        nom: "Abri",
        indice: "Inscription sur un panneau : ③ 2",
        portes: [
            { destination: "terminal", points: 100 },
            {
                destination: "sortie",
                points: 0,
                libelle: "Tirer sur le mur fissuré"
            }
        ]
    },

    terminal: {
        nom: "Terminal",
        portes: [
            {
                destination: "prisme",
                points: 0,
                libelle: "Entrer le code pour rejoindre le Prisme",
                code: "472"
            }
        ]
    },

    sortie: {
        nom: "Sortie — partie terminée !",
        portes: []
    },

    prisme: {
        nom: "Prisme",
        portes: [
            { destination: "reserve", points: 0 }
        ]
    },
    reserve: {
        nom: "Réserve",
        portes: [
            { destination: "prisme", points: -50 },
            { destination: "chaufferie", points: 0 }
        ]
    },
    chaufferie: {
        nom: "Chaufferie",
        portes: [
            { destination: "passerelle", points: 0 }
        ]
    },
    passerelle: {
        nom: "Passerelle",
        portes: [
            { destination: "balise", points: 0, bonusTemps: 5 }
        ]
    },
    balise: {
        nom: "Balise",
        portes: [
            {
                destination: "reserve",
                points: 0,
                libelle: "Terminal"
            },
            {
                destination: "sortie",
                points: 0,
                libelle: "Tirer sur le mur fissuré"
            }
        ]
    }
};

let salleActuelle = "entree";
let score = 0;
let finPrevue;
let chronometre;
let partieTerminee = false;
let bonusTempsUtilise = false;

const texteChrono = document.querySelector("#chrono");

const titreSalle = document.querySelector("#salle");
const texteScore = document.querySelector("#score");
const listePortes = document.querySelector("#portes");

function actualiserChrono() {
    const secondes = Math.max(0, Math.ceil((finPrevue - Date.now()) / 1000));
    texteChrono.textContent = `Temps restant : ${secondes} s`;

    if (secondes === 0) {
        partieTerminee = true;
        clearInterval(chronometre);
        titreSalle.textContent = "KO — Temps écoulé !";

        const boutonRecommencer = document.createElement("button");
        boutonRecommencer.type = "button";
        boutonRecommencer.textContent = "Recommencer";

        boutonRecommencer.addEventListener("click", () => {
            window.location.reload();
        });

        listePortes.replaceChildren(boutonRecommencer);
    }
}

function franchirPorte(porte, pointsGagnes) {
    if (partieTerminee || Date.now() >= finPrevue) {
        return;
    }

    if (porte.bonusTemps && !bonusTempsUtilise) {
        finPrevue += porte.bonusTemps * 1000;
        bonusTempsUtilise = true;
    }

    score += pointsGagnes;
    salleActuelle = porte.destination;
    actualiserChrono();
    afficherSalle();

    if (salleActuelle === "sortie") {
        partieTerminee = true;
        clearInterval(chronometre);

        const tempsRestant = Math.max(0, Math.ceil((finPrevue - Date.now()) / 1000));
        demanderPseudo(tempsRestant);
    }
}

function lancerDefiMemoire(porte) {
    const formesRestantes = [...porte.sequence];
    const sequence = [];

    while (formesRestantes.length > 0) {
        const index = Math.floor(Math.random() * formesRestantes.length);
        const [forme] = formesRestantes.splice(index, 1);
        sequence.push(forme);
    }
    const instruction = document.createElement("p");
    instruction.textContent = `Mémorise cette suite : ${sequence.join(" ")}`;
    listePortes.replaceChildren(instruction);

    setTimeout(() => {
        if (partieTerminee) return;
        instruction.textContent = "Clique sur les formes dans le bon ordre.";
        const clics = [];

        for (const forme of ["■", "▲", "●"]) {
            const boutonForme = document.createElement("button");
            boutonForme.type = "button";
            boutonForme.textContent = forme;

            boutonForme.addEventListener("click", () => {
                clics.push(forme);
                instruction.textContent = `Ta suite : ${clics.join(" ")}`;

                if (clics.length === sequence.length) {
                    const reussite = clics.every(
                        (symbole, index) => symbole === sequence[index]
                    );

                    franchirPorte(porte, reussite ? porte.points : 0);
                }
            });

            listePortes.append(boutonForme);
        }
    }, 3000);
}

// Les salles sont rangées selon leur position sur le plan.
const planSalles = [
    ["entree", "archives", "relais", "belvedere"],
    ["atelier", "sasBleu", "noyau", "observatoire"],
    ["reserve", "prisme", "terminal", "abri"],
    ["chaufferie", "passerelle", "balise", "sortie"]
];

const sallesVisitees = new Set();
const plan2D = document.querySelector("#plan-2d");
const grillePlan = document.querySelector("#grille-plan");

function afficherPlan() {
    plan2D.hidden = false;

    // Crée les cases au premier affichage.
    if (grillePlan.children.length === 0) {
        for (const id of planSalles.flat()) {
            const casePlan = document.createElement("div");
            casePlan.classList.add("case-plan");
            casePlan.dataset.salle = id;
            grillePlan.append(casePlan);
        }
    }

    const ancienneCase = grillePlan.querySelector(".actuelle");
    if (ancienneCase) {
        ancienneCase.classList.remove("actuelle");
        ancienneCase.removeAttribute("aria-current");
    }

    const nouvelleCase = grillePlan.querySelector(
        `[data-salle="${salleActuelle}"]`
    );

    if (!sallesVisitees.has(salleActuelle)) {
        sallesVisitees.add(salleActuelle);
        nouvelleCase.textContent = salleActuelle === "sortie"
            ? "Sortie"
            : salles[salleActuelle].nom;
        nouvelleCase.classList.add("visitee");
    }

    nouvelleCase.classList.add("actuelle");
    nouvelleCase.setAttribute("aria-current", "location");
}

function afficherSalle() {
    const salle = salles[salleActuelle];
    afficherPlan();

    titreSalle.textContent = salle.nom;
    texteScore.textContent = `Score : ${score} points`;
    listePortes.replaceChildren();
    if (salle.indice) {
        const indice = document.createElement("p");
        indice.textContent = salle.indice;
        listePortes.append(indice);
    }

    for (const porte of salle.portes) {
        const bouton = document.createElement("button");
        bouton.type = "button";
        bouton.hidden = true;

        bouton.addEventListener("click", () => {
            if (porte.code) {
                const saisie = prompt("Entre le code à trois chiffres.");

                if (saisie === null) {
                    return;
                }

                if (saisie.trim() !== porte.code) {
                    alert("Code incorrect. La porte reste fermée.");
                    return;
                }
            }

            if (porte.sequence) {
                lancerDefiMemoire(porte);
            } else {
                franchirPorte(porte, porte.points);
            }
        });

        listePortes.append(bouton);
    }

    afficherSalle3D(salle, [...listePortes.querySelectorAll("button")]);
}

const boutonDemarrer = document.querySelector("#demarrer");

boutonDemarrer.addEventListener("click", () => {
    boutonDemarrer.hidden = true;
    document.querySelector("#regles").hidden = true;
    finPrevue = Date.now() + 90_000;

    afficherSalle();
    actualiserChrono();
    chronometre = setInterval(actualiserChrono, 250);
});

const listeClassement = document.querySelector("#liste-classement");
const statutClassement = document.querySelector("#statut-classement");

function afficherClassement(scores) {
    listeClassement.replaceChildren();
    statutClassement.textContent = scores.length ? "" : "Aucun score enregistré.";

    for (const resultat of scores) {
        const ligne = document.createElement("li");
        ligne.textContent =
            `${resultat.pseudo} — ${resultat.score} points · ${resultat.tempsRestant} s restantes`;
        listeClassement.append(ligne);
    }
}

async function chargerClassement() {
    try {
        const reponse = await fetch("/api/classement");
        if (!reponse.ok) throw new Error("Chargement impossible");
        afficherClassement(await reponse.json());
    } catch {
        statutClassement.textContent = "Le classement est indisponible.";
    }
}

function demanderPseudo(tempsRestant) {
    const fenetre = document.createElement("dialog");

    fenetre.innerHTML = `
        <form>
            <h2>Tu es libéré !</h2>
            <p>Ton score est de ${score} points.</p>

            <label>
                Pseudo
                <input name="pseudo" maxlength="20" required autofocus>
            </label>

            <button type="submit">Enregistrer mon score</button>
            <button type="button" class="fermer">Fermer</button>
        </form>
    `;

    const formulaire = fenetre.querySelector("form");
    const champ = formulaire.elements.namedItem("pseudo");

    champ.addEventListener("input", () => champ.setCustomValidity(""));

    formulaire.addEventListener("submit", (event) => {
        event.preventDefault();

        const pseudo = champ.value.trim();

        if (!pseudo) {
            champ.setCustomValidity("Entre un pseudo.");
            champ.reportValidity();
            return;
        }

        fenetre.close();
        enregistrerScore(pseudo, tempsRestant);
    });

    fenetre.querySelector(".fermer").addEventListener("click", () => {
        fenetre.close();
    });

    fenetre.addEventListener("close", () => fenetre.remove(), { once: true });
    document.body.append(fenetre);
    fenetre.showModal();
}

async function enregistrerScore(pseudo, tempsRestant) {

    try {
        const reponse = await fetch("/api/classement", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ pseudo, score, tempsRestant })
        });

        if (!reponse.ok) throw new Error("Enregistrement impossible");
        afficherClassement(await reponse.json());
    } catch {
        statutClassement.textContent = "Le score n’a pas pu être enregistré.";
    }
}

chargerClassement();