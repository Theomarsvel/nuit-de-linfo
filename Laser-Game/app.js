const express = require("express");
const path = require("node:path");

const app = express();
const port = 3000;

app.use("/three", express.static(path.join(__dirname, "node_modules", "three", "build")));
app.use(express.static(path.join(__dirname, "public")));

app.listen(port, () => {
    console.log(`Jeu disponible sur http://localhost:${port}`);
});