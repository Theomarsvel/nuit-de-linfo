import * as THREE from "/three/three.module.js";

const vue = document.querySelector("#vue-3d");
const scene = new THREE.Scene();
scene.background = new THREE.Color("#144682");

const camera = new THREE.PerspectiveCamera(65, 1, 0.1, 30);
const rendu = new THREE.WebGLRenderer({ antialias: true });
vue.append(rendu.domElement);

const portes3D = [];
const raycaster = new THREE.Raycaster();
const souris = new THREE.Vector2();
let commandesInversees = false;

function ajouterBloc(largeur, hauteur, profondeur, couleur, x, y, z) {
    const bloc = new THREE.Mesh(
        new THREE.BoxGeometry(largeur, hauteur, profondeur),
        new THREE.MeshBasicMaterial({ color: couleur })
    );

    bloc.position.set(x, y, z);
    scene.add(bloc);
    return bloc;
}

ajouterBloc(8, 0.15, 8, "#F3D498", 0, 0, 0);
ajouterBloc(8, 0.15, 8, "#193354", 0, 3.2, 0);
ajouterBloc(8, 3.2, 0.15, "#144682", 0, 1.6, -4);
ajouterBloc(8, 3.2, 0.15, "#144682", 0, 1.6, 4);
ajouterBloc(0.15, 3.2, 8, "#1B5796", -4, 1.6, 0);
ajouterBloc(0.15, 3.2, 8, "#1B5796", 4, 1.6, 0);

function dessiner() {
    if (vue.hidden) return;

    const largeur = vue.clientWidth;
    const hauteur = vue.clientHeight;
    rendu.setSize(largeur, hauteur, false);
    camera.aspect = largeur / hauteur;
    camera.updateProjectionMatrix();
    rendu.render(scene, camera);
}

function numeroterPorte(porte, numero) {
    const canvas = document.createElement("canvas");
    canvas.width = 128;
    canvas.height = 128;

    const dessin = canvas.getContext("2d");
    dessin.fillStyle = "#144682";
    dessin.fillRect(0, 0, 128, 128);
    dessin.fillStyle = "#F3D498";
    dessin.font = "bold 84px sans-serif";
    dessin.textAlign = "center";
    dessin.textBaseline = "middle";
    dessin.fillText(String(numero), 64, 64);

    const plaque = new THREE.Mesh(
        new THREE.PlaneGeometry(0.45, 0.45),
        new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(canvas) })
    );

    plaque.position.set(0, 0.55, 0.1);
    porte.add(plaque);
}

function ajouterFissure(mur) {
    const canvas = document.createElement("canvas");
    canvas.width = 128;
    canvas.height = 128;

    const dessin = canvas.getContext("2d");
    dessin.strokeStyle = "#F3D498";
    dessin.lineWidth = 3;
    dessin.lineJoin = "round";

    // Fissure principale et deux ramifications.
    dessin.beginPath();
    dessin.moveTo(73, 7);
    dessin.lineTo(53, 38);
    dessin.lineTo(67, 60);
    dessin.lineTo(48, 86);
    dessin.lineTo(59, 119);

    dessin.moveTo(53, 38);
    dessin.lineTo(28, 27);
    dessin.lineTo(15, 44);

    dessin.moveTo(48, 86);
    dessin.lineTo(83, 91);
    dessin.lineTo(107, 73);
    dessin.stroke();

    const fissure = new THREE.Mesh(
        new THREE.PlaneGeometry(0.9, 1.4),
        new THREE.MeshBasicMaterial({
            map: new THREE.CanvasTexture(canvas),
            transparent: true
        })
    );

    fissure.position.z = 0.1;
    mur.add(fissure);
}

const objetsDecor = [];

const decorsParSalle = {
    "Entrée": [
        // Pupitre d'accueil
        { x: -2.7, z: 0, l: 1.2, h: 0.9, p: 0.6, couleur: "#B66B3E" }
    ],
    "Archives": [
        // Étagère et rangée de dossiers
        { x: -2.7, z: -0.8, l: 1.2, h: 1.7, p: 0.4, couleur: "#B66B3E" },
        { x: -2.7, z: -0.59, l: 1, h: 0.3, p: 0.1, couleur: "#F3D498", y: 1.35 }
    ],
    "Atelier": [
        { x: -2.8, z: 0, l: 1, h: 0.9, p: 1.8, couleur: "#B66B3E" },
        { x: -2.8, z: 0, l: 0.4, h: 0.3, p: 0.5, couleur: "#258BEF", y: 1.1 }
    ],
    "Sas bleu": [
        { x: -2.7, z: -2, l: 0.15, h: 2.6, p: 0.15, couleur: "#258BEF" },
        { x: 2.7, z: -2, l: 0.15, h: 2.6, p: 0.15, couleur: "#258BEF" }
    ],
    "Noyau": [
        // Colonne d'énergie
        { x: -2.8, z: -0.5, l: 0.8, h: 2.4, p: 0.8, couleur: "#258BEF" },
        { x: -2.8, z: -0.5, l: 1.1, h: 0.25, p: 1.1, couleur: "#B66B3E" }
    ],
    "Relais": [
        { x: -3, z: -1, l: 0.7, h: 1.2, p: 0.8, couleur: "#B66B3E" },
        { x: -3, z: -1, l: 0.1, h: 0.4, p: 0.65, couleur: "#49902F", y: 1.5 }
    ],
    "Belvédère": [
        { x: 3.2, z: -0.5, l: 0.12, h: 0.2, p: 2, couleur: "#F3D498", y: 1.1 },
        { x: 3.2, z: -0.5, l: 0.12, h: 0.7, p: 2, couleur: "#258BEF", y: 1.8 }
    ],
    "Observatoire": [
        { x: 2.8, z: -0.5, l: 0.2, h: 1.1, p: 0.2, couleur: "#B66B3E" },
        { x: 2.8, z: -0.5, l: 0.35, h: 0.35, p: 1.2, couleur: "#F3D498", y: 1.25 }
    ],
    "Abri": [
        { x: -3, z: 0, l: 0.65, h: 0.45, p: 1.8, couleur: "#B66B3E" }
    ],
    "Terminal": [
        { x: -2.8, z: -0.5, l: 0.8, h: 1, p: 1, couleur: "#B66B3E" },
        { x: -2.8, z: -0.5, l: 0.15, h: 0.5, p: 0.75, couleur: "#49902F", y: 1.35 }
    ],
    "Prisme": [
        { x: 2.8, z: -0.5, l: 0.65, h: 0.65, p: 0.65, couleur: "#258BEF", y: 1.1, rotation: Math.PI / 4 }
    ],
    "Réserve": [
        { x: -3, z: -1, l: 0.8, h: 0.8, p: 0.8, couleur: "#B66B3E" },
        { x: -3, z: 0, l: 0.55, h: 0.55, p: 0.55, couleur: "#F3D498" }
    ],
    "Chaufferie": [
        { x: 3, z: -0.6, l: 0.9, h: 2, p: 1.2, couleur: "#B66B3E" },
        { x: 3, z: -0.6, l: 0.25, h: 0.8, p: 0.25, couleur: "#F3D498", y: 2.4 }
    ],
    "Passerelle": [
        { x: -2.7, z: 0, l: 0.1, h: 0.2, p: 3.4, couleur: "#F3D498", y: 1 },
        { x: 2.7, z: 0, l: 0.1, h: 0.2, p: 3.4, couleur: "#F3D498", y: 1 }
    ],
    "Balise": [
        { x: -2.8, z: -0.6, l: 0.3, h: 1.3, p: 0.3, couleur: "#B66B3E" },
        { x: -2.8, z: -0.6, l: 0.55, h: 0.4, p: 0.55, couleur: "#49902F", y: 1.5 }
    ],
    "Sortie — partie terminée !": [
        { x: 0, z: -3.8, l: 2, h: 0.5, p: 0.15, couleur: "#49902F", y: 2.1 }
    ]
};

function afficherDecor(nomSalle) {
    for (const objet of objetsDecor) {
        scene.remove(objet);
        objet.geometry.dispose();
        objet.material.dispose();
    }
    objetsDecor.length = 0;

    for (const detail of decorsParSalle[nomSalle] ?? []) {
        const positionDecor = new THREE.Vector3(detail.x, 0, detail.z);
        const rayonDecor = Math.hypot(detail.l, detail.p) / 2;

        const geneUnPassage = portes3D.some((porte) => {
            const position = porte.worldToLocal(positionDecor.clone());

            return Math.abs(position.x) < 0.65 + rayonDecor
                && position.z >= -rayonDecor
                && position.z < 1.4 + rayonDecor;
        });

        if (geneUnPassage) continue;
        const objet = ajouterBloc(
            detail.l,
            detail.h,
            detail.p,
            detail.couleur,
            detail.x,
            detail.y ?? detail.h / 2 + 0.08,
            detail.z
        );

        objet.rotation.y = detail.rotation ?? 0;
        objetsDecor.push(objet);
    }
}

export function afficherSalle3D(salle, boutons) {
    vue.hidden = false;
    commandesInversees = Boolean(salle.commandesInversees);
    camera.position.set(0, 1.6, 2.6);
    camera.rotation.set(0, 0, 0);

    for (const porte of portes3D) {
        for (const plaque of porte.children) {
            plaque.geometry.dispose();
            plaque.material.map.dispose();
            plaque.material.dispose();
        }
        scene.remove(porte);
        porte.geometry.dispose();
        porte.material.dispose();
    }
    portes3D.length = 0;

    const aUnMurDestructible = salle.portes.some(
        (porte) => porte.destination === "sortie"
    );

    const emplacements = [
        { x: aUnMurDestructible ? -0.9 : 0, z: -3.85, rotation: 0 }, // En face
        { x: 3.85, z: 0, rotation: -Math.PI / 2 },                   // À droite
        { x: 0, z: 3.85, rotation: Math.PI },                        // Derrière
        { x: -3.85, z: 0, rotation: Math.PI / 2 }                    // À gauche
    ];

    // Mélange les quatre emplacements.
    for (let i = emplacements.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [emplacements[i], emplacements[j]] = [emplacements[j], emplacements[i]];
    }

    let numeroPorte = 0;

    salle.portes.forEach((porte, index) => {
        const estMurDestructible = porte.destination === "sortie";
        const emplacement = estMurDestructible
            ? { x: 0.9, z: -3.98, rotation: 0 }
            : emplacements[numeroPorte++];

        const couleur = estMurDestructible ? "#144682" : "#258BEF";
        const objet = ajouterBloc(
            1.3, 2.35, 0.18, couleur,
            emplacement.x, 1.18, emplacement.z
        );

        objet.rotation.y = emplacement.rotation;

        if (estMurDestructible) {
            ajouterFissure(objet);
        } else {
            numeroterPorte(objet, numeroPorte);
        }

        objet.userData.estMurDestructible = estMurDestructible;
        objet.userData.bouton = boutons[index];
        portes3D.push(objet);
    });

    afficherDecor(salle.nom);

    dessiner();
}

rendu.domElement.addEventListener("click", (event) => {
    const cadre = rendu.domElement.getBoundingClientRect();
    souris.x = ((event.clientX - cadre.left) / cadre.width) * 2 - 1;
    souris.y = 1 - ((event.clientY - cadre.top) / cadre.height) * 2;

    raycaster.setFromCamera(souris, camera);
    const cible = raycaster.intersectObjects(portes3D, false)[0];
    const bouton = cible?.object.userData.bouton;

    if (cible?.object.userData.estMurDestructible && bouton?.isConnected) {
        bouton.click();
    }
});

const deplacements = {
    z: [0, -0.2],
    q: [-0.2, 0],
    s: [0, 0.2],
    d: [0.2, 0],
    ArrowUp: [0, -0.2],
    ArrowDown: [0, 0.2]
};

const direction = new THREE.Vector3();
const axeVertical = new THREE.Vector3(0, 1, 0);

window.addEventListener("keydown", (event) => {
    if (vue.hidden) return;

    const touche = event.key.length === 1 ? event.key.toLowerCase() : event.key;
    const sens = commandesInversees ? -1 : 1;

    if (touche === "ArrowLeft" || touche === "ArrowRight") {
        event.preventDefault();
        camera.rotation.y += (touche === "ArrowLeft" ? 0.08 : -0.08) * sens;
        dessiner();
        return;
    }

    const mouvement = deplacements[touche];
    if (!mouvement) return;

    event.preventDefault();
    const [dx, dz] = mouvement;
    direction.set(dx * sens, 0, dz * sens);
    direction.applyAxisAngle(axeVertical, camera.rotation.y);
    const positionAvant = camera.position.clone();
    camera.position.add(direction);

    for (const porte of portes3D) {
        const { bouton, estMurDestructible } = porte.userData;

        if (estMurDestructible || !bouton?.isConnected) continue;

        // Coordonnées par rapport à la porte, quel que soit son mur.
        const avant = porte.worldToLocal(positionAvant.clone());
        const apres = porte.worldToLocal(camera.position.clone());

        if (avant.z > 0.45 && apres.z <= 0.45 && Math.abs(apres.x) < 0.55) {
            camera.position.copy(positionAvant);
            bouton.click();
            return;
        }
    }

    camera.position.x = THREE.MathUtils.clamp(camera.position.x, -3.5, 3.5);
    camera.position.z = THREE.MathUtils.clamp(camera.position.z, -3.5, 3.5);
    dessiner();
});

window.addEventListener("resize", dessiner);