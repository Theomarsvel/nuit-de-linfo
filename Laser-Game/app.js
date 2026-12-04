const express = require("express");
const path = require("node:path");

const app = express();
const port = 3000;

app.use("/three", express.static(path.join(__dirname, "node_modules", "three", "build")));
app.use(express.static(path.join(__dirname, "public")));

const fs = require("node:fs");
const fichierScores = path.join(__dirname, "scores.json");

app.use(express.json({ limit: "2kb" }));

function lireScores() {
    try {
        return JSON.parse(fs.readFileSync(fichierScores, "utf8"));
    } catch (erreur) {
        if (erreur.code === "ENOENT") return [];
        throw erreur;
    }
}

app.get("/api/classement", (req, res) => {
    res.json(lireScores());
});

app.post("/api/classement", (req, res) => {
    const { pseudo, score, tempsRestant } = req.body ?? {};

    if (
        typeof pseudo !== "string" ||
        pseudo.trim().length === 0 ||
        pseudo.trim().length > 20 ||
        !Number.isSafeInteger(score) ||
        !Number.isSafeInteger(tempsRestant) ||
        tempsRestant < 0
    ) {
        return res.status(400).json({ erreur: "Score ou pseudo invalide." });
    }

    const scores = lireScores();
    scores.push({ pseudo: pseudo.trim(), score, tempsRestant });
    scores.sort((a, b) => b.score - a.score || b.tempsRestant - a.tempsRestant);

    const classement = scores.slice(0, 10);
    fs.writeFileSync(fichierScores, JSON.stringify(classement, null, 2));
    res.status(201).json(classement);
});

app.listen(port, () => {
    console.log(`Jeu disponible sur http://localhost:${port}`);
});