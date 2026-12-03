import express from 'express';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import * as pages from './controller/pages.js';

// __dirname n'existe pas en module ES : on le recrée
const __dirname = path.dirname(fileURLToPath(import.meta.url));

const app = express();
const PORT = process.env.PORT || 3000;

app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));

// fichiers statiques : /images/... et /css/...
app.use(express.static(path.join(__dirname, 'public')));
app.use('/css', express.static(path.join(__dirname, 'views', 'css')));

// routes
app.get('/', pages.accueil);
app.get('/visite', pages.visite);
app.get('/menu', pages.menu);
app.get('/autre', pages.autre);

app.use((req, res) => res.status(404).send('Page introuvable'));

app.listen(PORT, () => console.log(`Serveur lancé : http://localhost:${PORT}`));
