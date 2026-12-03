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
    Carte("Interface cerveau-machine", 2034, 6, 7, 5, "Futur", "La pensée échange avec l'ordinateur."),
    Carte("Réseau post-quantique", 2038, 6, 5, 8, "Futur", "Les communications anticipent l'ère quantique."),
    Carte("Archiviste artificiel", 2042, 7, 8, 7, "Futur", "Une IA préserve la mémoire numérique."),
    Carte("Musée vivant", 2046, 8, 9, 9, "Futur", "Chaque visiteur explore une histoire sur mesure."),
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
        self.exposition = []

    def piocher(self):
        return self.deck.pop() if self.deck else None


def afficher_main(joueur):
    print("\nVotre main :")
    for i, c in enumerate(joueur.main, 1):
        print(f" {i}. {c.nom} ({c.annee}) — coût {c.cout}, attaque {c.attaque}, vie {c.vie} | {c.description}")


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
    joueur.exposition.append(Unite(carte, carte.vie))
    print(f"Vous exposez {carte.nom}.")


def attaquer(joueur, ia):
    disponibles = [u for u in joueur.exposition if u.peut_attaquer]
    if not disponibles:
        print("Aucune œuvre prête à attaquer.")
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
    ia.energie_max = min(10, ia.energie_max + 1)
    ia.energie = ia.energie_max
    carte = ia.piocher()
    if carte:
        ia.main.append(carte)
    for unite in ia.exposition:
        unite.peut_attaquer = True
    jouables = [c for c in ia.main if c.cout <= ia.energie]
    if jouables and len(ia.exposition) < 4:
        carte = max(jouables, key=lambda c: (c.attaque + c.vie, c.cout))
        ia.main.remove(carte)
        ia.energie -= carte.cout
        ia.exposition.append(Unite(carte, carte.vie, True))
        print(f"L'IA expose {carte.nom} ({carte.annee}).")
    for unite in list(ia.exposition):
        if not unite.peut_attaquer:
            continue
        unite.peut_attaquer = False
        if joueur.exposition:
            cible = min(joueur.exposition, key=lambda u: u.vie)
            cible.vie -= unite.carte.attaque
            unite.vie -= cible.carte.attaque
            print(f"L'IA attaque {cible.carte.nom} avec {unite.carte.nom}.")
            if cible.vie <= 0:
                joueur.exposition.remove(cible)
                print(f"Votre {cible.carte.nom} rejoint les archives.")
            if unite.vie <= 0:
                ia.exposition.remove(unite)
                print(f"{unite.carte.nom} de l'IA est détruite.")
        else:
            joueur.points_vie -= unite.carte.attaque
            print(f"L'IA inflige {unite.carte.attaque} dégâts directs.")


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
        carte = joueur.piocher()
        if carte and len(joueur.main) < 7:
            joueur.main.append(carte)
        afficher_etat(joueur, ia, annee, tour)
        while True:
            print("\n1) Exposer une carte  2) Attaquer  3) Terminer le tour")
            action = input("> ").strip()
            if action == "1":
                jouer_carte(joueur)
            elif action == "2":
                attaquer(joueur, ia)
            elif action == "3":
                break
            else:
                print("Choisissez 1, 2 ou 3.")
        tour_ia(ia, joueur)
    print("\nVICTOIRE ! Vous avez préservé les archives du musée." if ia.points_vie <= 0
          else "\nDÉFAITE… L'IA a pris le contrôle des expositions.")

if __name__ == "__main__":
    try:
        partie()
    except (KeyboardInterrupt, EOFError):
        print("\nPartie interrompue. Merci pour la visite !")
