"""Guide interactif des règles du TCG « Musée du Futur ».

Lancer : ``python regles_tcg.py``
(placez ce fichier à côté de tcg.py pour activer le catalogue des cartes).
"""

try:
    from tcg import CARTES
except Exception:  # tcg.py absent : le catalogue sera désactivé
    CARTES = None

LARGEUR = 64

REGLES = {
    "1": ("But du jeu", """\
Chaque joueur (vous et l'IA du musée) commence avec 100 points de vie (PV).
Le premier qui fait tomber les PV de l'adversaire à 0 ou moins gagne.
Les technologies après 2026 sont des concepts prospectifs."""),

    "2": ("Mise en place", """\
- Chaque joueur a un deck de 32 cartes tirées au hasard parmi les cartes
  Communes, Rares et Épiques, puis mélangées.
- Vous commencez avec 5 cartes en main, dont au moins une carte de coût 1
  (pour pouvoir jouer dès le premier tour).
- Les cartes Légendaires et Mythiques ne sont PAS dans le deck : elles
  s'obtiennent uniquement par invocation (voir « Invocation »)."""),

    "3": ("Déroulement d'un tour", """\
Au début de votre tour :
  1. Votre énergie maximale augmente de 1 (plafond : 10) et se remplit.
  2. Toutes vos œuvres exposées redeviennent prêtes à attaquer.
  3. Votre compteur de cartes jouées est remis à 0.
  4. Vous piochez 2 cartes (main limitée à 10 cartes ; au-delà, on ne pioche plus).

Ensuite vous choisissez librement vos actions :
  1) Exposer   2) Attaquer   3) Fin du tour   4) Voir les cartes   5) Invocation

Après « Fin du tour », l'IA joue le sien. Chaque tour fait avancer le musée
de 2 ans (2008, 2010, … jusqu'à 2046) : c'est purement décoratif."""),

    "4": ("Énergie et exposition", """\
- Exposer une carte coûte son coût en énergie. Elle quitte votre main et
  rejoint votre exposition.
- Votre exposition contient 4 cartes maximum.
- Vous pouvez exposer ou invoquer au maximum 2 cartes par tour (les deux
  actions partagent cette limite).
- Vous choisissez de poser la carte face visible ou face cachée : l'adversaire
  ne voit pas le nom ni les stats d'une carte cachée.
- Une carte exposée peut attaquer dès le tour où elle est posée."""),

    "5": ("Attaquer", """\
- Chaque œuvre prête peut attaquer une fois par tour, puis devient épuisée.
- Si l'adversaire a des œuvres exposées, vous choisissez laquelle viser
  (il n'y a pas de carte « provocation » : vous êtes libre de votre cible).
  Si vous donnez un numéro invalide, l'attaque est perdue.
- Les deux cartes se frappent en même temps : la cible perd l'ATTAQUE de
  l'attaquante, et l'attaquante perd l'ATTAQUE de la cible.
- Une carte dont les PV tombent à 0 ou moins est détruite (« rejoint les archives »).
- Une carte cachée est révélée quand elle est attaquée ou quand elle attaque.
- Si l'adversaire n'a AUCUNE œuvre exposée, l'attaque est directe : il perd
  autant de PV que l'attaque de votre carte.
- Les dégâts subis par une œuvre ne sont pas soignés d'un tour à l'autre."""),

    "6": ("Invocation", """\
Les cartes spéciales s'invoquent depuis l'option 5, sans coût en énergie,
mais en sacrifiant des cartes (de votre main et/ou de votre exposition) :

  - Légendaire : sacrifier exactement 2 cartes
  - Mythique   : sacrifier exactement 3 cartes

Règles :
- L'invocation compte dans la limite de 2 cartes par tour.
- Il doit rester de la place dans votre exposition après les sacrifices
  (4 cartes maximum).
- La carte invoquée peut attaquer immédiatement.
- Les cartes sacrifiées sont perdues définitivement.
- Vous pouvez choisir de poser la carte invoquée face visible ou cachée."""),

    "7": ("Raretés", """\
  Commune    - cartes de base, dans le deck
  Rare       - un peu plus fortes, dans le deck
  Épique     - fortes, dans le deck
  Légendaire - invocation (2 sacrifices), stats très élevées
  Mythique   - invocation (3 sacrifices), les plus puissantes"""),
}

QUIZ = [
    ("Combien de PV commence chaque joueur ?", ["100"]),
    ("Combien de cartes peut-on exposer ou invoquer par tour au maximum ?", ["2", "deux"]),
    ("Combien de cartes maximum dans l'exposition ?", ["4", "quatre"]),
    ("Combien de cartes faut-il sacrifier pour invoquer une carte Mythique ?", ["3", "trois"]),
    ("Combien de cartes faut-il sacrifier pour invoquer une carte Légendaire ?", ["2", "deux"]),
    ("Combien de cartes pioche-t-on au début de chaque tour ?", ["2", "deux"]),
    ("Quelle est l'énergie maximale que l'on peut atteindre ?", ["10", "dix"]),
    ("Que se passe-t-il si l'adversaire n'a aucune œuvre exposée ?",
     ["attaque directe", "directe", "pv", "points de vie"]),
]


def titre(texte):
    print("\n" + "=" * LARGEUR)
    print(texte.center(LARGEUR))
    print("=" * LARGEUR)


def attendre():
    input("\n[Entrée pour continuer] ")


def afficher_regle(cle):
    nom, contenu = REGLES[cle]
    titre(nom.upper())
    print(contenu)
    attendre()


def tout_lire():
    for cle in sorted(REGLES):
        afficher_regle(cle)


def ligne_carte(c):
    return (f"{c.nom:<26} {c.annee}  coût {c.cout}  ATQ {c.attaque:>2}  "
            f"PV {c.vie:>2}  [{c.rarete}]")


def catalogue():
    if not CARTES:
        print("\nCatalogue indisponible : placez ce fichier à côté de tcg.py.")
        attendre()
        return
    raretes = ["Commune", "Rare", "Épique", "Légendaire", "Mythique"]
    while True:
        titre("CATALOGUE DES CARTES")
        for i, r in enumerate(raretes, 1):
            n = sum(1 for c in CARTES if c.rarete == r)
            print(f" {i}. {r} ({n})")
        print(" 6. Toutes les cartes")
        print(" 7. Rechercher par nom")
        print(" 0. Retour")
        choix = input("> ").strip()
        if choix == "0":
            return
        if choix in {"1", "2", "3", "4", "5"}:
            liste = [c for c in CARTES if c.rarete == raretes[int(choix) - 1]]
        elif choix == "6":
            liste = list(CARTES)
        elif choix == "7":
            mot = input("Nom (ou partie du nom) : ").strip().lower()
            liste = [c for c in CARTES if mot in c.nom.lower()]
        else:
            print("Choix invalide.")
            continue
        print()
        if not liste:
            print("Aucune carte trouvée.")
        for c in sorted(liste, key=lambda c: (c.cout, c.annee)):
            print(ligne_carte(c))
            print(f"    {c.categorie} - {c.description}")
        attendre()


def exemple_combat():
    titre("SIMULATEUR DE COMBAT")
    print("Testez un échange de coups entre deux cartes (valeurs libres).\n")

    def lire(msg):
        while True:
            try:
                return int(input(msg))
            except ValueError:
                print("Entrez un nombre entier.")

    a_atq = lire("Attaque de votre carte : ")
    a_vie = lire("PV de votre carte      : ")
    d_atq = lire("Attaque de la cible    : ")
    d_vie = lire("PV de la cible         : ")
    print()
    print(f"La cible perd {a_atq} PV -> {d_vie - a_atq}")
    print(f"Votre carte perd {d_atq} PV -> {a_vie - d_atq}")
    if d_vie - a_atq <= 0:
        print("-> La cible est détruite.")
    if a_vie - d_atq <= 0:
        print("-> Votre carte est détruite.")
    if d_vie - a_atq > 0 and a_vie - d_atq > 0:
        print("-> Les deux cartes survivent.")
    attendre()


def quiz():
    titre("QUIZ DES RÈGLES")
    score = 0
    for i, (question, reponses) in enumerate(QUIZ, 1):
        rep = input(f"\n{i}/{len(QUIZ)} {question}\n> ").strip().lower()
        if any(r in rep for r in reponses):
            print("Correct !")
            score += 1
        else:
            print(f"Raté. Réponse attendue : {reponses[0]}")
    print(f"\nScore : {score}/{len(QUIZ)}")
    if score == len(QUIZ):
        print("Parfait, vous êtes prêt à défendre le musée !")
    elif score >= len(QUIZ) // 2:
        print("Pas mal, relisez quelques sections pour être sûr.")
    else:
        print("Relisez les règles avant de jouer.")
    attendre()


def menu():
    titre("MUSÉE DU FUTUR - RÈGLES DU JEU")
    while True:
        print()
        for cle in sorted(REGLES):
            print(f" {cle}. {REGLES[cle][0]}")
        print(" 8. Tout lire d'affilée")
        print(" 9. Catalogue des cartes")
        print(" S. Simulateur de combat")
        print(" Q. Quiz")
        print(" 0. Quitter")
        choix = input("> ").strip().lower()
        if choix in REGLES:
            afficher_regle(choix)
        elif choix == "8":
            tout_lire()
        elif choix == "9":
            catalogue()
        elif choix == "s":
            exemple_combat()
        elif choix == "q":
            quiz()
        elif choix in ("0", "quitter"):
            print("Bon jeu au musée !")
            return
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    try:
        menu()
    except (KeyboardInterrupt, EOFError):
        print("\nÀ bientôt !")
