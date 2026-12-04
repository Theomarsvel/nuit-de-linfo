"""TCG « Musée du Futur ».

Lancer l'interface graphique : ``python tcg.py``.
Lancer la version console : ``python tcg.py --console``.
"""
from dataclasses import dataclass
import random
import sys
import webbrowser
from pathlib import Path
from jackpot import verifier_jackpot


def ouvrir_page_404():
    """Ouvre la page 404 locale du casino dans le navigateur par défaut."""
    page = Path(__file__).resolve().with_name("404 casino.html")
    if page.is_file():
        webbrowser.open(page.as_uri())
    else:
        print(f"Page 404 introuvable : {page}")


def preparer_mana(*joueurs):
    """Augmente et remplit le mana de chaque camp au début d'une manche."""
    for joueur in joueurs:
        joueur.energie_max = min(10, joueur.energie_max + 1)
        joueur.energie = joueur.energie_max


@dataclass(frozen=True)
class Carte:
    nom: str
    annee: int
    cout: int
    attaque: int
    vie: int
    categorie: str
    description: str
    rarete: str = "Commune"


CARTES = [
    Carte("Smartphone", 2007, 1, 2, 2, "Objet", "L'ordinateur entre dans la poche."),
    Carte("Cloud", 2008, 2, 1, 4, "Infrastructure", "Les services quittent la machine locale."),
    Carte("Impression 3D", 2010, 2, 3, 2, "Invention", "Un fichier devient un objet réel."),
    Carte("Deep learning", 2012, 3, 3, 4, "Recherche", "Les réseaux neuronaux apprennent à reconnaître."),
    Carte("Réalité virtuelle", 2016, 3, 2, 5, "Expérience", "Un monde numérique s'ouvre au visiteur."),
    Carte("Véhicule autonome", 2018, 4, 5, 3, "Robotique", "Capteurs et algorithmes prennent le volant."),
    Carte("IA générative", 2022, 4, 4, 5, "Intelligence artificielle", "L'IA crée textes, images et sons."),
    Carte("Calcul quantique", 2026, 5, 6, 4, "Informatique", "Une nouvelle approche du calcul."),
    Carte("Jumeau numérique", 2030, 5, 4, 7, "Futur", "Une réplique numérique du monde physique."),
    Carte("Interface cerveau-machine", 2034, 6, 9, 10, "Futur", "La pensée échange avec l'ordinateur.", "Légendaire"),
    Carte("Réseau post-quantique", 2038, 6, 10, 12, "Futur", "Les communications anticipent l'ère quantique.", "Légendaire"),
    Carte("Archiviste artificiel", 2042, 7, 15, 14, "Futur", "Une IA préserve la mémoire numérique.", "Légendaire"),
    Carte("Musée vivant", 2046, 8, 18, 18, "Futur", "Chaque visiteur explore une histoire sur mesure.", "Mythique"),
    Carte("Lecteur MP3", 2001, 1, 1, 2, "Objet", "La musique devient nomade."),
    Carte("Wi-Fi public", 2003, 1, 1, 3, "Réseau", "Internet arrive dans les lieux publics."),
    Carte("Écran tactile", 2007, 2, 2, 3, "Interface", "Le doigt remplace la souris."),
    Carte("Robot domestique", 2010, 2, 2, 4, "Robotique", "Les tâches répétitives sont automatisées."),
    Carte("Paiement mobile", 2011, 2, 3, 2, "Service", "Le téléphone devient portefeuille."),
    Carte("Imprimante 3D métal", 2014, 3, 4, 3, "Invention", "Les pièces complexes sont fabriquées à la demande.", "Rare"),
    Carte("Réseau 5G", 2019, 3, 3, 5, "Réseau", "Les échanges gagnent en vitesse.", "Rare"),
    Carte("Batterie solide", 2021, 3, 4, 4, "Énergie", "Une nouvelle génération de stockage.", "Rare"),
    Carte("Lunettes augmentées", 2023, 4, 4, 5, "Interface", "Le numérique se superpose au réel.", "Rare"),
    Carte("Assistant vocal", 2014, 2, 2, 4, "Intelligence artificielle", "La voix commande les appareils."),
    Carte("Drone livreur", 2025, 4, 5, 3, "Robotique", "Les colis prennent leur envol.", "Rare"),
    Carte("Ferme verticale", 2028, 4, 3, 7, "Écologie", "Les cultures poussent en ville.", "Rare"),
    Carte("Médecine prédictive", 2030, 5, 5, 6, "Santé", "Les données aident à anticiper les soins.", "Épique"),
    Carte("Essaim de robots", 2032, 5, 7, 4, "Robotique", "Des machines coopèrent en groupe.", "Épique"),
    Carte("Fusion compacte", 2036, 6, 6, 8, "Énergie", "Une énergie abondante devient accessible.", "Épique"),
    Carte("Réseau neuronal vivant", 2040, 6, 8, 6, "Recherche", "Des cellules et des puces calculent ensemble.", "Épique"),
    Carte("Ville adaptative", 2044, 7, 7, 9, "Futur", "La ville ajuste ses ressources en temps réel.", "Épique"),
    Carte("Traducteur universel", 2029, 4, 3, 6, "Communication", "Les langues se comprennent instantanément.", "Rare"),
    Carte("Matériau autoréparant", 2033, 5, 5, 7, "Matériaux", "Les objets réparent leurs propres fissures.", "Épique"),
    Carte("Jardin orbital", 2039, 6, 7, 7, "Espace", "Des cultures grandissent en orbite.", "Épique"),
]

CARTES_INVOCABLES = [c for c in CARTES if c.rarete in ("Légendaire", "Mythique")]
CARTES_PIOCHABLES = [c for c in CARTES if c.rarete in ("Commune", "Rare", "Épique")]


@dataclass
class Unite:
    carte: Carte
    vie: int
    peut_attaquer: bool = False
    visible: bool = True


class Joueur:
    def __init__(self, nom):
        self.nom = nom
        self.points_vie = 100
        # Commence à 1, puis le début du premier tour ajoute 1 énergie.
        self.energie_max = 1
        self.energie = 1
        self.deck = [random.choice(CARTES_PIOCHABLES) for _ in range(32)]
        random.shuffle(self.deck)
        self.invocables = list(CARTES_INVOCABLES)
        self.main = [self.piocher() for _ in range(5)]
        self.cartes_jouees_ce_tour = 0
        # Assure une carte jouable dès le premier tour (1 énergie).
        if self.main and not any(c.cout <= 1 for c in self.main):
            index = next((i for i, c in enumerate(self.deck) if c.cout <= 1), None)
            if index is not None:
                self.main[-1], self.deck[index] = self.deck[index], self.main[-1]
        self.exposition = []

    def piocher(self):
        return self.deck.pop() if self.deck else None


def afficher_main(joueur):
    print("\nVotre main :")
    for i, c in enumerate(joueur.main, 1):
        print(
            f" {i}. {c.nom} ({c.annee}) [{c.rarete}] — énergie {c.cout}, "
            f"ATQ {c.attaque}, PV {c.vie} | {c.description}"
        )


def afficher_etat(joueur, ia, annee, tour):
    print(
        f"\n{'=' * 58}\nTOUR {tour} — Musée, année {annee}\n"
        f"Vous : {joueur.points_vie} PV | énergie {joueur.energie}/{joueur.energie_max}  ||  "
        f"IA : {ia.points_vie} PV | énergie {ia.energie}/{ia.energie_max}"
    )
    for proprietaire in (joueur, ia):
        print(f"\nExposition de {proprietaire.nom} :")
        if not proprietaire.exposition:
            print("  (aucune œuvre)")
        for i, u in enumerate(proprietaire.exposition, 1):
            if not u.visible and proprietaire is not joueur:
                print(f"  {i}. Carte face cachée")
                continue
            etat = "prête" if u.peut_attaquer else "épuisée"
            print(
                f"  {i}. {u.carte.nom} [{u.carte.annee}] — ATQ {u.carte.attaque}, "
                f"PV {u.vie}/{u.carte.vie} ({etat})"
            )


def jouer_carte(joueur, ia):
    if joueur.cartes_jouees_ce_tour >= 2:
        print("Vous avez déjà exposé/invoqué 2 cartes ce tour.")
        return
    if len(joueur.exposition) >= 4:
        print("Votre exposition est complète (4 cartes maximum).")
        return
    afficher_main(joueur)
    choix = input("Numéro à exposer, ou Entrée pour passer : ").strip()
    if not choix:
        return
    if not choix.isdigit() or not 1 <= int(choix) <= len(joueur.main):
        print("Choix invalide.")
        return
    index = int(choix) - 1
    carte = joueur.main[index]
    if carte.cout > joueur.energie:
        print("Pas assez d'énergie.")
        return
    joueur.energie -= carte.cout
    joueur.main.pop(index)
    face = input("Poser face visible ? (o/n) : ").strip().lower()
    joueur.exposition.append(
        Unite(carte, carte.vie, True, face in ("o", "oui", "y", "yes"))
    )
    joueur.cartes_jouees_ce_tour += 1
    print(f"Vous exposez {carte.nom}. Elle peut attaquer maintenant avec l’option 2.")
    message = verifier_jackpot(joueur, ia)
    if message:
        print(message)


def _lire_indices(prompt, maximum, nombre_min, nombre_max):
    """Lit une sélection d'indices uniques, par exemple 1,3."""
    texte = input(prompt).strip()
    try:
        indices = [int(part.strip()) - 1 for part in texte.split(",")]
    except ValueError:
        return None
    if (
        not nombre_min <= len(indices) <= nombre_max
        or len(set(indices)) != len(indices)
        or any(i < 0 or i >= maximum for i in indices)
    ):
        return None
    return indices


def invoquer_carte(joueur, ia):
    """Invoque une carte spéciale en sacrifiant exactement 2 ou 3 cartes."""
    if joueur.cartes_jouees_ce_tour >= 2:
        print("Vous avez déjà exposé/invoqué 2 cartes ce tour.")
        return
    candidates = joueur.invocables
    if not candidates:
        print("Aucune carte spéciale disponible à l'invocation.")
        return
    print("Cartes invocables :")
    for i, carte in enumerate(candidates, 1):
        print(
            f" {i}. {carte.nom} [{carte.rarete}] — ATQ {carte.attaque}, PV {carte.vie}"
        )
    choix = input("Numéro de la carte à invoquer (Entrée pour annuler) : ").strip()
    if not choix:
        return
    if not choix.isdigit() or not 1 <= int(choix) <= len(candidates):
        print("Choix invalide.")
        return
    cible = candidates[int(choix) - 1]
    nombre = 2 if cible.rarete == "Légendaire" else 3
    sacrifices = [("m", i, carte) for i, carte in enumerate(joueur.main)]
    sacrifices += [("e", i, unite.carte) for i, unite in enumerate(joueur.exposition)]
    if len(sacrifices) < nombre:
        print(f"Il faut {nombre} cartes à sacrifier.")
        return
    print(f"Sacrifiez exactement {nombre} carte(s) :")
    for i, (zone, _, carte) in enumerate(sacrifices, 1):
        print(f" {i}. [{zone}] {carte.nom} ({carte.rarete})")
    selection = _lire_indices(
        "Numéros séparés par des virgules : ", len(sacrifices), nombre, nombre
    )
    if selection is None:
        print("Sélection invalide.")
        return
    idx_main = [sacrifices[i][1] for i in selection if sacrifices[i][0] == "m"]
    idx_expo = [sacrifices[i][1] for i in selection if sacrifices[i][0] == "e"]
    if len(joueur.exposition) - len(idx_expo) >= 4:
        print("Votre exposition est complète. Sacrifiez une carte pour libérer une place.")
        return
    face = input("Invoquer face visible ? (o/n) : ").strip().lower()
    for i in sorted(idx_main, reverse=True):
        print(f"{joueur.main[i].nom} est sacrifiée.")
        joueur.main.pop(i)
    for i in sorted(idx_expo, reverse=True):
        perdue = joueur.exposition.pop(i)
        print(f"{perdue.carte.nom} est sacrifiée.")
    joueur.exposition.append(
        Unite(cible, cible.vie, True, face in ("o", "oui", "y", "yes"))
    )
    joueur.invocables.remove(cible)
    joueur.cartes_jouees_ce_tour += 1
    print(
        f"Invocation réussie : {cible.nom} rejoint votre exposition et peut attaquer maintenant."
    )
    message = verifier_jackpot(joueur, ia)
    if message:
        print(message)


def attaquer(joueur, ia):
    disponibles = [u for u in joueur.exposition if u.peut_attaquer]
    if not disponibles:
        if not joueur.exposition:
            print("Aucune unité à attaquer : exposez d’abord une carte avec l’option 1.")
        else:
            print(
                "Toutes vos unités ont déjà attaqué ce tour. Elles seront prêtes au prochain tour."
            )
        return
    for i, u in enumerate(disponibles, 1):
        print(f" {i}. {u.carte.nom} — attaque {u.carte.attaque}")
    choix = input("Quelle œuvre attaque ? (Entrée pour terminer) : ").strip()
    if not choix:
        return
    if not choix.isdigit() or not 1 <= int(choix) <= len(disponibles):
        print("Choix invalide.")
        return
    attaquante = disponibles[int(choix) - 1]
    attaquante.peut_attaquer = False
    if ia.exposition:
        print("Œuvres adverses :")
        for i, u in enumerate(ia.exposition, 1):
            if u.visible:
                print(
                    f" {i}. {u.carte.nom} — attaque {u.carte.attaque}, vie {u.vie}"
                )
            else:
                print(f" {i}. Carte face cachée")
        cible = input("Numéro de la cible : ").strip()
        if not cible.isdigit() or not 1 <= int(cible) <= len(ia.exposition):
            print("Cible invalide : l'attaque est perdue.")
            return
        defense = ia.exposition[int(cible) - 1]
        attaquante.visible = True
        if not defense.visible:
            defense.visible = True
            print(f"La carte cachée était {defense.carte.nom} !")
        defense.vie -= attaquante.carte.attaque
        attaquante.vie -= defense.carte.attaque
        print(
            f"Échange de coups ! {defense.carte.nom} perd {attaquante.carte.attaque} PV."
        )
        if defense.vie <= 0:
            print(f"{defense.carte.nom} rejoint les archives !")
            ia.exposition.remove(defense)
        if attaquante.vie <= 0:
            print(f"{attaquante.carte.nom} est détruite !")
            joueur.exposition.remove(attaquante)
    else:
        ia.points_vie -= attaquante.carte.attaque
        print(f"Attaque directe : l'IA perd {attaquante.carte.attaque} PV.")


def tour_ia(ia, joueur):
    from tcg_ai import jouer_tour_ia

    jouer_tour_ia(ia, joueur)


def afficher_main_graphique(joueur):
    """Ouvre une fenêtre Tkinter utilisant le modèle de tcg_card_layout.py."""
    import tkinter as tk
    from tcg_card_layout import draw_hand

    largeur_carte, hauteur_carte, ecart = 170, 240, 12
    largeur = max(420, 30 + len(joueur.main) * (largeur_carte + ecart))
    fenetre = tk.Toplevel() if tk._default_root is not None else tk.Tk()
    fenetre.title(f"Main de {joueur.nom} — Musée du Futur")
    fenetre.configure(bg="#0b1020")
    canevas = tk.Canvas(
        fenetre,
        width=largeur,
        height=hauteur_carte + 50,
        bg="#0b1020",
        highlightthickness=0,
    )
    canevas.pack(padx=12, pady=12)
    if joueur.main:
        draw_hand(
            canevas,
            joueur.main,
            x=15,
            y=15,
            card_width=largeur_carte,
            card_height=hauteur_carte,
            gap=ecart,
        )
    else:
        canevas.create_text(
            largeur / 2,
            100,
            text="Votre main est vide.",
            fill="white",
            font=("TkDefaultFont", 14),
        )
    if isinstance(fenetre, tk.Tk):
        fenetre.mainloop()


def partie():
    joueur, ia = Joueur("Vous"), Joueur("IA du musée")
    print(
        "MUSÉE DU FUTUR — ARCHIVES EN DUEL\n"
        "Déployez les innovations et défendez votre exposition jusqu'en 2046.\n"
        "Les technologies après 2026 sont des concepts prospectifs."
    )
    tour = 0
    while joueur.points_vie > 0 and ia.points_vie > 0:
        tour += 1
        annee = min(2006 + (tour - 1) * 2, 2046)
        preparer_mana(joueur, ia)
        for unite in joueur.exposition:
            unite.peut_attaquer = True
        joueur.cartes_jouees_ce_tour = 0
        for _ in range(2):
            if len(joueur.main) >= 10:
                print("Votre main est pleine (10 cartes maximum).")
                break
            carte = joueur.piocher()
            if carte:
                joueur.main.append(carte)
        afficher_etat(joueur, ia, annee, tour)
        afficher_main(joueur)
        while True:
            print(
                "\n1) Exposer (max 2/tour)  2) Attaquer  3) Fin du tour  4) Voir les cartes  5) Invocation  6) Page 404"
            )
            action = input("> ").strip()
            if action == "1":
                jouer_carte(joueur, ia)
            elif action == "2":
                attaquer(joueur, ia)
            elif action == "3":
                break
            elif action == "4":
                afficher_main_graphique(joueur)
            elif action == "5":
                invoquer_carte(joueur, ia)
            elif action == "6":
                ouvrir_page_404()
            else:
                print("Choisissez un nombre de 1 à 6.")
            if joueur.points_vie <= 0 or ia.points_vie <= 0:
                break
        if joueur.points_vie <= 0 or ia.points_vie <= 0:
            break
        tour_ia(ia, joueur)
    print(
        "\nVICTOIRE ! Vous avez préservé les archives du musée."
        if ia.points_vie <= 0
        else "\nDÉFAITE… L'IA a pris le contrôle des expositions."
    )


if __name__ == "__main__":
    if "--console" in sys.argv:
        try:
            from regles_tcg import lire_livre_console

            if lire_livre_console():
                partie()
        except (KeyboardInterrupt, EOFError):
            print("\nPartie interrompue. Merci pour la visite !")
    else:
        # Le lancement habituel ouvre directement le GUI.
        from tcg_gui import main as lancer_gui

        lancer_gui()
