
"""TCG en console : Musée du Futur, de 2006 à 2046.
Lancer avec : python casino/systeme_tcg.py
"""
from dataclasses import dataclass
import random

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
    Carte("Interface cerveau-machine", 2034, 6, 7, 5, "Futur", "La pensée échange avec l'ordinateur.", "Légendaire"),
    Carte("Réseau post-quantique", 2038, 6, 5, 8, "Futur", "Les communications anticipent l'ère quantique.", "Légendaire"),
    Carte("Archiviste artificiel", 2042, 7, 8, 7, "Futur", "Une IA préserve la mémoire numérique.", "Légendaire"),
    Carte("Musée vivant", 2046, 8, 9, 9, "Futur", "Chaque visiteur explore une histoire sur mesure.", "Mythique"),
]

@dataclass
class Unite:
    carte: Carte
    vie: int
    peut_attaquer: bool = False

class Joueur:
    def __init__(self, nom):
        self.nom = nom
        self.points_vie = 30
        self.energie_max = 0
        self.energie = 0
        self.deck = [random.choice(CARTES) for _ in range(24)]
        random.shuffle(self.deck)
        self.main = [self.piocher() for _ in range(5)]
        self.cartes_jouees_ce_tour = 0
        # Assure une carte jouable dès le premier tour (1 énergie).
        if self.main and not any(c.cout <= 1 for c in self.main):
            index = next((i for i, c in enumerate(self.deck) if c.cout <= 1), None)
            if index is not None:
                self.main[-1], self.deck[index] = self.deck[index], self.main[-1]
        # Garantit aussi une carte spéciale à essayer dès la première main.
        if not any(c.rarete in ("Légendaire", "Mythique") for c in self.main):
            index = next((i for i, c in enumerate(self.deck)
                          if c.rarete in ("Légendaire", "Mythique")), None)
            if index is not None:
                emplacement = next(
                    (i for i, c in enumerate(self.main) if c.cout > 1), 0
                )
                self.main[emplacement], self.deck[index] = (
                    self.deck[index], self.main[emplacement]
                )
        self.exposition = []

    def piocher(self):
        return self.deck.pop() if self.deck else None


def afficher_main(joueur):
    print("\nVotre main :")
    for i, c in enumerate(joueur.main, 1):
        print(f" {i}. {c.nom} ({c.annee}) [{c.rarete}] — coût {c.cout}, attaque {c.attaque}, vie {c.vie} | {c.description}")


def afficher_etat(joueur, ia, annee, tour):
    print(f"\n{'=' * 58}\nTOUR {tour} — Musée, année {annee}\n"
          f"Vous : {joueur.points_vie} PV | énergie {joueur.energie}/{joueur.energie_max}  ||  "
          f"IA : {ia.points_vie} PV")
    for proprietaire, adversaire in ((joueur, ia), (ia, joueur)):
        print(f"\nExposition de {proprietaire.nom} :")
        if not proprietaire.exposition:
            print("  (aucune œuvre)")
        for i, u in enumerate(proprietaire.exposition, 1):
            etat = "prête" if u.peut_attaquer else "épuisée"
            print(f"  {i}. {u.carte.nom} [{u.carte.annee}] — ATQ {u.carte.attaque}, "
                  f"PV {u.vie}/{u.carte.vie} ({etat})")


def jouer_carte(joueur):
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
    joueur.exposition.append(Unite(carte, carte.vie, True))
    joueur.cartes_jouees_ce_tour += 1
    print(f"Vous exposez {carte.nom}. Elle peut attaquer maintenant avec l’option 2.")


def _lire_indices(prompt, maximum, nombre_min, nombre_max):
    """Lit une sélection d'indices uniques, par exemple 1,3."""
    texte = input(prompt).strip()
    try:
        indices = [int(part.strip()) - 1 for part in texte.split(",")]
    except ValueError:
        return None
    if (not nombre_min <= len(indices) <= nombre_max
            or len(set(indices)) != len(indices)
            or any(i < 0 or i >= maximum for i in indices)):
        return None
    return indices


def invoquer_carte(joueur):
    """Invoque une carte légendaire ou mythique par fusion ou sacrifice."""
    if joueur.cartes_jouees_ce_tour >= 2:
        print("Vous avez déjà exposé/invoqué 2 cartes ce tour.")
        return
    candidates = [(i, c) for i, c in enumerate(joueur.main)
                  if c.rarete in ("Légendaire", "Mythique")]
    if not candidates:
        print("Vous n'avez aucune carte légendaire ou mythique en main.")
        return
    afficher_main(joueur)
    choix = input("Numéro de la carte à invoquer (Entrée pour annuler) : ").strip()
    if not choix:
        return
    if not choix.isdigit() or not 1 <= int(choix) <= len(joueur.main):
        print("Choix invalide.")
        return
    cible_index = int(choix) - 1
    cible = joueur.main[cible_index]
    if cible.rarete not in ("Légendaire", "Mythique"):
        print("Cette carte n'est pas légendaire ou mythique.")
        return

    mythique = cible.rarete == "Mythique"
    nb_fusion = 3 if mythique else 2
    sacrifices_min = 2 if mythique else 1
    print(f"Invocation de {cible.nom} ({cible.rarete}) :")
    print(f" 1) Fusionner {nb_fusion} autres cartes de votre main")
    print(f" 2) Sacrifier de {sacrifices_min} à 3 cartes exposées")
    methode = input("Méthode (1 ou 2, Entrée pour annuler) : ").strip()

    indices_main_a_retirer = [cible_index]
    indices_exposition_a_retirer = []
    if methode == "1":
        disponibles = [(i, c) for i, c in enumerate(joueur.main)
                       if i != cible_index and c.rarete == "Commune"]
        if len(disponibles) < nb_fusion:
            print(f"Il faut {nb_fusion} cartes communes supplémentaires pour la fusion.")
            return
        print("Cartes communes disponibles pour la fusion :")
        for i, carte in disponibles:
            print(f" {i + 1}. {carte.nom} [{carte.rarete}]")
        choix_indices = _lire_indices(
            f"Numéros des {nb_fusion} cartes communes, séparés par des virgules : ",
            len(joueur.main), nb_fusion, nb_fusion,
        )
        indices_communes = {i for i, _ in disponibles}
        if (choix_indices is None or cible_index in choix_indices
                or any(i not in indices_communes for i in choix_indices)):
            print("Sélection invalide.")
            return
        indices_main_a_retirer.extend(choix_indices)
    elif methode == "2":
        if len(joueur.exposition) < sacrifices_min:
            print(f"Il faut au moins {sacrifices_min} cartes exposées pour ce sacrifice.")
            return
        for i, unite in enumerate(joueur.exposition, 1):
            print(f" {i}. {unite.carte.nom} — {unite.vie} PV")
        max_sacrifices = min(3, len(joueur.exposition))
        nombre = input(f"Nombre à sacrifier ({sacrifices_min}-{max_sacrifices}) : ").strip()
        if not nombre.isdigit() or not sacrifices_min <= int(nombre) <= max_sacrifices:
            print("Nombre de sacrifices invalide.")
            return
        nombre = int(nombre)
        indices_exposition_a_retirer = _lire_indices(
            f"Numéros des {nombre} cartes à sacrifier, séparés par des virgules : ",
            len(joueur.exposition), nombre, nombre,
        )
        if indices_exposition_a_retirer is None:
            print("Sélection invalide.")
            return
    elif methode:
        print("Choisissez 1 ou 2.")
        return
    else:
        return

    if len(joueur.exposition) - len(indices_exposition_a_retirer) >= 4:
        print("Votre exposition est complète. Sacrifiez une carte pour libérer une place.")
        return
    for i in sorted(indices_main_a_retirer, reverse=True):
        joueur.main.pop(i)
    for i in sorted(indices_exposition_a_retirer, reverse=True):
        perdue = joueur.exposition.pop(i)
        print(f"{perdue.carte.nom} est sacrifiée.")
    joueur.exposition.append(Unite(cible, cible.vie, True))
    joueur.cartes_jouees_ce_tour += 1
    print(f"Invocation réussie : {cible.nom} rejoint votre exposition et peut attaquer maintenant.")


def attaquer(joueur, ia):
    disponibles = [u for u in joueur.exposition if u.peut_attaquer]
    if not disponibles:
        if not joueur.exposition:
            print("Aucune unité à attaquer : exposez d’abord une carte avec l’option 1.")
        else:
            print("Toutes vos unités ont déjà attaqué ce tour. Elles seront prêtes au prochain tour.")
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
            print(f" {i}. {u.carte.nom} — attaque {u.carte.attaque}, vie {u.vie}")
        cible = input("Numéro de la cible : ").strip()
        if not cible.isdigit() or not 1 <= int(cible) <= len(ia.exposition):
            print("Cible invalide : l'attaque est perdue.")
            return
        defense = ia.exposition[int(cible) - 1]
        defense.vie -= attaquante.carte.attaque
        attaquante.vie -= defense.carte.attaque
        print(f"Échange de coups ! {defense.carte.nom} perd {attaquante.carte.attaque} PV.")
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
    fenetre = tk.Tk()
    fenetre.title(f"Main de {joueur.nom} — Musée du Futur")
    fenetre.configure(bg="#0b1020")
    canevas = tk.Canvas(fenetre, width=largeur, height=hauteur_carte + 50,
                        bg="#0b1020", highlightthickness=0)
    canevas.pack(padx=12, pady=12)
    if joueur.main:
        draw_hand(canevas, joueur.main, x=15, y=15, card_width=largeur_carte,
                  card_height=hauteur_carte, gap=ecart)
    else:
        canevas.create_text(largeur / 2, 100, text="Votre main est vide.",
                            fill="white", font=("TkDefaultFont", 14))
    fenetre.mainloop()


def partie():
    joueur, ia = Joueur("Vous"), Joueur("IA du musée")
    print("MUSÉE DU FUTUR — ARCHIVES EN DUEL\n"
          "Déployez les innovations et défendez votre exposition jusqu'en 2046.\n"
          "Les technologies après 2026 sont des concepts prospectifs.")
    tour = 0
    while joueur.points_vie > 0 and ia.points_vie > 0:
        tour += 1
        annee = min(2006 + (tour - 1) * 2, 2046)
        joueur.energie_max = min(10, joueur.energie_max + 1)
        joueur.energie = joueur.energie_max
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
            print("\n1) Exposer (max 2/tour)  2) Attaquer  3) Fin du tour  4) Voir les cartes  5) Invocation")
            action = input("> ").strip()
            if action == "1":
                jouer_carte(joueur)
            elif action == "2":
                attaquer(joueur, ia)
            elif action == "3":
                break
            elif action == "4":
                afficher_main_graphique(joueur)
            elif action == "5":
                invoquer_carte(joueur)
            else:
                print("Choisissez un nombre de 1 à 5.")
        tour_ia(ia, joueur)
    print("\nVICTOIRE ! Vous avez préservé les archives du musée." if ia.points_vie <= 0
          else "\nDÉFAITE… L'IA a pris le contrôle des expositions.")

if __name__ == "__main__":
    try:
        partie()
    except (KeyboardInterrupt, EOFError):
        print("\nPartie interrompue. Merci pour la visite !")
